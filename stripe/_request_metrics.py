import contextvars
import json
import socket
import threading
import time
import uuid
from typing import Any, Dict, List, Mapping, Optional, Tuple

# Used for global variables
import stripe  # noqa: IMP101
from stripe._error import APIConnectionError
from stripe import _util


class RequestMetrics(object):
    def __init__(
        self,
        request_id: Optional[str],
        request_duration_ms: int,
        usage: Optional[List[str]] = None,
        *,
        request_metric_id: Optional[str] = None,
        http_status: Optional[int] = None,
        error: Optional[str] = None,
        request_start_ms: Optional[int] = None,
        retry_count: Optional[int] = None,
    ):
        self.request_id = request_id
        self.request_duration_ms = request_duration_ms
        self.usage = usage
        self.request_metric_id = request_metric_id
        self.http_status = http_status
        self.error = error
        self.request_start_ms = request_start_ms
        self.retry_count = retry_count

    def payload(self) -> Dict[str, Any]:
        ret: Dict[str, Any] = {
            "request_id": self.request_id,
            "http_status": self.http_status,
            "error": self.error,
            "request_start_ms": self.request_start_ms,
            "retry_count": self.retry_count,
            "request_duration_ms": self.request_duration_ms,
            "request_metric_id": self.request_metric_id,
            "usage": self.usage or None,
        }
        return {
            k: v
            for k, v in ret.items()
            if v is not None and (k != "request_id" or v != "")
        }


TIMEOUT = "timeout"
CONNECTION_ERROR = "connection_error"
API_ERROR = "api_error"
INVALID_RESPONSE = "invalid_response"

# libcurl's CURLE_OPERATION_TIMEDOUT
_CURLE_OPERATION_TIMEDOUT = 28


def is_timeout_error(error: Optional[BaseException]) -> bool:
    """
    Whether the underlying cause of an APIConnectionError was a timeout. HTTP
    libraries are optional dependencies, so timeouts are recognized by type
    name rather than by importing each library's exception classes.
    """
    pending = [error.__cause__ if error is not None else None]
    seen = set()
    while pending:
        cause = pending.pop()
        if cause is None or id(cause) in seen:
            continue
        seen.add(id(cause))
        if isinstance(cause, (TimeoutError, socket.timeout)):
            return True
        if any(
            "Timeout" in klass.__name__ or "TimedOut" in klass.__name__
            for klass in type(cause).__mro__
        ):
            return True
        if (
            type(cause).__module__ == "pycurl"
            and bool(cause.args)
            and cause.args[0] == _CURLE_OPERATION_TIMEDOUT
        ):
            return True
        pending.extend(
            (
                getattr(cause, "__cause__", None)
                or getattr(cause, "__context__", None),
                getattr(cause, "reason", None),
            )
        )
    return False


def classify_connection_error(error: Optional[BaseException]) -> str:
    return TIMEOUT if is_timeout_error(error) else CONNECTION_ERROR


# Per task and per thread, so that a request's error annotation can't land on
# a different request's metrics when async requests interleave.
_current_metrics: "contextvars.ContextVar[Optional[RequestMetrics]]" = (
    contextvars.ContextVar("stripe_current_request_metrics", default=None)
)


class _TelemetryRecorder(object):
    """
    Holds the most recent request's metrics for one HTTP client, per thread,
    so they can be reported in the next request's telemetry header.

    Telemetry must never change the result of a request, so failures here are
    swallowed.
    """

    def __init__(self) -> None:
        self._local = threading.local()

    @property
    def last_metrics(self) -> Optional[RequestMetrics]:
        return getattr(self._local, "last", None)

    def add_header(self, headers: Mapping[str, str]) -> Mapping[str, str]:
        last = self.last_metrics
        if stripe.enable_telemetry and last:
            ret = dict(headers)
            ret["X-Stripe-Client-Telemetry"] = json.dumps(
                {"last_request_metrics": last.payload()}
            )
            return ret
        return headers

    def record(
        self,
        request_start_ms: int,
        num_retries: int,
        usage: Optional[List[str]],
        *,
        response: Optional[
            Tuple[Any, int, Optional[Mapping[str, str]]]
        ] = None,
        connection_error: Optional[APIConnectionError] = None,
    ) -> None:
        """
        Records the terminal outcome of a request.
        """
        _current_metrics.set(None)
        if not stripe.enable_telemetry:
            return
        try:
            request_id = None
            http_status = None
            error = None
            if response is not None:
                _, http_status, rheaders = response
                if rheaders is not None:
                    request_id = _util.get_header(rheaders, "Request-Id")
            else:
                error = classify_connection_error(connection_error)

            metrics = RequestMetrics(
                request_id,
                int(round(time.time() * 1000)) - request_start_ms,
                usage=usage,
                request_metric_id=str(uuid.uuid4()),
                http_status=http_status,
                error=error,
                request_start_ms=request_start_ms,
                retry_count=num_retries,
            )
            self._local.last = metrics
            _current_metrics.set(metrics)
        except Exception:
            pass

    def annotate_error(self, error: str) -> None:
        """
        Marks the most recently recorded request as having failed after a
        response was received (e.g. an API error or an unparseable body).
        """
        current = _current_metrics.get()
        if current is not None:
            current.error = error

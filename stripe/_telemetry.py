import contextvars
import json
import socket
import threading
import time
import uuid
from typing import Any, List, Mapping, Optional, Tuple

# Used for global variables
import stripe  # noqa: IMP101
from stripe._error import APIConnectionError
from stripe._request_metrics import RequestMetrics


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
    cause = error.__cause__ if error is not None else None
    if cause is None:
        return False
    # urllib wraps socket errors in URLError.reason
    for reason in (cause, getattr(cause, "reason", None)):
        if isinstance(reason, (TimeoutError, socket.timeout)):
            return True
        if reason is not None and any(
            "Timeout" in klass.__name__ or "TimedOut" in klass.__name__
            for klass in type(reason).__mro__
        ):
            return True
    return (
        type(cause).__module__ == "pycurl"
        and bool(cause.args)
        and cause.args[0] == _CURLE_OPERATION_TIMEDOUT
    )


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
                if rheaders is not None and "Request-Id" in rheaders:
                    request_id = rheaders["Request-Id"]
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

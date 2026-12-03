import contextvars
import json
import threading
import time
import uuid
from typing import Any, List, Mapping, Optional, Tuple

# Used for global variables
import stripe  # noqa: IMP101
from stripe._error import APIConnectionError
from stripe._error_classification import classify_connection_error
from stripe._request_metrics import RequestMetrics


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

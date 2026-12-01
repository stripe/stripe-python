from typing import Any, Dict, List, Optional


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

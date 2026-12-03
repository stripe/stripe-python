import socket
from typing import Optional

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

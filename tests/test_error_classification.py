import socket
import urllib.error

import pytest

from stripe._error import APIConnectionError
from stripe._error_classification import (
    CONNECTION_ERROR,
    TIMEOUT,
    classify_connection_error,
    is_timeout_error,
)


def _caused_by(cause):
    error = APIConnectionError("failed")
    error.__cause__ = cause
    return error


class ReadTimeout(Exception):
    pass


class ReadTimeoutSubclass(ReadTimeout):
    pass


class error(Exception):  # noqa: N801
    """Stands in for pycurl.error, which is matched by module and args."""


error.__module__ = "pycurl"


@pytest.mark.parametrize(
    "cause,expected",
    [
        (TimeoutError(), True),
        (socket.timeout(), True),
        (ReadTimeout(), True),
        (ReadTimeoutSubclass(), True),
        (urllib.error.URLError(socket.timeout()), True),
        (urllib.error.URLError("dns failure"), False),
        (error(28, "timed out"), True),
        (error(6, "could not resolve host"), False),
        (error(), False),
        (ConnectionResetError(), False),
        (None, False),
    ],
)
def test_is_timeout_error(cause, expected):
    assert is_timeout_error(_caused_by(cause)) is expected


def test_is_timeout_error_without_error():
    assert is_timeout_error(None) is False


def test_classify_connection_error():
    assert classify_connection_error(_caused_by(TimeoutError())) == TIMEOUT
    assert (
        classify_connection_error(_caused_by(ConnectionResetError()))
        == CONNECTION_ERROR
    )

import asyncio
import socket
import urllib.error

import pytest

import stripe
from stripe._error import APIConnectionError
from stripe._request_metrics import (
    CONNECTION_ERROR,
    TIMEOUT,
    _TelemetryRecorder,
    classify_connection_error,
    is_timeout_error,
)


@pytest.fixture(autouse=True)
def enable_telemetry():
    orig = stripe.enable_telemetry
    stripe.enable_telemetry = True
    yield
    stripe.enable_telemetry = orig


@pytest.mark.anyio
@pytest.mark.parametrize("anyio_backend", ["asyncio"])
async def test_annotation_survives_interleaved_requests(anyio_backend):
    recorder = _TelemetryRecorder()
    first_recorded = asyncio.Event()
    second_recorded = asyncio.Event()
    metrics = {}

    async def failing_request():
        recorder.record(0, 0, None, response=("", 400, {}))
        metrics["failing"] = recorder.last_metrics
        first_recorded.set()
        # stands in for awaiting an async streaming error body
        await second_recorded.wait()
        recorder.annotate_error("api_error")

    async def succeeding_request():
        await first_recorded.wait()
        recorder.record(0, 0, None, response=("", 200, {}))
        metrics["succeeding"] = recorder.last_metrics
        second_recorded.set()

    await asyncio.gather(failing_request(), succeeding_request())

    assert metrics["failing"].error == "api_error"
    assert metrics["succeeding"].error is None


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

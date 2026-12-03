import asyncio

import pytest

import stripe
from stripe._telemetry import _TelemetryRecorder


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

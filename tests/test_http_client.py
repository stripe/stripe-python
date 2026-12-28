import asyncio
import importlib
import io
import base64
import asyncio
import json
import logging
import threading
import uuid
from typing import Any, Callable, Dict, List, Optional
from unittest.mock import MagicMock, Mock, call, patch

import aiohttp
import pytest
from typing_extensions import Type

from unittest.mock import AsyncMock

from contextlib import contextmanager

import requests
import urllib3

import stripe
from stripe import APIConnectionError, _http_client
from stripe._encode import _api_encode
from stripe._http_client import (
    AIOHTTPClient,
    HTTPXClient,
    NoImportFoundAsyncClient,
    PycurlClient,
    RequestsClient,
)
from stripe._http_client import (
    UrlFetchClient as AppEngineClient,
)
from stripe._http_client import (
    UrllibClient as BuiltinClient,
)

VALID_API_METHODS = ("get", "post", "delete")


@pytest.fixture
def mocked_request_lib():
    return MagicMock()


SUPPORTED_LIBS = frozenset(
    (
        "google.appengine.api",
        "requests",
        "pycurl",
        "httpx2",
        "httpx",  # TODO: (DEVSDK-3427) drop in the next major version.
        "aiohttp",
        "anyio",
    )
)


@pytest.fixture
def mock_import():
    """
    A pytest fixture that simulates a specific set of libraries being available. Right now it hardcodes information about our `SUPPORTED_LIBS`, but we could make it more general.

    usage:
        with patch("builtins.__import__") as mocked_import_fn:
            mocked_import_fn.side_effect = mock_import(['a', 'b', 'c'])

            # assuming SUPPORTED_LIBS is a,b,c
            import a # works (MagicMock if `a` isn't installed for real)
            import d # importError
            import pytest # is a regular import, only works if pytest is actually installed
    """
    orig_import = __import__

    def create_mocked_import(available_libs: List[str]):
        def _mocked_import(name, *args):
            """
            emulate packages being missing by throwing early if they're not supposed to be here.
            """
            if name in SUPPORTED_LIBS and name not in available_libs:
                raise ImportError()

            try:
                # if it's not supposed to be missing, try and import it for real
                return orig_import(name, *args)
            except ImportError:
                # we don't have some of our 3rd party options (like the GAE module) available, but the import needs to succeed
                return MagicMock()

        return _mocked_import

    return create_mocked_import


class TestImports:
    @pytest.mark.parametrize(
        ["available_libs", "expected"],
        [
            [["google.appengine.api"], AppEngineClient],
            [["google.appengine.api", "requests"], AppEngineClient],
            [["requests"], RequestsClient],
            [["requests", "pycurl"], RequestsClient],
            [["pycurl"], PycurlClient],
            [[], BuiltinClient],
        ],
    )
    def test_default_httpclient_from_imports(
        self, available_libs, expected, mock_import
    ):
        with patch("builtins.__import__") as mocked_import_fn:
            mocked_import_fn.side_effect = mock_import(available_libs)

            resolved_class = _http_client._resolve_sync_client()
            assert resolved_class is expected

    @pytest.mark.parametrize(
        ["available_libs", "expected"],
        [
            # TODO: (DEVSDK-3427) delete the httpx-only cases in the next major version.
            # needs both httpx2 (or httpx) and anyio
            [["httpx2"], NoImportFoundAsyncClient],
            [["httpx"], NoImportFoundAsyncClient],
            [["anyio"], NoImportFoundAsyncClient],
            [["httpx2", "anyio"], HTTPXClient],
            [["httpx", "anyio"], HTTPXClient],
            [["httpx2", "httpx", "anyio"], HTTPXClient],
            [["httpx", "anyio", "aiohttp"], HTTPXClient],
            # having only one required lib means we proceed
            [["anyio", "aiohttp"], AIOHTTPClient],
            [["aiohttp"], AIOHTTPClient],
            [[], NoImportFoundAsyncClient],
        ],
    )
    def test_default_async_httpclient_from_imports(
        self, available_libs, expected, mock_import
    ):
        with patch("builtins.__import__") as mocked_import_fn:
            mocked_import_fn.side_effect = mock_import(available_libs)

            resolved_class = _http_client._resolve_async_client()
            assert resolved_class is expected


MakeReqFunc = Callable[[str, str, Dict[str, str], Optional[str]], Any]


class TestRetrySleepTimeDefaultHttpClient:
    def assert_sleep_times(
        self, client: _http_client.HTTPClient, expected: List[float]
    ):
        # the sleep duration for a request after N retries
        actual = [
            client._sleep_time_seconds(i + 1) for i in range(len(expected))
        ]
        assert expected == actual

    @contextmanager
    def mock_max_delay(self, new_value):
        original_value = _http_client.HTTPClient.MAX_DELAY
        _http_client.HTTPClient.MAX_DELAY = new_value
        try:
            yield self
        finally:
            _http_client.HTTPClient.MAX_DELAY = original_value

    def test_sleep_time_exponential_back_off(self):
        client = _http_client.new_default_http_client()
        client._add_jitter_time = lambda sleep_seconds: sleep_seconds
        with self.mock_max_delay(10):
            self.assert_sleep_times(client, [])

    def test_initial_delay_as_minimum(self):
        client = _http_client.new_default_http_client()
        client._add_jitter_time = lambda sleep_seconds: sleep_seconds * 0.001
        initial_delay = _http_client.HTTPClient.INITIAL_DELAY
        self.assert_sleep_times(client, [initial_delay] * 5)

    def test_maximum_delay(self):
        client = _http_client.new_default_http_client()
        client._add_jitter_time = lambda sleep_seconds: sleep_seconds
        max_delay = _http_client.HTTPClient.MAX_DELAY
        expected = [0.5, 1.0, 2.0, 4.0, max_delay, max_delay, max_delay]
        self.assert_sleep_times(client, expected)

    def test_randomness_added(self):
        client = _http_client.new_default_http_client()
        random_value = 0.8
        client._add_jitter_time = (
            lambda sleep_seconds: sleep_seconds * random_value
        )
        base_value = _http_client.HTTPClient.INITIAL_DELAY * random_value

        with self.mock_max_delay(10):
            expected = [
                _http_client.HTTPClient.INITIAL_DELAY,
                base_value * 2,
                base_value * 4,
                base_value * 8,
                base_value * 16,
            ]
            self.assert_sleep_times(client, expected)

    def test_jitter_has_randomness_but_within_range(self):
        client = _http_client.new_default_http_client()

        jittered_ones = set(
            map(lambda _: client._add_jitter_time(1), list(range(100)))
        )

        assert len(jittered_ones) > 1
        assert all(0.5 <= val <= 1 for val in jittered_ones)


class TestRetryConditionsDefaultHttpClient:
    def test_should_retry_on_codes(self):
        one_xx = list(range(100, 104))
        two_xx = list(range(200, 209))
        three_xx = list(range(300, 308))
        four_xx = list(range(400, 431))

        client = _http_client.new_default_http_client()
        codes = one_xx + two_xx + three_xx + four_xx
        codes.remove(409)

        # These status codes should not be retried by default.
        for code in codes:
            assert (
                client._should_retry(
                    (None, code, None), None, 0, max_network_retries=1
                )
                is False
            )

        # These status codes should be retried by default.
        assert (
            client._should_retry(
                (None, 409, None), None, 0, max_network_retries=1
            )
            is True
        )
        assert (
            client._should_retry(
                (None, 500, None), None, 0, max_network_retries=1
            )
            is True
        )
        assert (
            client._should_retry(
                (None, 503, None), None, 0, max_network_retries=1
            )
            is True
        )

    @pytest.mark.parametrize(
        "header_name", ["stripe-should-retry", "Stripe-Should-Retry"]
    )
    def test_should_retry_header_case(self, header_name):
        client = _http_client.new_default_http_client()
        assert (
            client._should_retry(
                (None, 500, {header_name: "false"}),
                None,
                0,
                max_network_retries=1,
            )
            is False
        )
        assert (
            client._should_retry(
                (None, 400, {header_name: "true"}),
                None,
                0,
                max_network_retries=1,
            )
            is True
        )

    def test_should_retry_on_error(self, mocker):
        client = _http_client.new_default_http_client()
        api_connection_error = Mock()

        api_connection_error.should_retry = True
        assert (
            client._should_retry(
                None, api_connection_error, 0, max_network_retries=1
            )
            is True
        )

        api_connection_error.should_retry = False
        assert (
            client._should_retry(
                None, api_connection_error, 0, max_network_retries=1
            )
            is False
        )

    def test_should_retry_on_stripe_should_retry_true(self, mocker):
        client = _http_client.new_default_http_client()
        headers = {"stripe-should-retry": "true"}

        # Ordinarily, we would not retry a 400, but with the header as true, we would.
        assert (
            client._should_retry(
                (None, 400, {}), None, 0, max_network_retries=1
            )
            is False
        )
        assert (
            client._should_retry(
                (None, 400, headers), None, 0, max_network_retries=1
            )
            is True
        )

    def test_should_retry_on_stripe_should_retry_false(self, mocker):
        client = _http_client.new_default_http_client()
        headers = {"stripe-should-retry": "false"}

        # Ordinarily, we would retry a 500, but with the header as false, we would not.
        assert (
            client._should_retry(
                (None, 500, {}), None, 0, max_network_retries=1
            )
            is True
        )
        assert (
            client._should_retry(
                (None, 500, headers), None, 0, max_network_retries=1
            )
            is False
        )

    def test_should_retry_on_num_retries(self, mocker):
        client = _http_client.new_default_http_client()
        max_test_retries = 10
        api_connection_error = Mock()
        api_connection_error.should_retry = True

        assert (
            client._should_retry(
                None,
                api_connection_error,
                max_test_retries + 1,
                max_network_retries=max_test_retries,
            )
            is False
        )
        assert (
            client._should_retry(
                (None, 409, None),
                None,
                max_test_retries + 1,
                max_network_retries=max_test_retries,
            )
            is False
        )


class _TelemetryTestClient(_http_client.HTTPClient):
    name = "telemetry-test"


class TestHTTPClient:
    @pytest.fixture(autouse=True)
    def setup_stripe(self):
        orig_attrs = {"enable_telemetry": stripe.enable_telemetry}
        stripe.enable_telemetry = False
        yield
        stripe.enable_telemetry = orig_attrs["enable_telemetry"]

    def test_sends_telemetry_on_second_request(self, mocker):
        class TestClient(_http_client.HTTPClient):
            pass

        stripe.enable_telemetry = True

        url = "http://fake.url"

        client = TestClient()

        client.request = mocker.MagicMock(
            return_value=["", 200, {"Request-Id": "req_123"}]
        )
        _, code, _ = client.request_with_retries("get", url, {}, None)
        assert code == 200
        client.request.assert_called_with("get", url, {}, None)

        client.request = mocker.MagicMock(
            return_value=["", 200, {"Request-Id": "req_234"}]
        )
        _, code, _ = client.request_with_retries("get", url, {}, None)
        assert code == 200
        args, _ = client.request.call_args
        assert "X-Stripe-Client-Telemetry" in args[2]

        telemetry = json.loads(args[2]["X-Stripe-Client-Telemetry"])
        assert telemetry["last_request_metrics"]["request_id"] == "req_123"

    def test_retry_log_omits_query(self, mocker, caplog):
        caplog.set_level(logging.INFO, logger="stripe")
        client = _http_client.HTTPClient()
        client.request = mocker.MagicMock(
            side_effect=[["{}", 500, {}], ["{}", 200, {}]]
        )
        mocker.patch.object(_http_client.time, "sleep")

        client.request_with_retries(
            "get",
            "https://api.stripe.com/v1/foo?client_secret=pi_secret_canary",
            {},
            None,
            max_network_retries=1,
        )

        assert client.request.call_count == 2
        assert (
            "Initiating retry 1 for request get https://api.stripe.com/v1/foo after"
            in caplog.text
        )
        assert "pi_secret_canary" not in caplog.text

    @pytest.mark.anyio
    async def test_retry_log_omits_query_async(self, caplog):
        caplog.set_level(logging.INFO, logger="stripe")
        client = _http_client.HTTPClient()
        client.request_async = AsyncMock(
            side_effect=[["{}", 500, {}], ["{}", 200, {}]]
        )
        client.sleep_async = AsyncMock()

        await client.request_with_retries_async(
            "get",
            "https://api.stripe.com/v1/foo?client_secret=pi_secret_canary",
            {},
            None,
            max_network_retries=1,
        )

        assert client.request_async.call_count == 2
        assert (
            "Initiating retry 1 for request get https://api.stripe.com/v1/foo after"
            in caplog.text
        )
        assert "pi_secret_canary" not in caplog.text

    @pytest.fixture
    def connection_error(self):
        url = "/v1/foo?client_secret=pi_secret_canary"
        try:
            _http_client.RequestsClient()._handle_request_error(
                requests.exceptions.ConnectionError(
                    f"Max retries exceeded with url: {url}"
                )
            )
        except APIConnectionError as e:
            assert "pi_secret_canary" in str(e)
            return e

    def test_retryable_error_log_omits_error_text(
        self, mocker, caplog, connection_error
    ):
        caplog.set_level(logging.INFO, logger="stripe")
        client = _http_client.HTTPClient()
        client.request = mocker.MagicMock(
            side_effect=[connection_error, ["{}", 200, {}]]
        )
        mocker.patch.object(_http_client.time, "sleep")

        client.request_with_retries(
            "get",
            "https://api.stripe.com/v1/foo",
            {},
            None,
            max_network_retries=1,
        )

        assert "Encountered a retryable error ConnectionError" in caplog.text
        assert "pi_secret_canary" not in caplog.text

    @pytest.mark.anyio
    async def test_retryable_error_log_omits_error_text_async(
        self, caplog, connection_error
    ):
        caplog.set_level(logging.INFO, logger="stripe")
        client = _http_client.HTTPClient()
        client.request_async = AsyncMock(
            side_effect=[connection_error, ["{}", 200, {}]]
        )
        client.sleep_async = AsyncMock()

        await client.request_with_retries_async(
            "get",
            "https://api.stripe.com/v1/foo",
            {},
            None,
            max_network_retries=1,
        )

        assert "Encountered a retryable error ConnectionError" in caplog.text
        assert "pi_secret_canary" not in caplog.text

    @staticmethod
    def _last_metrics(client):
        return client._telemetry.last_metrics.payload()

    def _assert_sample(self, sample, **expected):
        assert uuid.UUID(sample["request_metric_id"]).version == 4
        assert isinstance(sample["request_duration_ms"], int)
        assert sample["request_duration_ms"] >= 0
        assert isinstance(sample["request_start_ms"], int)
        for key, value in expected.items():
            assert sample.get(key) == value, key

    def test_records_success_without_request_id(self, mocker):
        stripe.enable_telemetry = True
        client = _http_client.HTTPClient()
        client.request = mocker.MagicMock(return_value=["{}", 200, {}])

        client.request_with_retries("get", "http://fake.url", {}, None)

        sample = self._last_metrics(client)
        self._assert_sample(sample, http_status=200, retry_count=0)
        assert set(sample) == {
            "http_status",
            "request_duration_ms",
            "request_metric_id",
            "request_start_ms",
            "retry_count",
        }

    def test_records_usage_only_when_non_empty(self, mocker):
        stripe.enable_telemetry = True
        client = _http_client.HTTPClient()
        client.request = mocker.MagicMock(return_value=["{}", 200, {}])

        client.request_with_retries(
            "get", "http://fake.url", {}, None, _usage=["a", "b"]
        )
        assert self._last_metrics(client)["usage"] == ["a", "b"]

        client.request_with_retries(
            "get", "http://fake.url", {}, None, _usage=[]
        )
        assert "usage" not in self._last_metrics(client)

    def test_records_request_id_from_lowercase_header(self, mocker):
        stripe.enable_telemetry = True
        client = _http_client.HTTPClient()
        client.request = mocker.MagicMock(
            return_value=["{}", 200, {"request-id": "req_123"}]
        )

        client.request_with_retries("get", "http://fake.url", {}, None)

        self._assert_sample(
            self._last_metrics(client), http_status=200, request_id="req_123"
        )

    def test_records_streaming_response(self, mocker):
        stripe.enable_telemetry = True
        client = _http_client.HTTPClient()
        client.request_stream = mocker.MagicMock(
            return_value=[io.BytesIO(b""), 200, {"Request-Id": "req_s"}]
        )

        client.request_stream_with_retries("get", "http://fake.url", {}, None)

        self._assert_sample(
            self._last_metrics(client), http_status=200, request_id="req_s"
        )

    def test_records_only_final_attempt_after_retries(self, mocker):
        stripe.enable_telemetry = True
        mocker.patch("time.sleep")
        client = _http_client.HTTPClient()
        client.request = mocker.MagicMock(
            side_effect=[
                ["", 502, {"Request-Id": "req_1"}],
                ["{}", 201, {"Request-Id": "req_2"}],
            ]
        )

        client.request_with_retries(
            "get", "http://fake.url", {}, None, max_network_retries=1
        )

        self._assert_sample(
            self._last_metrics(client),
            http_status=201,
            request_id="req_2",
            retry_count=1,
        )

    def test_records_connection_error_without_response(self, mocker):
        stripe.enable_telemetry = True
        client = _http_client.HTTPClient()
        client.request = mocker.MagicMock(
            side_effect=APIConnectionError("boom")
        )

        with pytest.raises(APIConnectionError):
            client.request_with_retries("get", "http://fake.url", {}, None)

        sample = self._last_metrics(client)
        self._assert_sample(sample, error="connection_error", retry_count=0)
        assert "http_status" not in sample
        assert "request_id" not in sample

    def test_records_timeout_error(self, mocker):
        stripe.enable_telemetry = True
        client = _http_client.HTTPClient()
        timeout = APIConnectionError("timed out")
        timeout.__cause__ = TimeoutError("timed out")
        client.request = mocker.MagicMock(side_effect=timeout)

        with pytest.raises(APIConnectionError):
            client.request_with_retries("get", "http://fake.url", {}, None)

        self._assert_sample(self._last_metrics(client), error="timeout")

    def test_records_only_terminal_connection_error(self, mocker):
        stripe.enable_telemetry = True
        mocker.patch("time.sleep")
        client = _http_client.HTTPClient()
        error = APIConnectionError("boom", should_retry=True)
        client.request = mocker.MagicMock(side_effect=[error, error])

        with pytest.raises(APIConnectionError):
            client.request_with_retries(
                "get", "http://fake.url", {}, None, max_network_retries=1
            )

        self._assert_sample(
            self._last_metrics(client),
            error="connection_error",
            retry_count=1,
        )

    def test_carries_previous_telemetry_across_retries(self, mocker):
        stripe.enable_telemetry = True
        mocker.patch("time.sleep")
        client = _http_client.HTTPClient()
        client.request = mocker.MagicMock(return_value=["{}", 200, {}])
        client.request_with_retries("get", "http://fake.url", {}, None)
        previous = self._last_metrics(client)

        client.request = mocker.MagicMock(
            side_effect=[
                APIConnectionError("boom", should_retry=True),
                ["{}", 200, {}],
            ]
        )
        client.request_with_retries(
            "get", "http://fake.url", {}, None, max_network_retries=1
        )

        sent = [c.args[2] for c in client.request.call_args_list]
        assert sent[0] == sent[1]
        assert (
            json.loads(sent[0]["X-Stripe-Client-Telemetry"])[
                "last_request_metrics"
            ]
            == previous
        )

    def test_does_not_record_unexpected_exceptions(self, mocker):
        stripe.enable_telemetry = True
        client = _http_client.HTTPClient()
        client.request = mocker.MagicMock(side_effect=NotImplementedError())

        with pytest.raises(NotImplementedError):
            client.request_with_retries("get", "http://fake.url", {}, None)

        assert client._telemetry.last_metrics is None

    def test_skips_recording_when_uuid_generation_fails(self, mocker):
        stripe.enable_telemetry = True
        mocker.patch("uuid.uuid4", side_effect=RuntimeError("no entropy"))
        client = _http_client.HTTPClient()
        client.request = mocker.MagicMock(return_value=["{}", 200, {}])

        _, code, _ = client.request_with_retries(
            "get", "http://fake.url", {}, None
        )

        assert code == 200
        assert client._telemetry.last_metrics is None

    def test_distinct_metric_ids(self, mocker):
        stripe.enable_telemetry = True
        client = _http_client.HTTPClient()
        client.request = mocker.MagicMock(return_value=["{}", 200, {}])

        client.request_with_retries("get", "http://fake.url", {}, None)
        first = self._last_metrics(client)["request_metric_id"]
        client.request_with_retries("get", "http://fake.url", {}, None)
        assert self._last_metrics(client)["request_metric_id"] != first

    def test_records_nothing_when_telemetry_disabled(self, mocker):
        client = _http_client.HTTPClient()
        client.request = mocker.MagicMock(return_value=["{}", 200, {}])

        client.request_with_retries("get", "http://fake.url", {}, None)

        assert client._telemetry.last_metrics is None

    @pytest.mark.parametrize(
        "body,code,expected_error",
        [
            (b"{}", 200, None),
            (b"invalid", 200, "invalid_response"),
            (b"<html>bad gateway</html>", 502, "invalid_response"),
            (b'{"unexpected": true}', 400, "invalid_response"),
            (
                b'{"error": {"type": "invalid_request_error", "message": "x"}}',
                400,
                "api_error",
            ),
            (b'{"error": "invalid_grant"}', 400, "api_error"),
        ],
    )
    def test_records_response_interpretation_outcome(
        self, mocker, body, code, expected_error
    ):
        stripe.enable_telemetry = True
        client = _TelemetryTestClient()
        client.request = mocker.MagicMock(
            return_value=[body, code, {"Request-Id": "req_x"}]
        )
        requestor = stripe.StripeClient(
            "sk_test_123", http_client=client
        )._requestor

        try:
            requestor.request(
                "get",
                "/v1/balance",
                base_address="api",
            )
        except stripe.StripeError:
            assert expected_error is not None
        else:
            assert expected_error is None

        sample = self._last_metrics(client)
        self._assert_sample(sample, http_status=code, request_id="req_x")
        assert sample.get("error") == expected_error
        assert "bad gateway" not in json.dumps(sample)

    @pytest.mark.anyio
    @pytest.mark.parametrize("anyio_backend", ["asyncio"])
    async def test_streamed_error_is_labeled_in_concurrent_request_header(
        self, anyio_backend
    ):
        stripe.enable_telemetry = True
        body_started = asyncio.Event()
        release_body = asyncio.Event()
        sent_headers = []

        async def error_body():
            body_started.set()
            await release_body.wait()
            yield b'{"error": {"type": "invalid_request_error", "message": "x"}}'

        async def request_stream_async(method, url, headers, post_data=None):
            return error_body(), 400, {"Request-Id": "req_a"}

        async def request_async(method, url, headers, post_data=None):
            sent_headers.append(headers)
            return b"{}", 200, {"Request-Id": "req_b"}

        client = _TelemetryTestClient()
        client.request_stream_async = request_stream_async
        client.request_async = request_async
        requestor = stripe.StripeClient(
            "sk_test_123", http_client=client
        )._requestor

        async def streamed_error():
            with pytest.raises(stripe.InvalidRequestError):
                await requestor.request_stream_async(
                    "get", "/v1/balance", base_address="api"
                )

        async def concurrent_request():
            await body_started.wait()
            await requestor.request_async(
                "get", "/v1/balance", base_address="api"
            )
            release_body.set()

        await asyncio.gather(streamed_error(), concurrent_request())

        reported = json.loads(sent_headers[0]["X-Stripe-Client-Telemetry"])
        assert reported["last_request_metrics"]["request_id"] == "req_a"
        assert reported["last_request_metrics"]["error"] == "api_error"


class ClientTestBase:
    REQUEST_CLIENT: Type[_http_client.HTTPClient]
    valid_url = "https://api.stripe.com/foo"
    # only some clients support proxies
    PROXY = None
    # certain test classes depend on re-initializing the client because they've modified the mocked lib before it goes in
    ALWAYS_INIT_CLIENT = False
    # allow customizing client creation
    CLIENT_KWARGS = None

    @pytest.fixture(autouse=True)
    def disable_telemetry(self):
        orig_enable_telemetry = stripe.enable_telemetry
        stripe.enable_telemetry = False
        yield
        stripe.enable_telemetry = orig_enable_telemetry

    @pytest.fixture
    def make_client(self, mocked_request_lib):
        def _make_client(**kwargs):
            client = self.REQUEST_CLIENT(
                verify_ssl_certs=True,
                proxy=self.PROXY,
                _lib=mocked_request_lib,
                **kwargs,
            )
            # speed up all retries
            client._sleep_time_seconds = (
                lambda num_retries, response=None: 0.0001
            )
            return client

        return _make_client

    @pytest.fixture
    def client(self, make_client):
        return make_client()

    @pytest.fixture
    def make_request(self, make_client, client) -> MakeReqFunc:
        def _make_request(
            method,
            url,
            headers,
            post_data,
            client_kwargs=None,
            max_retries=None,
        ):
            # reuse the fixture client, if possible
            if client_kwargs or self.CLIENT_KWARGS or self.ALWAYS_INIT_CLIENT:
                local_client = make_client(
                    **{
                        **(self.CLIENT_KWARGS or {}),
                        **(client_kwargs or {}),
                    }
                )
            else:
                local_client = client

            return local_client.request_with_retries(
                method,
                url,
                headers,
                post_data,
                max_network_retries=max_retries,
            )

        return _make_request

    @pytest.fixture
    def make_streamed_request(self, make_client, client) -> MakeReqFunc:
        def _make_request_stream(
            method,
            url,
            headers,
            post_data,
            client_kwargs=None,
            max_retries=None,
        ):
            if client_kwargs or self.CLIENT_KWARGS or self.ALWAYS_INIT_CLIENT:
                local_client = make_client(
                    **(client_kwargs or self.CLIENT_KWARGS or {})
                )
            else:
                local_client = client

            return local_client.request_stream_with_retries(
                method,
                url,
                headers,
                post_data,
                max_network_retries=max_retries,
            )

        return _make_request_stream

    @pytest.fixture
    def make_async_request(self, make_client, client) -> MakeReqFunc:
        def _make_request_async(
            method,
            url,
            headers,
            post_data,
            client_kwargs=None,
            max_retries=None,
        ):
            if client_kwargs or self.CLIENT_KWARGS or self.ALWAYS_INIT_CLIENT:
                local_client = make_client(
                    **(client_kwargs or {}),
                    **(self.CLIENT_KWARGS or {}),
                )
            else:
                local_client = client

            return local_client.request_with_retries_async(
                method,
                url,
                headers,
                post_data,
                max_network_retries=max_retries,
            )

        return _make_request_async

    @pytest.fixture
    def make_async_stream_request(self, make_client, client) -> MakeReqFunc:
        async def _make_request_stream_async(
            method,
            url,
            headers,
            post_data,
            client_kwargs=None,
            max_retries=None,
        ):
            if client_kwargs or self.CLIENT_KWARGS or self.ALWAYS_INIT_CLIENT:
                local_client = make_client(
                    **(client_kwargs or {}),
                    **(self.CLIENT_KWARGS or {}),
                )
            else:
                local_client = client

            return await local_client.request_stream_with_retries_async(
                method,
                url,
                headers,
                post_data,
                max_network_retries=max_retries,
            )

        return _make_request_stream_async

    @pytest.fixture
    def mock_response(self):
        def mock_response(mock, body, code):
            raise NotImplementedError(
                "You must implement this in your test subclass"
            )

        return mock_response

    @pytest.fixture
    def mock_error(self):
        def mock_error(mock, error):
            raise NotImplementedError(
                "You must implement this in your test subclass"
            )

        return mock_error

    @pytest.fixture
    def check_call(self):
        def check_call(
            mock, method, abs_url, headers, params, is_streaming=False
        ):
            raise NotImplementedError(
                "You must implement this in your test subclass"
            )

        return check_call

    def test_request(
        self,
        mocked_request_lib,
        make_request: MakeReqFunc,
        mock_response,
        check_call,
    ):
        mock_response(mocked_request_lib, '{"foo": "baz"}', 200)

        for method in VALID_API_METHODS:
            abs_url = self.valid_url
            data = ""

            if method != "post":
                abs_url = f"{abs_url}?{data}"
                data = None

            headers = {"my-header": "header val"}

            body, code, _ = make_request(method, abs_url, headers, data)

            assert code == 200
            assert body == '{"foo": "baz"}'

            check_call(mocked_request_lib, method, abs_url, data, headers)

    def test_request_stream(
        self, mocked_request_lib, make_streamed_request, mock_response
    ):
        for method in VALID_API_METHODS:
            mock_response(mocked_request_lib, "some streamed content", 200)

            abs_url = self.valid_url
            data = ""

            if method != "post":
                abs_url = "%s?%s" % (abs_url, data)
                data = None

            headers = {"my-header": "header val"}

            stream, code, _ = make_streamed_request(
                method, abs_url, headers, data
            )

            assert code == 200

            body_content = None
            # Here we need to convert and align all content on one type (string)
            # as some clients return a string stream others a byte stream.
            if hasattr(stream, "read"):
                body_content = stream.read()
                if hasattr(body_content, "decode"):
                    body_content = body_content.decode("utf-8")
            elif hasattr(stream, "__iter__"):
                body_content = "".join(
                    [chunk.decode("utf-8") for chunk in stream]
                )

            assert body_content == "some streamed content"

    def test_exception(self, mocked_request_lib, mock_error, make_request):
        mock_error(mocked_request_lib)
        with pytest.raises(APIConnectionError):
            make_request("get", self.valid_url, {}, None, mocked_request_lib)


class RequestsVerify(object):
    def __eq__(self, other):
        if not other:
            return False
        normalized = other.replace("\\", "/")
        return normalized.endswith("stripe/data/ca-certificates.crt")


class TestRequestsClient(ClientTestBase):
    REQUEST_CLIENT: Type[_http_client.RequestsClient] = (
        _http_client.RequestsClient
    )
    PROXY = "http://slap/"

    @pytest.fixture
    def session(self):
        return MagicMock()

    @pytest.fixture
    def mock_response(self, session):
        def _mock_response(mock, body, code):
            result = Mock()
            result.content = body
            result.status_code = code
            result.headers = {}
            result.raw = urllib3.response.HTTPResponse(
                body=io.BytesIO(str.encode(body)),
                preload_content=False,
                status=code,
            )

            session.request = MagicMock(return_value=result)
            mock.Session = MagicMock(return_value=session)

        return _mock_response

    @pytest.fixture
    def mock_error(self, session):
        def _mock_error(mock):
            # The first kind of request exceptions we catch
            mock.exceptions.SSLError = Exception
            session.request.side_effect = mock.exceptions.SSLError()
            mock.Session = MagicMock(return_value=session)

        return _mock_error

    @pytest.fixture
    def check_call(self, session):
        def _check_call(
            _,
            method,
            url,
            post_data,
            headers,
            is_streaming=False,
            timeout=80,
            times=None,
        ):
            times = times or 1
            pargs = (method, url)
            kwargs = {
                "headers": headers,
                "data": post_data,
                "verify": RequestsVerify(),
                "proxies": {"http": "http://slap/", "https": "http://slap/"},
                "timeout": timeout,
            }

            if is_streaming:
                kwargs["stream"] = True

            calls = [call(*pargs, **kwargs) for _ in range(times)]
            session.request.assert_has_calls(calls)

        return _check_call

    def test_timeout(
        self, mocked_request_lib, mock_response, check_call, make_request
    ):
        headers = {"my-header": "header val"}
        data = ""
        mock_response(mocked_request_lib, '{"foo": "baz"}', 200)
        make_request(
            "POST", self.valid_url, headers, data, client_kwargs={"timeout": 5}
        )

        check_call(None, "POST", self.valid_url, data, headers, timeout=5)

    def test_request_stream_forwards_stream_param(
        self,
        mocked_request_lib,
        mock_response,
        check_call,
        make_streamed_request: MakeReqFunc,
    ):
        mock_response(mocked_request_lib, "some streamed content", 200)
        make_streamed_request("GET", self.valid_url, {}, None)

        check_call(None, "GET", self.valid_url, None, {}, is_streaming=True)


class TestRequestClientRetryBehavior(TestRequestsClient):
    PROXY = "http://slap/"
    max_retries = 3

    @pytest.fixture
    def response(self):
        def response(code=200, headers=None):
            result = Mock()
            result.content = "{}"
            result.status_code = code
            result.headers = headers or {}
            result.raw = urllib3.response.HTTPResponse(
                body=io.BytesIO(str.encode(result.content)),
                preload_content=False,
                status=code,
            )

            return result

        return response

    @pytest.fixture
    def mock_retry(self, session, mocked_request_lib):
        def _mock_retry(
            retry_error_num=0, no_retry_error_num=0, responses=None
        ):
            if responses is None:
                responses = []
            # Mocking classes of exception we catch. Any group of exceptions
            # with the same inheritance pattern will work
            request_root_error_class = Exception
            mocked_request_lib.exceptions.RequestException = (
                request_root_error_class
            )

            no_retry_parent_class = LookupError
            no_retry_child_class = KeyError
            mocked_request_lib.exceptions.SSLError = no_retry_parent_class
            no_retry_errors = [no_retry_child_class()] * no_retry_error_num

            retry_parent_class = EnvironmentError
            retry_child_class = IOError
            mocked_request_lib.exceptions.Timeout = retry_parent_class
            mocked_request_lib.exceptions.ConnectionError = retry_parent_class
            retry_errors = [retry_child_class()] * retry_error_num

            # Include mock responses as possible side-effects
            # to simulate returning proper results after some exceptions
            session.request.side_effect = (
                retry_errors + no_retry_errors + responses
            )

            mocked_request_lib.Session = MagicMock(return_value=session)
            return mocked_request_lib

        return _mock_retry

    @pytest.fixture
    def check_call_numbers(self, check_call):
        valid_url = self.valid_url

        def _check_call_numbers(times, is_streaming=False):
            check_call(
                None,
                "GET",
                valid_url,
                None,
                {},
                times=times,
                is_streaming=is_streaming,
            )

        return _check_call_numbers

    def test_retry_error_until_response(
        self, mock_retry, response, check_call_numbers, make_request
    ):
        mock_retry(retry_error_num=1, responses=[response(code=202)])
        _, code, _ = make_request(
            "GET", self.valid_url, {}, None, max_retries=self.max_retries
        )
        assert code == 202
        check_call_numbers(2)

    def test_retry_error_until_exceeded(
        self, mock_retry, check_call_numbers, make_request
    ):
        mock_retry(retry_error_num=self.max_retries)
        with pytest.raises(APIConnectionError):
            make_request(
                "GET", self.valid_url, {}, None, max_retries=self.max_retries
            )

        check_call_numbers(self.max_retries)

    def test_no_retry_error(
        self, mock_retry, check_call_numbers, make_request
    ):
        mock_retry(no_retry_error_num=self.max_retries)
        with pytest.raises(APIConnectionError):
            make_request(
                "GET", self.valid_url, {}, None, max_retries=self.max_retries
            )
        check_call_numbers(1)

    def test_retry_codes(
        self, mock_retry, response, check_call_numbers, make_request
    ):
        mock_retry(responses=[response(code=409), response(code=202)])
        _, code, _ = make_request(
            "GET", self.valid_url, {}, None, max_retries=self.max_retries
        )
        assert code == 202
        check_call_numbers(2)

    def test_retry_codes_until_exceeded(
        self, mock_retry, response, check_call_numbers, make_request
    ):
        mock_retry(responses=[response(code=409)] * (self.max_retries + 1))
        _, code, _ = make_request(
            "GET", self.valid_url, {}, None, max_retries=self.max_retries
        )
        assert code == 409
        check_call_numbers(self.max_retries + 1)

    def test_retry_request_stream_error_until_response(
        self,
        mock_retry,
        response,
        check_call_numbers,
        make_streamed_request,
    ):
        mock_retry(retry_error_num=1, responses=[response(code=202)])
        _, code, _ = make_streamed_request(
            "GET", self.valid_url, {}, None, max_retries=self.max_retries
        )
        assert code == 202
        check_call_numbers(2, is_streaming=True)

    def test_retry_request_stream_error_until_exceeded(
        self,
        mock_retry,
        check_call_numbers,
        make_streamed_request,
    ):
        mock_retry(retry_error_num=self.max_retries)
        with pytest.raises(APIConnectionError):
            make_streamed_request(
                "GET", self.valid_url, {}, None, max_retries=self.max_retries
            )

        check_call_numbers(self.max_retries, is_streaming=True)

    def test_no_retry_request_stream_error(
        self,
        mock_retry,
        check_call_numbers,
        make_streamed_request,
    ):
        mock_retry(no_retry_error_num=self.max_retries)
        with pytest.raises(APIConnectionError):
            make_streamed_request(
                "GET", self.valid_url, {}, None, max_retries=self.max_retries
            )
        check_call_numbers(1, is_streaming=True)

    def test_retry_request_stream_codes(
        self,
        mock_retry,
        response,
        check_call_numbers,
        make_streamed_request,
    ):
        mock_retry(responses=[response(code=409), response(code=202)])
        _, code, _ = make_streamed_request(
            "GET", self.valid_url, {}, None, max_retries=self.max_retries
        )
        assert code == 202
        check_call_numbers(2, is_streaming=True)

    def test_retry_request_stream_codes_until_exceeded(
        self,
        mock_retry,
        response,
        check_call_numbers,
        make_streamed_request,
    ):
        mock_retry(responses=[response(code=409)] * (self.max_retries + 1))
        _, code, _ = make_streamed_request(
            "GET", self.valid_url, {}, None, max_retries=self.max_retries
        )
        assert code == 409
        check_call_numbers(self.max_retries + 1, is_streaming=True)

    @pytest.fixture
    def connection_error(self, client):
        def connection_error(given_exception):
            with pytest.raises(APIConnectionError) as error:
                client._handle_request_error(given_exception)
            return error.value

        return connection_error

    def test_handle_request_error_should_retry(
        self, connection_error, mock_retry
    ):
        mocked_lib = mock_retry()

        error = connection_error(mocked_lib.exceptions.Timeout())
        assert error.should_retry

        error = connection_error(mocked_lib.exceptions.ConnectionError())
        assert error.should_retry

    def test_handle_request_error_should_not_retry(
        self, connection_error, mock_retry
    ):
        request_mock = mock_retry()

        error = connection_error(request_mock.exceptions.SSLError())
        assert error.should_retry is False
        assert "not verify Stripe's SSL certificate" in error.user_message

        error = connection_error(request_mock.exceptions.RequestException())
        assert error.should_retry is False

        # Mimic non-requests exception as not being children of Exception,
        # See mock_retry for the exceptions setup
        error = connection_error(BaseException(""))
        assert error.should_retry is False
        assert "configuration issue locally" in error.user_message

    # Skip inherited basic requests client tests
    def test_request(self):
        pass

    def test_exception(self):
        pass

    def test_timeout(self):
        pass


class TestUrlFetchClient(ClientTestBase):
    REQUEST_CLIENT = _http_client.UrlFetchClient

    @pytest.fixture
    def mock_response(self):
        def mock_response(mocked_lib, body, code):
            result = Mock()
            result.content = body
            result.status_code = code
            result.headers = {}

            mocked_lib.fetch = Mock(return_value=result)
            return result

        return mock_response

    @pytest.fixture
    def mock_error(self):
        def mock_error(mock):
            mock.Error = mock.InvalidURLError = Exception
            mock.fetch.side_effect = mock.InvalidURLError()

        return mock_error

    @pytest.fixture
    def check_call(self):
        def check_call(
            mock, method, url, post_data, headers, is_streaming=False
        ):
            mock.fetch.assert_called_with(
                url=url,
                method=method,
                headers=headers,
                validate_certificate=True,
                deadline=55,
                payload=post_data,
            )

        return check_call


class TestUrllibClient(ClientTestBase):
    REQUEST_CLIENT: Type[_http_client.UrllibClient] = _http_client.UrllibClient
    USE_PROXY = False

    request_object: Any

    @pytest.fixture
    def mock_response(self):
        def mock_response(mocked_lib, body, code):
            response = Mock()
            response.read = MagicMock(return_value=body)
            response.code = code
            response.info = Mock(return_value={})

            self.request_object = Mock()
            mocked_lib.Request = Mock(return_value=self.request_object)

            opener = Mock()
            opener.open = Mock(return_value=response)
            mocked_lib.build_opener = Mock(return_value=opener)
            mocked_lib.build_opener.open = opener.open
            mocked_lib.ProxyHandler = Mock(return_value=opener)

            mocked_lib.urlopen = Mock(return_value=response)

        return mock_response

    @pytest.fixture
    def mock_error(self):
        def mock_error(mock):
            mock.urlopen.side_effect = ValueError
            mock.build_opener().open.side_effect = ValueError
            mock.build_opener.reset_mock()

        return mock_error

    @pytest.fixture
    def check_call(self, client):
        def _check_call(
            mocked_lib,
            method,
            url,
            post_data,
            headers,
            is_streaming=False,
        ):
            if isinstance(post_data, str):
                post_data = post_data.encode("utf-8")

            mocked_lib.Request.assert_called_with(url, post_data, headers)

            if client._proxy:
                assert isinstance(client._proxy, dict)
                mocked_lib.ProxyHandler.assert_called_with(client._proxy)
                mocked_lib.build_opener.open.assert_called_with(
                    self.request_object
                )
                assert not mocked_lib.urlopen.called
            else:
                mocked_lib.urlopen.assert_called_with(self.request_object)
                assert not mocked_lib.build_opener.called
                assert not mocked_lib.build_opener.open.called

        return _check_call


class TestUrllibClientHttpsProxy(TestUrllibClient):
    USE_PROXY = True
    ALWAYS_INIT_CLIENT = True


class TestPycurlClient(ClientTestBase):
    REQUEST_CLIENT: Type[_http_client.PycurlClient] = _http_client.PycurlClient
    ALWAYS_INIT_CLIENT = True

    @pytest.fixture
    def curl_mock(self):
        return Mock()

    @pytest.fixture
    def request_mock(self, mocker, mocked_request_lib, curl_mock):
        mocked_request_lib.Curl = Mock(return_value=curl_mock)
        return curl_mock

    @pytest.fixture
    def bio_mock(self, mocker):
        bio_patcher = mocker.patch("stripe._http_client.BytesIO")
        bio_mock = Mock()
        bio_patcher.return_value = bio_mock
        return bio_mock

    @pytest.fixture
    def mock_response(self, mocker, bio_mock):
        def mock_response(mock, body, code):
            bio_mock.getvalue = mocker.MagicMock(
                return_value=body.encode("utf-8")
            )
            bio_mock.read = mocker.MagicMock(return_value=body.encode("utf-8"))
            # Set up the getinfo method on the curl instance
            curl_instance = mock.Curl()
            curl_instance.getinfo = mocker.MagicMock(return_value=code)

        return mock_response

    @pytest.fixture
    def mock_error(self):
        def _mock_error(mock):
            class FakeException(BaseException):
                @property
                def args(self):
                    return ("foo", "bar")

            # Set the pycurl.error class on the mocked lib
            mock.error = FakeException
            # Create a curl mock that will raise the exception on perform()
            curl_instance = MagicMock()
            curl_instance.perform.side_effect = FakeException()
            mock.Curl.return_value = curl_instance

        return _mock_error

    @pytest.fixture
    def check_call(self, client):
        def _check_call(
            mocked_lib, method, url, post_data, headers, is_streaming=False
        ):
            # The mock parameter should be the curl instance, but it's being passed the mocked_request_lib
            # Get the actual curl mock instance
            curl_mock = mocked_lib.Curl()

            if client._proxy:
                proxy = client._get_proxy(url)
                assert proxy is not None
                if proxy.hostname:
                    curl_mock.setopt.assert_any_call(
                        mocked_lib.PROXY, proxy.hostname
                    )
                if proxy.port:
                    curl_mock.setopt.assert_any_call(
                        mocked_lib.PROXYPORT, proxy.port
                    )
                if proxy.username or proxy.password:
                    curl_mock.setopt.assert_any_call(
                        mocked_lib.PROXYUSERPWD,
                        "%s:%s" % (proxy.username, proxy.password),
                    )

            # A note on methodology here: we don't necessarily need to verify
            # _every_ call to setopt, but check a few of them to make sure the
            # right thing is happening. Keep an eye specifically on conditional
            # statements where things are more likely to go wrong.
            curl_mock.setopt.assert_any_call(mocked_lib.NOSIGNAL, 1)
            curl_mock.setopt.assert_any_call(mocked_lib.URL, url)

            if method == "get":
                curl_mock.setopt.assert_any_call(mocked_lib.HTTPGET, 1)
            elif method == "post":
                curl_mock.setopt.assert_any_call(mocked_lib.POST, 1)
            else:
                curl_mock.setopt.assert_any_call(
                    mocked_lib.CUSTOMREQUEST, method.upper()
                )

            curl_mock.perform.assert_any_call()

        return _check_call

    def test_request_rejects_header_injection(
        self, mocked_request_lib, make_request: MakeReqFunc, mock_response
    ):
        mock_response(mocked_request_lib, '{"foo": "baz"}', 200)

        hostile_headers = [
            {"Stripe-Context": "acct_123\r\nX-Injected: 1"},
            {"Stripe-Request-Trigger": "event=evt_1\nX-Injected: 1"},
            {"Authorization": "Bearer sk_test_123\r\n"},
            {"Authorization": "Bearer sk_test_123\0"},
            {"X-Injected\r\nEvil": "value"},
        ]

        for headers in hostile_headers:
            with pytest.raises(ValueError):
                make_request("get", self.valid_url, headers, None)

    @pytest.mark.parametrize(
        "client_kwargs,expected_connect_timeout,expected_timeout",
        [
            ({}, 30, 80),
            ({"connect_timeout": 5, "timeout": 10}, 5, 10),
            ({"connect_timeout": 5}, 5, 80),
            ({"timeout": 10}, 30, 10),
        ],
    )
    def test_timeout(
        self,
        mocked_request_lib,
        mock_response,
        make_request,
        client_kwargs,
        expected_connect_timeout,
        expected_timeout,
    ):
        mock_response(mocked_request_lib, '{"foo": "baz"}', 200)
        make_request(
            "GET", self.valid_url, {}, None, client_kwargs=client_kwargs
        )

        curl_mock = mocked_request_lib.Curl()
        curl_mock.setopt.assert_any_call(
            mocked_request_lib.CONNECTTIMEOUT, expected_connect_timeout
        )
        curl_mock.setopt.assert_any_call(
            mocked_request_lib.TIMEOUT, expected_timeout
        )

    def test_timeout_stream(
        self, mocked_request_lib, mock_response, make_streamed_request
    ):
        mock_response(mocked_request_lib, "some streamed content", 200)
        make_streamed_request(
            "GET",
            self.valid_url,
            {},
            None,
            client_kwargs={"connect_timeout": 5, "timeout": 10},
        )

        curl_mock = mocked_request_lib.Curl()
        curl_mock.setopt.assert_any_call(mocked_request_lib.CONNECTTIMEOUT, 5)
        curl_mock.setopt.assert_any_call(mocked_request_lib.TIMEOUT, 10)

    def test_timeout_reapplied_after_reset(
        self, mocked_request_lib, mock_response, make_client
    ):
        mock_response(mocked_request_lib, '{"foo": "baz"}', 200)
        client = make_client(connect_timeout=5, timeout=10)

        client.request("get", self.valid_url, {})
        client.request("get", self.valid_url, {})

        curl_mock = mocked_request_lib.Curl()
        # reset() clears every option, so each request must set the
        # timeouts again after its own reset() call.
        relevant_calls = [
            c
            for c in curl_mock.mock_calls
            if c == call.reset()
            or (
                c[0] == "setopt"
                and c[1][0]
                in (
                    mocked_request_lib.CONNECTTIMEOUT,
                    mocked_request_lib.TIMEOUT,
                )
            )
        ]
        assert (
            relevant_calls
            == [
                call.reset(),
                call.setopt(mocked_request_lib.CONNECTTIMEOUT, 5),
                call.setopt(mocked_request_lib.TIMEOUT, 10),
            ]
            * 2
        )

    def test_positional_args(self, mocked_request_lib):
        client = self.REQUEST_CLIENT(False, None, None, mocked_request_lib)

        assert client.pycurl is mocked_request_lib
        assert client._verify_ssl_certs is False
        assert client._connect_timeout == 30
        assert client._timeout == 80

        # Timeouts are keyword-only so they can't be confused with each
        # other or with the existing positional parameters.
        with pytest.raises(TypeError):
            self.REQUEST_CLIENT(
                False,
                None,
                None,
                mocked_request_lib,
                10,  # pyright: ignore[reportGeneralTypeIssues]
            )

    @pytest.fixture
    def created_curls(self, mocked_request_lib):
        curls: List[Mock] = []

        def make_curl():
            curl = Mock()
            curl.getinfo.return_value = 200
            curls.append(curl)
            return curl

        mocked_request_lib.Curl = Mock(side_effect=make_curl)
        return curls

    @staticmethod
    def setopt_values(curl, option):
        return [
            c.args[1]
            for c in curl.setopt.call_args_list
            if c.args[0] == option
        ]

    @pytest.mark.parametrize(
        "interim_response",
        [
            "",
            "HTTP/1.1 100 Continue\r\n\r\n",
            "HTTP/1.1 200 Connection established\r\n\r\n",
        ],
    )
    def test_parse_headers_reads_the_final_response(
        self, mocked_request_lib, interim_response
    ):
        client = self.REQUEST_CLIENT(_lib=mocked_request_lib)

        headers = client.parse_headers(
            interim_response
            + "HTTP/1.1 200 OK\r\n"
            + "Request-Id: req_123\r\n"
            + "Stripe-Should-Retry: false\r\n\r\n"
        )

        assert headers == {
            "request-id": "req_123",
            "stripe-should-retry": "false",
        }

    def test_parse_headers_without_headers(self, mocked_request_lib):
        client = self.REQUEST_CLIENT(_lib=mocked_request_lib)

        assert client.parse_headers("") == {}
        assert client.parse_headers("HTTP/1.1 200 OK\r\n\r\n") == {}

    def test_uses_one_curl_handle_per_thread(
        self, mocked_request_lib, created_curls
    ):
        client = self.REQUEST_CLIENT(proxy=self.PROXY, _lib=mocked_request_lib)

        client.request("get", self.valid_url, {})
        client.request("get", self.valid_url, {})
        assert len(created_curls) == 1

        errors: List[BaseException] = []

        def request_in_thread():
            try:
                client.request("get", self.valid_url, {})
            except BaseException as e:
                errors.append(e)

        thread = threading.Thread(target=request_in_thread)
        thread.start()
        thread.join(timeout=5)

        assert errors == []
        assert len(created_curls) == 2
        assert created_curls[0] is not created_curls[1]

    def test_concurrent_requests_do_not_share_curl_state(
        self, mocked_request_lib
    ):
        client = self.REQUEST_CLIENT(proxy=self.PROXY, _lib=mocked_request_lib)
        url_a = "https://api.stripe.com/v1/payouts"
        url_b = "https://api.stripe.com/v1/transfers"
        a_performing = threading.Event()
        release_a = threading.Event()
        errors: List[BaseException] = []

        # Hold request A inside perform() until request B has fully run. If the
        # threads shared a handle, B's settings would replace A's mid-request.
        def block_first_perform():
            if not a_performing.is_set():
                a_performing.set()
                assert release_a.wait(timeout=5)

        def request_a():
            try:
                client.request(
                    "post", url_a, {"Authorization": "Bearer sk_test_A"}, "a=1"
                )
            except BaseException as e:
                errors.append(e)

        curl_a = Mock()
        curl_a.getinfo.return_value = 200
        curl_a.perform.side_effect = block_first_perform
        curl_b = Mock()
        curl_b.getinfo.return_value = 200
        mocked_request_lib.Curl = Mock(side_effect=[curl_a, curl_b])

        thread_a = threading.Thread(target=request_a)
        thread_a.start()
        assert a_performing.wait(timeout=5)

        client.request(
            "post", url_b, {"Authorization": "Bearer sk_test_B"}, "b=2"
        )
        release_a.set()
        thread_a.join(timeout=5)

        assert errors == []
        lib = mocked_request_lib
        assert self.setopt_values(curl_a, lib.URL) == [url_a]
        assert self.setopt_values(curl_a, lib.POSTFIELDS) == ["a=1"]
        assert self.setopt_values(curl_a, lib.HTTPHEADER) == [
            ["Authorization: Bearer sk_test_A"]
        ]
        assert self.setopt_values(curl_b, lib.URL) == [url_b]
        assert self.setopt_values(curl_b, lib.POSTFIELDS) == ["b=2"]
        assert self.setopt_values(curl_b, lib.HTTPHEADER) == [
            ["Authorization: Bearer sk_test_B"]
        ]

    def test_close_closes_this_threads_curl_handle(
        self, mocked_request_lib, created_curls
    ):
        client = self.REQUEST_CLIENT(proxy=self.PROXY, _lib=mocked_request_lib)
        client.request("get", self.valid_url, {})

        client.close()

        created_curls[0].close.assert_called_once_with()
        client.request("get", self.valid_url, {})
        assert len(created_curls) == 2


class TestPycurlClientHttpProxy(TestPycurlClient):
    PROXY = "http://user:withPwd@slap:8888/"


class TestPycurlClientHttpsProxy(TestPycurlClient):
    PROXY = {"http": "http://slap:8888/", "https": "http://slap2:444/"}


class TestAPIEncode:
    def test_encode_dict(self):
        body = {"foo": {"dob": {"month": 1}, "name": "bat"}}

        values = [t for t in _api_encode(body)]

        assert ("foo[dob][month]", 1) in values
        assert ("foo[name]", "bat") in values

    def test_encode_array(self):
        body = {"foo": [{"dob": {"month": 1}, "name": "bat"}]}

        values = [t for t in _api_encode(body)]

        assert ("foo[0][dob][month]", 1) in values
        assert ("foo[0][name]", "bat") in values

    def test_encode_v2_array(self):
        body = {"foo": [{"dob": {"month": 1}, "name": "bat"}]}

        values = [t for t in _api_encode(body)]

        assert ("foo[0][dob][month]", 1) in values
        assert ("foo[0][name]", "bat") in values


class TestHTTPXClient(ClientTestBase):
    REQUEST_CLIENT: Type[_http_client.HTTPXClient] = _http_client.HTTPXClient
    PROXY = "http://slap/"
    # ALWAYS_INIT_CLIENT= True
    CLIENT_KWARGS = {"allow_sync_methods": True}

    @pytest.fixture
    def request_mock(self, mocked_request_lib):
        # Set up the httpx2 library mock structure
        async_client_instance = Mock()
        sync_client_instance = Mock()

        mocked_request_lib.AsyncClient = Mock(
            return_value=async_client_instance
        )
        mocked_request_lib.Client = Mock(return_value=sync_client_instance)

        return mocked_request_lib

    @pytest.fixture
    def mock_response(self, request_mock):
        def _mock_response(mock, body="", code=200):
            result = Mock()
            result.content = body

            async def aiter_bytes():
                yield bytes(body, "utf-8")

            def iter_bytes():
                yield bytes(body, "utf-8")

            result.aiter_bytes = aiter_bytes
            result.iter_bytes = iter_bytes
            result.status_code = code
            result.headers = {}

            async def do_buffered(*args, **kwargs):
                return result

            async def do_stream(*args, **kwargs):
                return result

            async_mock = AsyncMock(side_effect=do_buffered)
            async_mock_stream = AsyncMock(side_effect=do_stream)

            request_mock.Client().send = Mock(return_value=result)
            request_mock.Client().request = Mock(return_value=result)
            request_mock.AsyncClient().send = async_mock_stream
            request_mock.AsyncClient().request = async_mock
            return result

        return _mock_response

    @pytest.fixture
    def mock_error(self, mocker, request_mock):
        def _mock_error(mock):
            # The first kind of request exceptions we catch
            mock.exceptions.SSLError = Exception
            request_mock.AsyncClient().request.side_effect = (
                mock.exceptions.SSLError()
            )

        return _mock_error

    @pytest.fixture
    def check_call(self, request_mock, mocker):
        def _check_call(
            mock,
            method,
            url,
            post_data,
            headers,
            is_streaming=False,
            timeout=80,
            times=None,
        ):
            times = times or 1
            args = (method, url)
            kwargs = {
                "headers": headers,
                "content": post_data or None,
                "timeout": timeout,
            }

            if is_streaming:
                kwargs["stream"] = True

            calls = [mocker.call(*args, **kwargs) for _ in range(times)]
            request_mock.Client().request.assert_has_calls(calls)

        return _check_call

    @pytest.fixture
    def check_call_async(self, request_mock, mocker):
        def _check_call_async(
            mock,
            method,
            url,
            post_data,
            headers,
            is_streaming=False,
            timeout=80,
            times=None,
        ):
            times = times or 1
            args = (method, url)
            kwargs = {
                "headers": headers,
                "content": post_data or None,
                "timeout": timeout,
            }

            if is_streaming:
                kwargs["stream"] = True

            calls = [mocker.call(*args, **kwargs) for _ in range(times)]
            request_mock.AsyncClient().request.assert_has_calls(calls)

        return _check_call_async

    @pytest.mark.anyio
    async def test_request_async(
        self, request_mock, mock_response, check_call_async, make_async_request
    ):
        mock_response(request_mock, '{"foo": "baz"}', 200)

        for method in VALID_API_METHODS:
            abs_url = self.valid_url
            data = {}

            if method != "post":
                abs_url = "%s?%s" % (abs_url, data)
                data = {}

            headers = {"my-header": "header val"}
            body, code, _ = await make_async_request(
                method, abs_url, headers, data
            )
            assert code == 200
            assert body == '{"foo": "baz"}'

            check_call_async(request_mock, method, abs_url, data, headers)

    @pytest.mark.anyio
    async def test_request_stream_async(
        self,
        mocker,
        request_mock,
        mock_response,
        check_call,
        make_async_stream_request,
    ):
        for method in VALID_API_METHODS:
            mock_response(request_mock, "some streamed content", 200)

            abs_url = self.valid_url
            data = ""

            if method != "post":
                abs_url = "%s?%s" % (abs_url, data)
                data = None

            headers = {"my-header": "header val"}

            stream, code, _ = await make_async_stream_request(
                method, abs_url, headers, data
            )

            assert code == 200

            # Here we need to convert and align all content on one type (string)
            # as some clients return a string stream others a byte stream.
            body_content = b"".join([x async for x in stream])
            if hasattr(body_content, "decode"):
                body_content = body_content.decode("utf-8")

            assert body_content == "some streamed content"

            mocker.resetall()

    @pytest.mark.anyio
    async def test_exception(
        self, request_mock, mock_error, make_async_request
    ):
        mock_error(request_mock)
        with pytest.raises(stripe.APIConnectionError):
            await make_async_request("get", self.valid_url, {}, None)

    @pytest.mark.anyio
    def test_timeout(
        self, request_mock, mock_response, check_call, make_request
    ):
        headers = {"my-header": "header val"}
        data = {}
        mock_response(request_mock, '{"foo": "baz"}', 200)
        make_request("POST", self.valid_url, headers, data, {"timeout": 5})

        check_call(
            request_mock, "POST", self.valid_url, data, headers, timeout=5
        )

    @pytest.mark.anyio
    async def test_timeout_async(
        self, request_mock, mock_response, check_call_async, make_async_request
    ):
        headers = {"my-header": "header val"}
        data = {}
        mock_response(request_mock, '{"foo": "baz"}', 200)
        await make_async_request(
            "POST", self.valid_url, headers, data, {"timeout": 5}
        )

        check_call_async(
            request_mock, "POST", self.valid_url, data, headers, timeout=5
        )

    @pytest.mark.anyio
    async def test_request_stream_forwards_stream_param(self):
        # TODO
        pass

    def test_timeout_none_is_forwarded(self, request_mock):
        client = self.REQUEST_CLIENT(timeout=None, _lib=request_mock)

        _, kwargs = client._get_request_args_kwargs(
            "get", "http://foo", {}, None
        )
        assert kwargs["timeout"] is None

    @pytest.mark.anyio
    async def test_proxy_request_with_real_httpx(self):
        # Nothing listens on port 9, so the request fails, but it has to fail
        # while connecting to the proxy rather than while building the call.
        client = _http_client.HTTPXClient(
            proxy="http://127.0.0.1:9", allow_sync_methods=True
        )

        with pytest.raises(stripe.APIConnectionError) as excinfo:
            await client.request_async("get", "http://stripe.invalid/", {})
        assert not isinstance(excinfo.value.__cause__, TypeError)

        with pytest.raises(stripe.APIConnectionError) as excinfo:
            client.request("get", "http://stripe.invalid/", {})
        assert not isinstance(excinfo.value.__cause__, TypeError)

        await client.close_async()

    @pytest.mark.anyio
    async def test_close_async_closes_both_clients(self, request_mock):
        request_mock.AsyncClient().aclose = AsyncMock()
        client = self.REQUEST_CLIENT(
            allow_sync_methods=True, _lib=request_mock
        )

        await client.close_async()

        request_mock.AsyncClient().aclose.assert_called_once()
        request_mock.Client().close.assert_called_once()

    @pytest.mark.anyio
    async def test_close_async_without_sync_client(self, request_mock):
        request_mock.AsyncClient().aclose = AsyncMock()
        client = self.REQUEST_CLIENT(
            allow_sync_methods=False, _lib=request_mock
        )

        await client.close_async()

        request_mock.AsyncClient().aclose.assert_called_once()
        request_mock.Client().close.assert_not_called()

    def test_allow_sync_methods(self, request_mock, mock_response):
        client = self.REQUEST_CLIENT(_lib=request_mock)
        assert client._client is None
        with pytest.raises(RuntimeError):
            client.request("GET", "http://foo", {})
        with pytest.raises(RuntimeError):
            client.request_stream("GET", "http://foo", {})
        client = self.REQUEST_CLIENT(
            allow_sync_methods=True, _lib=request_mock
        )
        assert client._client is not None
        mock_response(request_mock, '{"foo": "baz"}', 200)
        client.request("GET", "http://foo", {})
        mock_response(request_mock, '{"foo": "baz"}', 200)
        client.request_stream("GET", "http://foo", {})


class TestHTTPXClientRetryBehavior(TestHTTPXClient):
    responses = None
    max_retries = 3
    ALWAYS_INIT_CLIENT = True

    @pytest.fixture
    def mock_retry(self, mocked_request_lib):
        def _mock_retry(
            retry_error_num=0, no_retry_error_num=0, responses=None
        ):
            # Store the mocked request lib for use in make_client

            if responses is None:
                responses = []
            # Mocking classes of exception we catch. Any group of exceptions
            # with the same inheritance pattern will work
            request_root_error_class = Exception
            mocked_request_lib.exceptions.RequestException = (
                request_root_error_class
            )

            no_retry_parent_class = LookupError
            no_retry_child_class = KeyError
            mocked_request_lib.exceptions.SSLError = no_retry_parent_class
            no_retry_errors = [no_retry_child_class()] * no_retry_error_num

            retry_parent_class = EnvironmentError
            retry_child_class = IOError
            mocked_request_lib.exceptions.Timeout = retry_parent_class
            mocked_request_lib.exceptions.ConnectionError = retry_parent_class
            retry_errors = [retry_child_class()] * retry_error_num
            # Include mock responses as possible side-effects
            # to simulate returning proper results after some exceptions

            results = retry_errors + no_retry_errors + responses

            mocked_request_lib.AsyncClient().request = AsyncMock(
                side_effect=results
            )
            self.responses = results

            return mocked_request_lib

        return _mock_retry

    @pytest.fixture
    def check_call_numbers(self, check_call_async):
        valid_url = self.valid_url

        def _check_call_numbers(times, is_streaming=False):
            check_call_async(
                None,
                "GET",
                valid_url,
                {},
                {},
                times=times,
                is_streaming=is_streaming,
            )

        return _check_call_numbers

    @pytest.fixture
    def make_async_request_with_args(self, make_async_request):
        async def _make_async_request():
            return await make_async_request(
                "GET", self.valid_url, {}, None, max_retries=self.max_retries
            )

        return _make_async_request

    @pytest.mark.anyio
    async def test_retry_error_until_response(
        self,
        mock_retry,
        mock_response,
        check_call_numbers,
        request_mock,
        make_async_request_with_args,
    ):
        mock_retry(
            retry_error_num=1,
            responses=[mock_response(request_mock, code=202)],
        )
        _, code, _ = await make_async_request_with_args()
        assert code == 202
        check_call_numbers(2)

    @pytest.mark.anyio
    async def test_retry_error_until_exceeded(
        self, mock_retry, make_async_request_with_args, check_call_numbers
    ):
        mock_retry(retry_error_num=3)
        with pytest.raises(stripe.APIConnectionError):
            await make_async_request_with_args()
        check_call_numbers(self.max_retries)

    @pytest.mark.anyio
    async def test_no_retry_error(
        self, mock_retry, make_async_request_with_args, check_call_numbers
    ):
        mock_retry(no_retry_error_num=self.max_retries)
        with pytest.raises(stripe.APIConnectionError):
            await make_async_request_with_args()
        check_call_numbers(1)

    @pytest.mark.anyio
    async def test_retry_codes(
        self,
        mock_retry,
        mock_response,
        make_async_request_with_args,
        request_mock,
        check_call_numbers,
    ):
        mock_retry(
            responses=[
                mock_response(request_mock, code=409),
                mock_response(request_mock, code=202),
            ]
        )
        _, code, _ = await make_async_request_with_args()
        assert code == 202
        check_call_numbers(2)

    @pytest.mark.anyio
    async def test_retry_codes_until_exceeded(
        self,
        mock_retry,
        mock_response,
        make_async_request_with_args,
        request_mock,
        check_call_numbers,
    ):
        mock_retry(
            responses=[mock_response(request_mock, code=409)]
            * (self.max_retries + 1)
        )
        _, code, _ = await make_async_request_with_args()
        assert code == 409
        check_call_numbers(self.max_retries + 1)

    @pytest.fixture
    def connection_error(self, client):
        def _connection_error(given_exception):
            with pytest.raises(stripe.APIConnectionError) as error:
                client._handle_request_error(given_exception)
            return error.value

        return _connection_error

    def test_handle_request_error_should_retry(
        self, connection_error, mock_retry
    ):
        request_mock = mock_retry()

        error = connection_error(request_mock.exceptions.Timeout())
        assert error.should_retry

        error = connection_error(request_mock.exceptions.ConnectionError())
        assert error.should_retry

    # Skip inherited basic client tests
    def test_request(self):
        pass

    def test_request_async(self):
        pass

    def test_timeout(self):
        pass

    def test_timeout_async(self):
        pass


class TestHTTPXClientTimeout:
    @pytest.fixture(params=["httpx2", "httpx"])
    def lib(self, request):
        return importlib.import_module(request.param)

    @pytest.fixture
    def other_lib(self, lib):
        name = "httpx" if lib.__name__ == "httpx2" else "httpx2"
        return importlib.import_module(name)

    @pytest.mark.parametrize("timeout", [None, 5, 2.5, 80])
    def test_numeric_timeout_is_unchanged(self, lib, timeout):
        client = HTTPXClient(timeout=timeout, _lib=lib)

        assert client._timeout == timeout

    def test_timeout_from_same_lib_is_unchanged(self, lib):
        timeout = lib.Timeout(30.0, connect=5.0)

        client = HTTPXClient(timeout=timeout, _lib=lib)

        assert client._timeout is timeout

    @pytest.mark.parametrize("timeout", [None, 0, 0.0])
    def test_falsy_timeout_disables_request_timeout(self, lib, timeout):
        client = HTTPXClient(timeout=timeout, _lib=lib)

        _, kwargs = client._get_request_args_kwargs(
            "get", "https://foo", {}, None
        )

        assert kwargs["timeout"] is None

    def test_timeout_from_other_lib_is_converted(self, lib, other_lib):
        timeout = other_lib.Timeout(30.0, connect=5.0, read=10.0)

        client = HTTPXClient(timeout=timeout, _lib=lib)

        assert isinstance(client._timeout, lib.Timeout)
        assert client._timeout == lib.Timeout(30.0, connect=5.0, read=10.0)

    @pytest.mark.anyio
    async def test_converted_timeout_is_accepted_by_request(
        self, lib, other_lib
    ):
        seen = {}

        def handler(request):
            seen.update(request.extensions["timeout"])
            return lib.Response(200, request=request, content=b"{}")

        client = HTTPXClient(
            timeout=other_lib.Timeout(5.0, read=1.0), _lib=lib
        )
        client._client_async = lib.AsyncClient(
            transport=lib.MockTransport(handler)
        )

        _, status, _ = await client.request_async(
            "get", "https://api.stripe.com/", {}, None
        )

        assert status == 200
        assert seen == {"connect": 5.0, "read": 1.0, "write": 5.0, "pool": 5.0}


class TestAIOHTTPClient(ClientTestBase):
    REQUEST_CLIENT: Type[_http_client.AIOHTTPClient] = (
        _http_client.AIOHTTPClient
    )
    PROXY = "http://slap/"

    @pytest.fixture
    def mock_response(self, mocker, mocked_request_lib):
        def mock_response(mock, body=None, code=200):
            if body is None:
                body = {}

            class Content:
                def __aiter__(self):
                    async def chunk():
                        yield (
                            bytes(body, "utf-8")
                            if isinstance(body, str)
                            else body
                        )

                    return chunk()

                async def read(self):
                    return body

            class Result:
                def __init__(self):
                    self.content = Content()
                    self.status = code
                    self.headers = {}

            result = Result()

            mocked_request_lib.ClientSession().request = AsyncMock(
                return_value=result
            )
            return result

        return mock_response

    @pytest.fixture
    def mock_error(self, mocker, mocked_request_lib):
        def mock_error(mock):
            # The first kind of request exceptions we catch
            mock.exceptions.SSLError = Exception
            mocked_request_lib.ClientSession().request.side_effect = (
                mock.exceptions.SSLError()
            )

        return mock_error

    @pytest.fixture
    def check_call(self, mocked_request_lib, mocker):
        def check_call(
            mock,
            method,
            url,
            post_data,
            headers,
            is_streaming=False,
            timeout=80,
            times=None,
        ):
            times = times or 1
            args = (method, url)
            kwargs = {
                "headers": headers,
                "data": post_data or {},
                "timeout": timeout,
                "proxies": {"http": "http://slap/", "https": "http://slap/"},
            }

            if is_streaming:
                kwargs["stream"] = True

            calls = [mocker.call(*args, **kwargs) for _ in range(times)]
            mocked_request_lib.ClientSession().request.assert_has_calls(calls)

        return check_call

    @pytest.fixture
    def check_call_async(self, mocked_request_lib, mocker):
        def check_call_async(
            method,
            url,
            post_data,
            headers,
            is_streaming=False,
            timeout=80,
            times=None,
        ):
            times = times or 1
            args = (method, url)
            kwargs = {
                "headers": headers,
                "data": post_data,
                "timeout": timeout,
                "proxy": "http://slap/",
            }

            calls = [mocker.call(*args, **kwargs) for _ in range(times)]
            mocked_request_lib.ClientSession().request.assert_has_calls(calls)

        return check_call_async

    def test_request(self):
        pass

    def test_request_stream(self):
        pass

    @pytest.mark.parametrize("anyio_backend", ["asyncio"])
    @pytest.mark.anyio
    async def test_request_async(
        self,
        mocked_request_lib,
        mock_response,
        check_call_async,
        make_async_request,
    ):
        mock_response(mocked_request_lib, '{"foo": "baz"}', 200)

        for method in VALID_API_METHODS:
            abs_url = self.valid_url
            data = {}

            if method != "post":
                abs_url = "%s?%s" % (abs_url, data)
                data = {}

            headers = {"my-header": "header val"}
            body, code, _ = await make_async_request(
                method, abs_url, headers, data
            )
            assert code == 200
            assert body == '{"foo": "baz"}'

            check_call_async(method, abs_url, data, headers)

    @pytest.mark.parametrize("anyio_backend", ["asyncio"])
    @pytest.mark.anyio
    async def test_request_stream_async(
        self,
        mocked_request_lib,
        mock_response,
        make_async_stream_request,
    ):
        for method in VALID_API_METHODS:
            mock_response(mocked_request_lib, "some streamed content", 200)

            abs_url = self.valid_url
            data = ""

            if method != "post":
                abs_url = "%s?%s" % (abs_url, data)
                data = None

            headers = {"my-header": "header val"}

            stream, code, _ = await make_async_stream_request(
                method, abs_url, headers, data
            )

            assert code == 200

            # Here we need to convert and align all content on one type (string)
            # as some clients return a string stream others a byte stream.
            body_content = b"".join([x async for x in stream])
            if hasattr(body_content, "decode"):
                body_content = body_content.decode("utf-8")

            assert body_content == "some streamed content"

    @pytest.mark.parametrize("anyio_backend", ["asyncio"])
    @pytest.mark.anyio
    async def test_exception(
        self, mocked_request_lib, mock_error, make_async_request
    ):
        mock_error(mocked_request_lib)
        with pytest.raises(stripe.APIConnectionError):
            await make_async_request("get", self.valid_url, {}, None)

    def test_timeout(self):
        pass

    @pytest.mark.parametrize("anyio_backend", ["asyncio"])
    @pytest.mark.anyio
    async def test_timeout_async(
        self,
        mocked_request_lib,
        mock_response,
        check_call_async,
        make_async_request,
    ):
        headers = {"my-header": "header val"}
        data = {}
        mock_response(mocked_request_lib, '{"foo": "baz"}', 200)
        await make_async_request(
            "POST", self.valid_url, headers, data, client_kwargs={"timeout": 5}
        )

        check_call_async(
            "POST",
            self.valid_url,
            data,
            headers,
            timeout=5,
        )

    @pytest.mark.parametrize("anyio_backend", ["asyncio"])
    @pytest.mark.anyio
    async def test_request_stream_forwards_stream_param(self):
        # TODO
        pass

    def test_timeout_none_is_forwarded(self, mocked_request_lib):
        client = self.REQUEST_CLIENT(timeout=None, _lib=mocked_request_lib)

        _, kwargs = client._get_request_args_kwargs(
            "get", "http://foo", {}, None
        )
        assert kwargs["timeout"] is None

    @pytest.mark.parametrize("timeout", [0, 0.0])
    def test_zero_timeout_is_forwarded_as_none(
        self, mocked_request_lib, timeout
    ):
        client = self.REQUEST_CLIENT(timeout=timeout, _lib=mocked_request_lib)

        _, kwargs = client._get_request_args_kwargs(
            "get", "http://foo", {}, None
        )
        assert kwargs["timeout"] is None

    def test_proxy_for_a_single_scheme(self, mocked_request_lib):
        client = self.REQUEST_CLIENT(
            proxy={"https": "http://slap/"}, _lib=mocked_request_lib
        )

        _, https_kwargs = client._get_request_args_kwargs(
            "get", "https://foo", {}, None
        )
        _, http_kwargs = client._get_request_args_kwargs(
            "get", "http://foo", {}, None
        )
        assert https_kwargs["proxy"] == "http://slap/"
        assert "proxy" not in http_kwargs

    def test_each_scheme_uses_its_own_proxy(self, mocked_request_lib):
        client = self.REQUEST_CLIENT(
            proxy={"http": "http://slap/", "https": "http://slop/"},
            _lib=mocked_request_lib,
        )

        _, https_kwargs = client._get_request_args_kwargs(
            "get", "https://foo", {}, None
        )
        _, http_kwargs = client._get_request_args_kwargs(
            "get", "http://foo", {}, None
        )
        assert https_kwargs["proxy"] == "http://slop/"
        assert http_kwargs["proxy"] == "http://slap/"


class TestAIOHTTPClientRetryBehavior(TestAIOHTTPClient):
    responses = None
    _mocked_request_lib = None
    max_retries = 3

    @pytest.mark.parametrize("anyio_backend", ["asyncio"])
    @pytest.mark.parametrize(
        "error_type", [aiohttp.ClientPayloadError, asyncio.TimeoutError]
    )
    @pytest.mark.parametrize("max_retries", [0, 2])
    @pytest.mark.anyio
    async def test_body_read_error_until_exceeded(
        self,
        mocked_request_lib,
        mock_response,
        make_async_request,
        error_type,
        max_retries,
    ):
        response = mock_response(mocked_request_lib)
        read_errors = [
            error_type("Response body read failed")
            for _ in range(max_retries + 1)
        ]
        response.content.read = AsyncMock(side_effect=read_errors)

        with pytest.raises(stripe.APIConnectionError) as exc_info:
            await make_async_request(
                "GET", self.valid_url, {}, None, max_retries=max_retries
            )

        assert exc_info.value.should_retry is True
        assert exc_info.value.__cause__ is read_errors[-1]
        assert mocked_request_lib.ClientSession().request.await_count == (
            max_retries + 1
        )
        assert response.content.read.await_count == max_retries + 1

    @pytest.mark.parametrize("anyio_backend", ["asyncio"])
    @pytest.mark.parametrize(
        "error_type", [aiohttp.ClientPayloadError, asyncio.TimeoutError]
    )
    @pytest.mark.anyio
    async def test_body_read_error_until_response(
        self,
        mocked_request_lib,
        mock_response,
        make_async_request,
        error_type,
    ):
        failed_response = mock_response(mocked_request_lib)
        failed_response.content.read = AsyncMock(
            side_effect=error_type("Response body read failed")
        )
        successful_response = mock_response(
            mocked_request_lib, b"complete response", code=202
        )
        successful_response.headers = {"Content-Type": "application/json"}
        successful_response.content.read = AsyncMock(
            wraps=successful_response.content.read
        )
        request = mocked_request_lib.ClientSession().request
        request.side_effect = lambda *args, **kwargs: (
            failed_response
            if request.await_count == 1
            else successful_response
        )

        result = await make_async_request(
            "GET", self.valid_url, {}, None, max_retries=2
        )

        assert result == (
            b"complete response",
            202,
            {"Content-Type": "application/json"},
        )
        assert request.await_count == 2
        failed_response.content.read.assert_awaited_once_with()
        successful_response.content.read.assert_awaited_once_with()

    @pytest.mark.parametrize("anyio_backend", ["asyncio"])
    @pytest.mark.anyio
    async def test_body_read_cancellation(
        self, mocked_request_lib, mock_response, make_async_request
    ):
        response = mock_response(mocked_request_lib)
        cancellation = asyncio.CancelledError()
        response.content.read = AsyncMock(side_effect=cancellation)

        with pytest.raises(asyncio.CancelledError) as exc_info:
            await make_async_request(
                "GET", self.valid_url, {}, None, max_retries=2
            )

        assert exc_info.value is cancellation
        assert mocked_request_lib.ClientSession().request.await_count == 1
        response.content.read.assert_awaited_once_with()

    @pytest.fixture
    def mock_retry(self, mocked_request_lib):
        def mock_retry(
            retry_error_num=0, no_retry_error_num=0, responses=None
        ):
            # Store the mocked request lib for use in make_client
            self._mocked_request_lib = mocked_request_lib

            if responses is None:
                responses = []
            # Mocking classes of exception we catch. Any group of exceptions
            # with the same inheritance pattern will work
            request_root_error_class = Exception
            mocked_request_lib.exceptions.RequestException = (
                request_root_error_class
            )

            no_retry_parent_class = LookupError
            no_retry_child_class = KeyError
            mocked_request_lib.exceptions.SSLError = no_retry_parent_class
            no_retry_errors = [no_retry_child_class()] * no_retry_error_num

            retry_parent_class = EnvironmentError
            retry_child_class = IOError
            mocked_request_lib.exceptions.Timeout = retry_parent_class
            mocked_request_lib.exceptions.ConnectionError = retry_parent_class
            retry_errors = [retry_child_class()] * retry_error_num
            # Include mock responses as possible side-effects
            # to simulate returning proper results after some exceptions

            results = retry_errors + no_retry_errors + responses

            mocked_request_lib.ClientSession().request = AsyncMock(
                side_effect=results
            )
            self.responses = results

            return mocked_request_lib

        return mock_retry

    @pytest.fixture
    def check_call_numbers(self, check_call_async):
        valid_url = self.valid_url

        def check_call_numbers(times, is_streaming=False):
            check_call_async(
                "GET",
                valid_url,
                None,
                {},
                times=times,
                is_streaming=is_streaming,
            )

        return check_call_numbers

    @pytest.fixture
    def make_async_request_with_args(self, make_async_request):
        async def _make_async_request():
            return await make_async_request(
                "GET", self.valid_url, {}, None, max_retries=self.max_retries
            )

        return _make_async_request

    @pytest.mark.parametrize("anyio_backend", ["asyncio"])
    @pytest.mark.anyio
    async def test_retry_error_until_response(
        self,
        mock_retry,
        mock_response,
        check_call_numbers,
        mocked_request_lib,
        make_async_request_with_args,
    ):
        mock_retry(
            retry_error_num=1,
            responses=[mock_response(mocked_request_lib, code=202)],
        )
        _, code, _ = await make_async_request_with_args()
        assert code == 202
        check_call_numbers(2)

    @pytest.mark.parametrize("anyio_backend", ["asyncio"])
    @pytest.mark.anyio
    async def test_retry_error_until_exceeded(
        self, mock_retry, check_call_numbers, make_async_request_with_args
    ):
        mock_retry(retry_error_num=self.max_retries)
        with pytest.raises(stripe.APIConnectionError):
            await make_async_request_with_args()

        check_call_numbers(self.max_retries)

    @pytest.mark.parametrize("anyio_backend", ["asyncio"])
    @pytest.mark.anyio
    async def test_no_retry_error(
        self, mock_retry, check_call_numbers, make_async_request_with_args
    ):
        mock_retry(no_retry_error_num=self.max_retries)
        with pytest.raises(stripe.APIConnectionError):
            await make_async_request_with_args()
        check_call_numbers(1)

    @pytest.mark.parametrize("anyio_backend", ["asyncio"])
    @pytest.mark.anyio
    async def test_retry_codes(
        self,
        mock_retry,
        mock_response,
        mocked_request_lib,
        check_call_numbers,
        make_async_request_with_args,
    ):
        mock_retry(
            responses=[
                mock_response(mocked_request_lib, code=409),
                mock_response(mocked_request_lib, code=202),
            ]
        )
        _, code, _ = await make_async_request_with_args()
        assert code == 202
        check_call_numbers(2)

    @pytest.mark.parametrize("anyio_backend", ["asyncio"])
    @pytest.mark.anyio
    async def test_retry_codes_until_exceeded(
        self,
        mock_retry,
        mock_response,
        mocked_request_lib,
        check_call_numbers,
        make_async_request_with_args,
    ):
        mock_retry(
            responses=[mock_response(mocked_request_lib, code=409)]
            * (self.max_retries + 1)
        )
        _, code, _ = await make_async_request_with_args()
        assert code == 409
        check_call_numbers(self.max_retries + 1)

    def connection_error(self, client, given_exception):
        with pytest.raises(stripe.APIConnectionError) as error:
            client._handle_request_error(given_exception)
        return error.value

    @pytest.mark.parametrize("anyio_backend", ["asyncio"])
    @pytest.mark.anyio
    async def test_handle_request_error_should_retry(
        self, mock_retry, anyio_backend
    ):
        client = self.REQUEST_CLIENT()
        mocked_request_lib = mock_retry()

        error = self.connection_error(
            client, mocked_request_lib.exceptions.Timeout()
        )
        assert error.should_retry

        error = self.connection_error(
            client, mocked_request_lib.exceptions.ConnectionError()
        )
        assert error.should_retry

    # Skip inherited basic client tests
    def test_request(self):
        pass

    def test_request_async(self):
        pass

    def test_timeout(self):
        pass

    def test_timeout_async(self):
        pass


class TestLiveHTTPClients:
    """
    Tests that actually make HTTP requests in order to test functionality (like https)
    end to end.
    """

    @pytest.mark.anyio
    async def test_httpx_request_async_https(self):
        """
        Test to ensure that httpx2 https calls succeed by making a live test call
        to the public stripe API.
        """
        method = "get"
        abs_url = "https://api.stripe.com/v1/balance"
        data = {}

        client = _http_client.HTTPXClient(verify_ssl_certs=True)
        # the public test secret key, as found on https://docs.stripe.com/keys#obtain-api-keys
        test_api_key = "sk_test_BQokikJOvBiI2HlWgH4olfQ2"
        basic_auth = base64.b64encode(
            (test_api_key + ":").encode("utf-8")
        ).decode("utf-8")
        headers = {"Authorization": "Basic " + basic_auth}

        _, code, _ = await client.request_with_retries_async(
            method, abs_url, headers, data
        )
        assert code >= 200 and code < 400

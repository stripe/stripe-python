import asyncio
import io
import json
import logging
import threading
import time
import traceback
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import parse_qs, urlparse

import pytest
import requests

import stripe
from stripe import StripeClient
from stripe._error import (
    AuthenticationError,
    PermissionError as StripePermissionError,
    StripeWorkloadIdentityError,
)
from stripe._http_client import HTTPClient
from stripe._api_requestor import _needs_idempotency_key
from stripe._workload_identity import (
    WORKLOAD_IDENTITY_TOKEN_URL,
    WorkloadIdentityCredentials,
    WorkloadIdentityTokenResponse,
    post_workload_identity_token,
    post_workload_identity_token_async,
)

# Obviously fake values: none of these are, or resemble, real credentials.
FAKE_CLIENT_ID = "oacli_test_fake_client_id"
FAKE_ASSERTION = "fake.workload.identity.assertion"
FAKE_TOKEN = "rk_test_fake_granted_key_1"
FAKE_TOKEN_2 = "rk_test_fake_granted_key_2"
FAKE_API_KEY = "sk_test_fake_api_key"

EMPTY_LIST = {"object": "list", "data": [], "has_more": False, "url": ""}
UNAUTHORIZED = (
    401,
    {
        "error": {
            "type": "invalid_request_error",
            "message": "Expired API Key provided",
        }
    },
)


class RecordedRequest(object):
    def __init__(self, method, url, headers, post_data):
        self.method = method
        self.url = url
        self.headers = dict(headers)
        self.post_data = post_data

    @property
    def authorization(self):
        return self.headers.get("Authorization")


class FakeApiHttpClient(HTTPClient):
    """
    Records resource requests and answers them from a handler. It only
    implements the single-attempt `request`, so the real retry logic in
    `HTTPClient` runs around it.
    """

    name = "fake"

    def __init__(self, handler):
        super(FakeApiHttpClient, self).__init__()
        self._handler = handler
        self.requests = []
        self.streams = []
        self._lock = threading.Lock()

    def _answer(self, method, url, headers, post_data):
        with self._lock:
            call_number = len(self.requests)
            request = RecordedRequest(method, url, headers, post_data)
            self.requests.append(request)
        return self._handler(request, call_number)

    def request(self, method, url, headers, post_data=None, **_):
        status, body = self._answer(method, url, headers, post_data)
        return json.dumps(body), status, {}

    def request_stream(self, method, url, headers, post_data=None, **_):
        status, body = self._answer(method, url, headers, post_data)
        stream = io.BytesIO(json.dumps(body).encode("utf-8"))
        self.streams.append(stream)
        return stream, status, {}

    async def request_async(self, method, url, headers, post_data=None, **_):
        status, body = self._answer(method, url, headers, post_data)
        return json.dumps(body).encode("utf-8"), status, {}

    async def request_stream_async(
        self, method, url, headers, post_data=None, **_
    ):
        status, body = self._answer(method, url, headers, post_data)
        stream = FakeAsyncStream(json.dumps(body).encode("utf-8"))
        self.streams.append(stream)
        return stream, status, {}

    async def sleep_async(self, secs):
        pass

    def authorizations(self):
        return [r.authorization for r in self.requests]

    def close(self):
        pass


class FakeAsyncStream(object):
    """An async byte stream that records whether it was read to the end."""

    def __init__(self, data):
        self._data = data
        self.drained = False

    def __aiter__(self):
        return self._iterate()

    async def _iterate(self):
        yield self._data
        self.drained = True


class FakeTokenTransport(object):
    """Stands in for the fixed-endpoint token exchange."""

    def __init__(self, queue):
        self.bodies = []
        # Consumed in order; the last entry is reused once the rest are gone.
        self.queue = queue
        self.entered = threading.Event()
        self._gate = None
        self._async_gate = None

    def gate(self):
        self._gate = threading.Event()

    def release(self):
        assert self._gate is not None
        self._gate.set()

    def gate_async(self):
        self._async_gate = asyncio.Event()

    def release_async(self):
        assert self._async_gate is not None
        self._async_gate.set()

    def _next(self):
        nxt = self.queue.pop(0) if len(self.queue) > 1 else self.queue[0]
        if isinstance(nxt, Exception):
            raise nxt
        return nxt

    def post(self, body):
        self.bodies.append(body)
        self.entered.set()
        if self._gate is not None:
            assert self._gate.wait(10), "gate was never released"
        return self._next()

    async def post_async(self, body):
        self.bodies.append(body)
        self.entered.set()
        if self._async_gate is not None:
            await asyncio.wait_for(self._async_gate.wait(), 10)
        return self._next()


def token_response(access_token, **extra):
    body = {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": 3600,
        "scope": "workload",
    }
    body.update(extra)
    # `None` stands for "omit this field".
    body = {k: v for k, v in body.items() if v is not None}
    return WorkloadIdentityTokenResponse(200, json.dumps(body))


def rejection(status, **body):
    return WorkloadIdentityTokenResponse(
        status, json.dumps(body), request_id="req_fake"
    )


class FakeProvider(object):
    def __init__(self, assertion=FAKE_ASSERTION, provider="azure"):
        self.provider = provider
        self.assertion = assertion
        self.calls = 0

    def get_identity_assertion(self):
        self.calls += 1
        if isinstance(self.assertion, Exception):
            raise self.assertion
        return self.assertion


class FakeAsyncProvider(FakeProvider):
    def __init__(self, **kwargs):
        super(FakeAsyncProvider, self).__init__(**kwargs)
        self.async_calls = 0

    async def get_identity_assertion_async(self):
        self.async_calls += 1
        if isinstance(self.assertion, Exception):
            raise self.assertion
        return self.assertion


def ok_handler(_request, _call_number):
    return 200, EMPTY_LIST


def authorization_handler(rejected_token, rejected=UNAUTHORIZED):
    def handler(request, _call_number):
        if request.authorization == f"Bearer {rejected_token}":
            return rejected
        return 200, EMPTY_LIST

    return handler


class Harness(object):
    def __init__(self, client, http, transport, provider, credentials):
        self.client = client
        self.http = http
        self.transport = transport
        self.provider = provider
        self.credentials = credentials


@pytest.fixture
def build_client():
    def build(
        handler=ok_handler,
        exchanges=None,
        provider=None,
        client_id=FAKE_CLIENT_ID,
        **client_kwargs,
    ):
        http = FakeApiHttpClient(handler)
        provider = provider or FakeProvider()
        transport = FakeTokenTransport(
            exchanges or [token_response(FAKE_TOKEN)]
        )
        client_kwargs.setdefault("max_network_retries", 0)
        client = StripeClient.for_workload_identity(
            client_id, provider, http_client=http, **client_kwargs
        )
        credentials = client._requestor._workload_identity
        assert credentials is not None
        # Private test seam: the exchange destination is never configurable.
        credentials._transport = transport.post
        credentials._transport_async = transport.post_async
        return Harness(client, http, transport, provider, credentials)

    return build


def list_customers(client, **kwargs):
    return client.v1.customers.list(**kwargs)


async def list_customers_async(client, **kwargs):
    return await client.v1.customers.list_async(**kwargs)


class TestApiKeyConstructionIsUnchanged(object):
    def test_builds_a_working_client_from_an_api_key(self):
        http = FakeApiHttpClient(ok_handler)
        client = StripeClient(FAKE_API_KEY, http_client=http)

        list_customers(client)

        assert client._requestor._workload_identity is None
        assert http.authorizations() == [f"Bearer {FAKE_API_KEY}"]

    def test_empty_api_key_is_not_workload_identity(self):
        http = FakeApiHttpClient(ok_handler)
        client = StripeClient("", http_client=http)

        list_customers(client)

        assert client._requestor._workload_identity is None
        assert http.authorizations() == ["Bearer "]

    def test_none_api_key_still_raises(self):
        with pytest.raises(AuthenticationError, match="No API key provided"):
            StripeClient(None)  # type: ignore

    def test_other_kwargs_behave_as_before(self):
        client = StripeClient(
            FAKE_API_KEY, stripe_account="acct_fake", max_network_retries=3
        )
        assert client._requestor.stripe_account == "acct_fake"
        assert client._requestor._options.max_network_retries == 3


class TestForWorkloadIdentityValidation(object):
    @pytest.mark.parametrize(
        "client_id", ["ca_123", "sk_test_123", "rk_test_123", ""]
    )
    def test_does_not_pre_validate_client_id_shape(self, client_id):
        StripeClient.for_workload_identity(
            client_id,
            FakeProvider(),
            http_client=FakeApiHttpClient(ok_handler),
        )

    def test_forwards_unrecognized_client_id_and_surfaces_rejection(
        self, build_client
    ):
        h = build_client(
            client_id="ca_123",
            exchanges=[
                rejection(
                    400,
                    error="invalid_client",
                    error_description="unknown client",
                )
            ],
        )

        with pytest.raises(
            StripeWorkloadIdentityError, match="invalid_client"
        ):
            list_customers(h.client)

        assert parse_qs(h.transport.bodies[0])["client_id"] == ["ca_123"]

    def test_rejects_a_missing_provider(self):
        with pytest.raises(
            StripeWorkloadIdentityError,
            match="requires a workload identity provider",
        ):
            StripeClient.for_workload_identity(FAKE_CLIENT_ID, None)  # type: ignore

    def test_rejects_a_provider_without_get_identity_assertion(self):
        class NoMethod(object):
            provider = "azure"

        with pytest.raises(
            StripeWorkloadIdentityError, match=r"get_identity_assertion\(\)"
        ):
            StripeClient.for_workload_identity(FAKE_CLIENT_ID, NoMethod())  # type: ignore

    def test_rejects_a_provider_without_an_identifier(self):
        class NoIdentifier(object):
            def get_identity_assertion(self):
                return "x"

        with pytest.raises(
            StripeWorkloadIdentityError, match="provider identifier"
        ):
            StripeClient.for_workload_identity(FAKE_CLIENT_ID, NoIdentifier())  # type: ignore

    @pytest.mark.parametrize("provider", ["aws", "gcp"])
    def test_rejects_unsupported_cloud_providers(self, provider):
        with pytest.raises(
            StripeWorkloadIdentityError,
            match=f"Unsupported workload identity cloud provider '{provider}'",
        ):
            StripeClient.for_workload_identity(
                FAKE_CLIENT_ID,
                FakeProvider(provider=provider),  # type: ignore
            )

    def test_rejects_api_key_kwarg(self):
        with pytest.raises(TypeError, match="api_key"):
            StripeClient.for_workload_identity(
                FAKE_CLIENT_ID,
                FakeProvider(),
                api_key=FAKE_API_KEY,  # type: ignore
            )

    def test_oauth_client_id_kwarg_does_not_collide(self):
        client = StripeClient.for_workload_identity(
            FAKE_CLIENT_ID, FakeProvider(), client_id="ca_oauth"
        )
        assert client._options.client_id == "ca_oauth"

    def test_builds_a_client_in_workload_identity_mode(self, build_client):
        h = build_client()

        assert h.credentials.client_id == FAKE_CLIENT_ID
        assert h.credentials.identity_provider is h.provider
        assert h.client.v1.customers is not None
        # Nothing is acquired at construction time.
        assert h.provider.calls == 0
        assert h.transport.bodies == []


class TestTokenExchange(object):
    def test_exchanges_lazily_on_first_request_and_applies_key(
        self, build_client
    ):
        h = build_client()
        assert h.transport.bodies == []

        list_customers(h.client)

        assert h.provider.calls == 1
        assert len(h.transport.bodies) == 1
        assert h.http.authorizations() == [f"Bearer {FAKE_TOKEN}"]

    def test_sends_the_documented_form_encoded_grant(self, build_client):
        h = build_client()

        list_customers(h.client)

        params = parse_qs(h.transport.bodies[0])
        assert params == {
            "grant_type": ["urn:ietf:params:oauth:grant-type:jwt-bearer"],
            "client_id": [FAKE_CLIENT_ID],
            "assertion": [FAKE_ASSERTION],
        }

    def test_posts_to_fixed_endpoint_ignoring_client_config(
        self, build_client, mocker
    ):
        post = mocker.patch(
            "requests.post",
            return_value=mocker.Mock(
                status_code=200,
                text=token_response(FAKE_TOKEN).body,
                headers={},
            ),
        )
        http = FakeApiHttpClient(ok_handler)
        client = StripeClient.for_workload_identity(
            FAKE_CLIENT_ID,
            FakeProvider(),
            http_client=http,
            # Deliberately hostile configuration: it must not move the token
            # exchange off access.stripe.com.
            base_addresses={
                "api": "http://workload-identity.example.com:1234"
            },
        )

        list_customers(client)

        assert post.call_count == 1
        assert post.call_args[0][0] == (
            "https://access.stripe.com/wif/oauth2/token"
        )
        assert post.call_args[1]["allow_redirects"] is False
        assert http.authorizations() == [f"Bearer {FAKE_TOKEN}"]
        # The resource request still honours the configured base address.
        resource_url = urlparse(http.requests[0].url)
        assert resource_url.scheme == "http"
        assert resource_url.netloc == "workload-identity.example.com:1234"

    def test_reports_a_rejected_exchange_with_the_server_code(
        self, build_client
    ):
        h = build_client(
            exchanges=[
                rejection(
                    400,
                    error="invalid_client",
                    error_description="service principal not found or not "
                    "enabled for workload identity",
                )
            ]
        )

        with pytest.raises(StripeWorkloadIdentityError) as exc_info:
            list_customers(h.client)

        err = exc_info.value
        assert "invalid_client" in str(err)
        assert "service principal not found" in str(err)
        assert "not enabled for workload identity" in str(err)
        assert "Azure" in str(err)
        assert err.code == "invalid_client"
        assert err.http_status == 400
        assert err.request_id == "req_fake"

    def test_reports_a_malformed_success_response_without_caching_it(
        self, build_client
    ):
        h = build_client(
            exchanges=[
                WorkloadIdentityTokenResponse(
                    200, json.dumps({"token_type": "bearer"})
                )
            ]
        )

        with pytest.raises(
            StripeWorkloadIdentityError, match="without a usable access_token"
        ):
            list_customers(h.client)

        assert h.credentials._peek_cached_token() is None

    def test_reports_an_unparseable_success_response(self, build_client):
        h = build_client(
            exchanges=[WorkloadIdentityTokenResponse(200, "<html>nope</html>")]
        )

        with pytest.raises(
            StripeWorkloadIdentityError, match="without a usable access_token"
        ):
            list_customers(h.client)

        assert h.credentials._peek_cached_token() is None

    def test_reports_a_transport_failure(self, build_client):
        cause = ConnectionResetError("socket hang up")
        h = build_client(exchanges=[cause])

        with pytest.raises(StripeWorkloadIdentityError) as exc_info:
            list_customers(h.client)

        assert WORKLOAD_IDENTITY_TOKEN_URL in str(exc_info.value)
        assert exc_info.value.__cause__ is cause

    def test_reports_an_assertion_provider_failure(self, build_client):
        cause = RuntimeError("not running on Azure")
        h = build_client(provider=FakeProvider(cause))

        with pytest.raises(StripeWorkloadIdentityError) as exc_info:
            list_customers(h.client)

        assert (
            "Unable to obtain a workload identity assertion from 'azure'"
            in str(exc_info.value)
        )
        assert "test API key" in str(exc_info.value)
        assert exc_info.value.__cause__ is cause
        assert h.transport.bodies == []

    def test_rejects_an_empty_assertion(self, build_client):
        h = build_client(provider=FakeProvider(""))

        with pytest.raises(
            StripeWorkloadIdentityError, match="returned an empty assertion"
        ):
            list_customers(h.client)

        assert h.transport.bodies == []

    def test_does_not_fall_back_to_another_auth_mode(self, build_client):
        h = build_client(exchanges=[rejection(400, error="invalid_client")])

        with pytest.raises(StripeWorkloadIdentityError):
            list_customers(h.client)

        assert h.http.requests == []


class TestCachingAndProactiveRefresh(object):
    def test_reuses_the_cached_key_before_the_threshold(self, build_client):
        h = build_client()
        now = [1000.0]
        h.credentials._now = lambda: now[0]

        list_customers(h.client)
        now[0] += 54 * 60
        list_customers(h.client)

        assert len(h.transport.bodies) == 1
        assert h.provider.calls == 1

    def test_refreshes_once_the_key_is_two_minutes_from_expiry(
        self, build_client
    ):
        h = build_client(
            exchanges=[
                token_response(FAKE_TOKEN),
                token_response(FAKE_TOKEN_2),
            ]
        )
        now = [1000.0]
        h.credentials._now = lambda: now[0]

        list_customers(h.client)
        now[0] += 58 * 60
        list_customers(h.client)

        assert len(h.transport.bodies) == 2
        assert h.provider.calls == 2
        assert h.http.authorizations() == [
            f"Bearer {FAKE_TOKEN}",
            f"Bearer {FAKE_TOKEN_2}",
        ]

    @pytest.mark.parametrize(
        "expires_in", [None, "nope", -1, 0, float("nan"), True, 120]
    )
    def test_rejects_a_missing_malformed_or_short_expires_in(
        self, build_client, expires_in
    ):
        if expires_in is None:
            response = token_response(FAKE_TOKEN, expires_in=None)
        else:
            response = token_response(FAKE_TOKEN, expires_in=expires_in)
        h = build_client(exchanges=[response])

        with pytest.raises(StripeWorkloadIdentityError):
            h.credentials.get_token()

        assert h.credentials._peek_cached_token() is None
        assert len(h.transport.bodies) == 1

    def test_honours_a_shorter_expires_in(self, build_client):
        h = build_client(
            exchanges=[
                token_response(FAKE_TOKEN, expires_in=600),
                token_response(FAKE_TOKEN_2),
            ]
        )
        now = [1000.0]
        h.credentials._now = lambda: now[0]

        list_customers(h.client)
        now[0] += 4 * 60
        list_customers(h.client)
        assert len(h.transport.bodies) == 1

        # 600s lifetime - 120s margin = refresh at 8 minutes.
        now[0] += 4 * 60
        list_customers(h.client)
        assert len(h.transport.bodies) == 2

    def test_keeps_the_key_only_in_memory_on_the_credentials(
        self, build_client
    ):
        h = build_client()
        list_customers(h.client)

        assert h.credentials._peek_cached_token() == FAKE_TOKEN
        assert FAKE_TOKEN not in json.dumps(
            h.client._requestor._options.to_dict()
        )
        assert FAKE_TOKEN not in repr(h.credentials)
        assert FAKE_TOKEN not in repr(h.client._requestor._options.to_dict())


class TestSingleFlightExchange(object):
    def _spy_on_joins(self, credentials, expected):
        """Sets an event once `expected` callers have reached the exchange."""
        all_joined = threading.Event()
        joins = []
        original = credentials._join_or_start_exchange_locked

        def spy():
            result = original()
            joins.append(1)
            if len(joins) == expected:
                all_joined.set()
            return result

        credentials._join_or_start_exchange_locked = spy
        return all_joined

    def test_collapses_simultaneous_first_requests(self, build_client):
        h = build_client()
        h.transport.gate()
        all_joined = self._spy_on_joins(h.credentials, 4)

        with ThreadPoolExecutor(4) as pool:
            futures = [pool.submit(list_customers, h.client) for _ in range(4)]
            assert all_joined.wait(10)
            h.transport.release()
            for future in futures:
                future.result(timeout=10)

        assert h.provider.calls == 1
        assert len(h.transport.bodies) == 1
        assert h.http.authorizations() == [f"Bearer {FAKE_TOKEN}"] * 4

    def test_collapses_simultaneous_refreshes(self, build_client):
        # Both requests must be in flight with the first key before either is
        # rejected, otherwise a late starter would just pick up the new key.
        both_in_flight = threading.Barrier(2)
        stale = authorization_handler(FAKE_TOKEN)

        def handler(request, call_number):
            if request.authorization == f"Bearer {FAKE_TOKEN}":
                both_in_flight.wait(10)
            return stale(request, call_number)

        h = build_client(
            exchanges=[
                token_response(FAKE_TOKEN),
                token_response(FAKE_TOKEN_2),
            ],
            handler=handler,
        )
        # Warm the cache with the key that is about to start failing.
        h.credentials.get_token()
        assert len(h.transport.bodies) == 1

        with ThreadPoolExecutor(2) as pool:
            futures = [pool.submit(list_customers, h.client) for _ in range(2)]
            for future in futures:
                future.result(timeout=10)

        # Two 401s, but only one refresh exchange between them.
        assert len(h.transport.bodies) == 2
        assert h.provider.calls == 2
        assert Counter(h.http.authorizations()) == {
            f"Bearer {FAKE_TOKEN}": 2,
            f"Bearer {FAKE_TOKEN_2}": 2,
        }

    def test_clears_a_failed_exchange_so_a_later_call_can_retry(
        self, build_client
    ):
        h = build_client(
            exchanges=[
                rejection(500, error="server_error"),
                token_response(FAKE_TOKEN),
            ]
        )

        with pytest.raises(StripeWorkloadIdentityError):
            list_customers(h.client)
        assert len(h.transport.bodies) == 1

        list_customers(h.client)
        assert len(h.transport.bodies) == 2

    def test_reports_one_failed_exchange_to_every_waiting_caller(
        self, build_client
    ):
        h = build_client(exchanges=[rejection(400, error="invalid_client")])
        h.transport.gate()
        all_joined = self._spy_on_joins(h.credentials, 4)

        def attempt():
            try:
                list_customers(h.client)
            except StripeWorkloadIdentityError as e:
                return e
            return None

        with ThreadPoolExecutor(4) as pool:
            futures = [pool.submit(attempt) for _ in range(4)]
            assert all_joined.wait(10)
            h.transport.release()
            results = [f.result(timeout=10) for f in futures]

        assert all(isinstance(r, StripeWorkloadIdentityError) for r in results)
        assert len(h.transport.bodies) == 1
        assert h.credentials._in_flight is None

    def test_stale_failure_does_not_erase_a_newer_key(self, build_client):
        h = build_client(exchanges=[token_response(FAKE_TOKEN_2)])

        # Simulate a key installed by another request after this one was signed.
        h.credentials.get_token()
        h.transport.queue = [token_response("rk_test_fake_granted_key_3")]

        token = h.credentials.refresh_token(FAKE_TOKEN)

        assert token == FAKE_TOKEN_2
        assert h.credentials._peek_cached_token() == FAKE_TOKEN_2
        assert len(h.transport.bodies) == 1

    def test_refresh_of_the_current_key_exchanges_again(self, build_client):
        h = build_client(
            exchanges=[
                token_response(FAKE_TOKEN),
                token_response(FAKE_TOKEN_2),
            ]
        )
        h.credentials.get_token()

        assert h.credentials.refresh_token(FAKE_TOKEN) == FAKE_TOKEN_2
        assert len(h.transport.bodies) == 2


class TestRefreshAndReplayOn401(object):
    def test_refreshes_once_and_replays_the_request(self, build_client):
        h = build_client(
            exchanges=[
                token_response(FAKE_TOKEN),
                token_response(FAKE_TOKEN_2),
            ],
            handler=authorization_handler(FAKE_TOKEN),
        )

        customers = list_customers(h.client)

        assert customers.data == []
        assert len(h.transport.bodies) == 2
        assert h.http.authorizations() == [
            f"Bearer {FAKE_TOKEN}",
            f"Bearer {FAKE_TOKEN_2}",
        ]

    def test_returns_the_second_401_without_refreshing_again(
        self, build_client
    ):
        h = build_client(
            exchanges=[
                token_response(FAKE_TOKEN),
                token_response(FAKE_TOKEN_2),
            ],
            handler=lambda *_: UNAUTHORIZED,
        )

        with pytest.raises(
            AuthenticationError, match="Expired API Key provided"
        ):
            list_customers(h.client)

        assert len(h.http.requests) == 2
        assert len(h.transport.bodies) == 2

    def test_does_not_refresh_for_non_401_failures(self, build_client):
        h = build_client(
            handler=lambda *_: (
                403,
                {
                    "error": {
                        "type": "invalid_request_error",
                        "message": "nope",
                    }
                },
            )
        )

        with pytest.raises(StripePermissionError, match="nope"):
            list_customers(h.client)

        assert len(h.http.requests) == 1
        assert len(h.transport.bodies) == 1

    def test_stays_bounded_with_network_retries(self, build_client, mocker):
        mocker.patch.object(time, "sleep")
        h = build_client(
            max_network_retries=1,
            exchanges=[
                token_response(FAKE_TOKEN),
                token_response(FAKE_TOKEN_2),
            ],
            handler=lambda _request, call_number: (
                (500, {"error": {"type": "api_error", "message": "try again"}})
                if call_number == 0
                else UNAUTHORIZED
            ),
        )

        with pytest.raises(
            AuthenticationError, match="Expired API Key provided"
        ):
            list_customers(h.client)

        # 500 -> network retry, 401 -> auth replay, 401 -> give up.
        assert len(h.http.requests) == 3
        assert len(h.transport.bodies) == 2

    def test_preserves_body_and_idempotency_key_across_the_replay(
        self, build_client
    ):
        h = build_client(
            exchanges=[
                token_response(FAKE_TOKEN),
                token_response(FAKE_TOKEN_2),
            ],
            handler=lambda request, _n: (
                UNAUTHORIZED
                if request.authorization == f"Bearer {FAKE_TOKEN}"
                else (200, {"id": "cus_fake", "object": "customer"})
            ),
        )

        h.client.v1.customers.create({"email": "fake@example.com"})

        first, second = h.http.requests
        assert first.post_data == "email=fake%40example.com"
        assert second.post_data == first.post_data
        assert first.headers["Idempotency-Key"]
        assert (
            second.headers["Idempotency-Key"]
            == first.headers["Idempotency-Key"]
        )
        assert len(h.transport.bodies) == 2

    def test_keeps_a_caller_supplied_idempotency_key(self, build_client):
        h = build_client(
            exchanges=[
                token_response(FAKE_TOKEN),
                token_response(FAKE_TOKEN_2),
            ],
            handler=authorization_handler(FAKE_TOKEN),
        )

        h.client.v1.customers.create(
            options={"idempotency_key": "ik_caller_supplied"}
        )

        assert [r.headers["Idempotency-Key"] for r in h.http.requests] == [
            "ik_caller_supplied"
        ] * 2

    def test_surfaces_a_workload_identity_error_when_refresh_fails(
        self, build_client
    ):
        h = build_client(
            exchanges=[
                token_response(FAKE_TOKEN),
                rejection(
                    400,
                    error="invalid_client",
                    error_description="client disabled",
                ),
            ],
            handler=lambda *_: UNAUTHORIZED,
        )

        with pytest.raises(
            StripeWorkloadIdentityError, match="client disabled"
        ):
            list_customers(h.client)

    def test_does_not_replay_with_a_per_request_api_key_override(
        self, build_client
    ):
        h = build_client(handler=lambda *_: UNAUTHORIZED)

        with pytest.raises(
            AuthenticationError, match="Expired API Key provided"
        ):
            list_customers(h.client, options={"api_key": FAKE_API_KEY})

        assert h.http.authorizations() == [f"Bearer {FAKE_API_KEY}"]
        assert h.transport.bodies == []

    def test_closes_a_rejected_stream_before_replaying(self, build_client):
        h = build_client(
            exchanges=[
                token_response(FAKE_TOKEN),
                token_response(FAKE_TOKEN_2),
            ],
            handler=lambda request, _n: (
                UNAUTHORIZED
                if request.authorization == f"Bearer {FAKE_TOKEN}"
                else (200, {"ignored": True})
            ),
        )

        response = h.client._requestor.request_stream(
            "get", "/v1/files/file_fake/contents", base_address="files"
        )

        assert h.http.authorizations() == [
            f"Bearer {FAKE_TOKEN}",
            f"Bearer {FAKE_TOKEN_2}",
        ]
        assert h.http.streams[0].closed
        assert response.code == 200


class TestDerivedClientsAndObjects(object):
    def test_with_stripe_context_keeps_mode_and_shares_the_cache(
        self, build_client
    ):
        h = build_client()
        list_customers(h.client)

        scoped = h.client.with_stripe_context("ctx_fake")

        assert scoped._requestor._workload_identity is h.credentials
        list_customers(scoped)
        assert len(h.transport.bodies) == 1
        assert h.http.requests[-1].headers["Stripe-Context"] == "ctx_fake"
        assert h.http.requests[-1].authorization == f"Bearer {FAKE_TOKEN}"

    def test_requestor_cloning_paths_keep_the_credentials(self, build_client):
        h = build_client()
        requestor = h.client._requestor

        assert (
            requestor._new_requestor_with_options(
                {"stripe_account": "acct_1"}
            )._workload_identity
            is h.credentials
        )
        assert (
            requestor.with_stripe_context("ctx_fake")._workload_identity
            is h.credentials
        )

    def test_returned_objects_keep_the_credentials(self, build_client):
        h = build_client(
            handler=lambda *_: (200, {"id": "cus_fake", "object": "customer"})
        )

        customer = h.client.v1.customers.retrieve("cus_fake")
        assert customer._requestor._workload_identity is h.credentials

        customer.refresh()
        assert len(h.transport.bodies) == 1
        assert h.http.authorizations() == [f"Bearer {FAKE_TOKEN}"] * 2

    def test_per_request_options_still_apply(self, build_client):
        h = build_client()

        list_customers(h.client, options={"stripe_account": "acct_fake"})

        headers = h.http.requests[0].headers
        assert headers["Stripe-Account"] == "acct_fake"
        assert headers["Stripe-Version"]
        assert "PythonBindings" in headers["User-Agent"]

    def test_a_per_request_api_key_override_survives_derivation(
        self, build_client
    ):
        h = build_client()
        overridden = h.client._requestor._new_requestor_with_options(
            {"api_key": FAKE_API_KEY}
        )

        assert overridden._active_workload_identity(None) is None


class TestCredentialHygiene(object):
    @pytest.mark.parametrize(
        "exchanges",
        [
            [
                rejection(
                    400,
                    error="invalid_client",
                    error_description=FAKE_ASSERTION,
                )
            ],
            [
                rejection(
                    400,
                    error=FAKE_ASSERTION,
                    error_description=FAKE_ASSERTION,
                )
            ],
            [WorkloadIdentityTokenResponse(200, '{"token_type": "bearer"}')],
            [ConnectionResetError("socket hang up")],
        ],
    )
    def test_never_renders_the_assertion_or_key_in_errors(
        self, build_client, exchanges
    ):
        h = build_client(exchanges=exchanges)

        with pytest.raises(StripeWorkloadIdentityError) as exc_info:
            list_customers(h.client)
        err = exc_info.value

        # The exchange body really did carry the assertion...
        assert "assertion=" in h.transport.bodies[0]
        assert FAKE_ASSERTION in h.transport.bodies[0]
        # ...but nothing rendered from the error may.
        rendered = "\n".join(
            [
                str(err),
                repr(err),
                repr(err.args),
                "".join(
                    traceback.format_exception(
                        type(err), err, err.__traceback__
                    )
                ),
                repr(err.headers),
                str(err.http_body),
                str(err.json_body),
                repr(h.credentials),
            ]
        )
        assert FAKE_ASSERTION not in rendered
        assert FAKE_TOKEN not in rendered
        assert "grant_type=" not in rendered
        assert "Authorization" not in rendered

    def test_does_not_log_the_key_or_assertion(
        self, build_client, caplog, monkeypatch
    ):
        monkeypatch.setattr(stripe, "log", "debug")
        h = build_client()

        with caplog.at_level(logging.DEBUG, logger="stripe"):
            list_customers(h.client)
            h.client.v1.customers.create({"email": "fake@example.com"})

        assert caplog.records
        logged = "\n".join(r.getMessage() for r in caplog.records)
        assert FAKE_TOKEN not in logged
        assert FAKE_ASSERTION not in logged


class TestPostWorkloadIdentityToken(object):
    def test_posts_the_body_form_encoded_to_the_fixed_endpoint(self, mocker):
        post = mocker.patch(
            "requests.post",
            return_value=mocker.Mock(
                status_code=201,
                text='{"ok":true}',
                headers={"request-id": "r1"},
            ),
        )

        response = post_workload_identity_token("a=b")

        assert response == WorkloadIdentityTokenResponse(
            201, '{"ok":true}', "r1"
        )
        assert post.call_args[0] == (
            "https://access.stripe.com/wif/oauth2/token",
        )
        assert post.call_args[1]["data"] == "a=b"
        assert post.call_args[1]["headers"] == {
            "Accept": "application/json",
            "Content-Type": "application/x-www-form-urlencoded",
        }
        assert post.call_args[1]["timeout"] == 30
        assert post.call_args[1]["allow_redirects"] is False

    def test_omits_the_request_id_when_the_server_sent_none(self, mocker):
        mocker.patch(
            "requests.post",
            return_value=mocker.Mock(status_code=200, text="{}", headers={}),
        )

        assert post_workload_identity_token("a=b").request_id is None

    @pytest.mark.parametrize("status", [301, 302, 307, 308])
    def test_rejects_instead_of_following_a_redirect(self, mocker, status):
        mocker.patch(
            "requests.post",
            return_value=mocker.Mock(
                status_code=status,
                text="",
                headers={"location": "https://workload-identity.example.com/"},
            ),
        )

        with pytest.raises(RuntimeError, match="redirect"):
            post_workload_identity_token("a=b")

    def test_rejects_on_a_transport_error(self, mocker):
        mocker.patch(
            "requests.post", side_effect=requests.ConnectionError("refused")
        )

        with pytest.raises(requests.ConnectionError, match="refused"):
            post_workload_identity_token("a=b")

    def test_a_redirect_surfaces_as_a_workload_identity_error(self, mocker):
        mocker.patch(
            "requests.post",
            return_value=mocker.Mock(status_code=307, text="", headers={}),
        )
        credentials = WorkloadIdentityCredentials(
            FAKE_CLIENT_ID,
            FakeProvider(),  # type: ignore
        )

        with pytest.raises(
            StripeWorkloadIdentityError, match="Unable to reach"
        ):
            credentials.get_token()


@pytest.fixture
def anyio_backend():
    # The async path is built on asyncio; the trio case is tested explicitly.
    return "asyncio"


@pytest.mark.parametrize(
    "method, api_mode, expected",
    [
        ("post", "V1", True),
        ("POST", "V2", True),
        ("delete", "V2", True),
        ("DELETE", "V2", True),
        ("delete", "V1", False),
        ("get", "V1", False),
        ("get", "V2", False),
    ],
)
def test_idempotency_key_rule(method, api_mode, expected):
    assert _needs_idempotency_key(method, api_mode) is expected


@pytest.mark.anyio
class TestAsyncRequests(object):
    async def test_exchanges_lazily_and_applies_the_key(self, build_client):
        h = build_client()
        assert h.transport.bodies == []

        customers = await list_customers_async(h.client)

        assert customers.data == []
        assert h.provider.calls == 1
        assert len(h.transport.bodies) == 1
        assert h.http.authorizations() == [f"Bearer {FAKE_TOKEN}"]

    async def test_reuses_the_cached_key(self, build_client):
        h = build_client()

        await list_customers_async(h.client)
        await list_customers_async(h.client)

        assert len(h.transport.bodies) == 1
        assert h.http.authorizations() == [f"Bearer {FAKE_TOKEN}"] * 2

    async def test_shares_the_cache_with_sync_requests(self, build_client):
        h = build_client()

        await asyncio.to_thread(list_customers, h.client)
        await list_customers_async(h.client)

        assert len(h.transport.bodies) == 1

    async def test_refreshes_once_and_replays_the_request(self, build_client):
        h = build_client(
            exchanges=[
                token_response(FAKE_TOKEN),
                token_response(FAKE_TOKEN_2),
            ],
            handler=authorization_handler(FAKE_TOKEN),
        )

        customers = await list_customers_async(h.client)

        assert customers.data == []
        assert len(h.transport.bodies) == 2
        assert h.http.authorizations() == [
            f"Bearer {FAKE_TOKEN}",
            f"Bearer {FAKE_TOKEN_2}",
        ]

    async def test_returns_the_second_401_without_refreshing_again(
        self, build_client
    ):
        h = build_client(
            exchanges=[
                token_response(FAKE_TOKEN),
                token_response(FAKE_TOKEN_2),
            ],
            handler=lambda *_: UNAUTHORIZED,
        )

        with pytest.raises(
            AuthenticationError, match="Expired API Key provided"
        ):
            await list_customers_async(h.client)

        assert len(h.http.requests) == 2
        assert len(h.transport.bodies) == 2

    async def test_preserves_body_and_idempotency_key_across_the_replay(
        self, build_client
    ):
        h = build_client(
            exchanges=[
                token_response(FAKE_TOKEN),
                token_response(FAKE_TOKEN_2),
            ],
            handler=lambda request, _n: (
                UNAUTHORIZED
                if request.authorization == f"Bearer {FAKE_TOKEN}"
                else (200, {"id": "cus_fake", "object": "customer"})
            ),
        )

        await h.client.v1.customers.create_async({"email": "fake@example.com"})

        first, second = h.http.requests
        assert first.post_data == "email=fake%40example.com"
        assert second.post_data == first.post_data
        assert first.headers["Idempotency-Key"]
        assert (
            second.headers["Idempotency-Key"]
            == first.headers["Idempotency-Key"]
        )

    async def test_reads_a_rejected_stream_before_replaying(
        self, build_client
    ):
        h = build_client(
            exchanges=[
                token_response(FAKE_TOKEN),
                token_response(FAKE_TOKEN_2),
            ],
            handler=lambda request, _n: (
                UNAUTHORIZED
                if request.authorization == f"Bearer {FAKE_TOKEN}"
                else (200, {"ignored": True})
            ),
        )

        response = await h.client._requestor.request_stream_async(
            "get", "/v1/files/file_fake/contents", base_address="files"
        )

        assert h.http.authorizations() == [
            f"Bearer {FAKE_TOKEN}",
            f"Bearer {FAKE_TOKEN_2}",
        ]
        assert h.http.streams[0].drained
        assert response.code == 200

    async def test_per_request_api_key_override_skips_workload_identity(
        self, build_client
    ):
        h = build_client(handler=lambda *_: UNAUTHORIZED)

        with pytest.raises(AuthenticationError):
            await list_customers_async(
                h.client, options={"api_key": FAKE_API_KEY}
            )

        assert h.http.authorizations() == [f"Bearer {FAKE_API_KEY}"]
        assert h.transport.bodies == []

    async def test_api_key_clients_are_unchanged(self):
        http = FakeApiHttpClient(ok_handler)
        client = StripeClient(FAKE_API_KEY, http_client=http)

        await list_customers_async(client)

        assert http.authorizations() == [f"Bearer {FAKE_API_KEY}"]

    async def test_surfaces_a_rejected_exchange(self, build_client):
        h = build_client(
            exchanges=[rejection(400, error="invalid_grant")],
        )

        with pytest.raises(
            StripeWorkloadIdentityError, match="invalid_grant"
        ) as e:
            await list_customers_async(h.client)

        assert e.value.http_status == 400
        assert h.http.requests == []

    async def test_surfaces_a_transport_failure(self, build_client):
        h = build_client(exchanges=[ConnectionError("down")])

        with pytest.raises(
            StripeWorkloadIdentityError, match="Unable to reach"
        ):
            await list_customers_async(h.client)

    async def test_never_renders_the_assertion_in_errors(self, build_client):
        h = build_client(
            exchanges=[
                rejection(
                    400,
                    error="invalid_grant",
                    error_description=f"bad assertion {FAKE_ASSERTION}",
                )
            ],
        )

        with pytest.raises(StripeWorkloadIdentityError) as e:
            await list_customers_async(h.client)

        assert FAKE_ASSERTION not in str(e.value)
        assert "[redacted]" in str(e.value)


@pytest.mark.anyio
class TestAsyncAssertion(object):
    async def test_prefers_the_providers_async_method(self, build_client):
        provider = FakeAsyncProvider()
        h = build_client(provider=provider)

        await list_customers_async(h.client)

        assert provider.async_calls == 1
        assert provider.calls == 0

    async def test_runs_a_sync_only_provider_in_a_worker_thread(
        self, build_client
    ):
        threads = []

        class ThreadRecordingProvider(FakeProvider):
            def get_identity_assertion(self):
                threads.append(threading.get_ident())
                return super().get_identity_assertion()

        provider = ThreadRecordingProvider()
        h = build_client(provider=provider)

        await list_customers_async(h.client)

        assert provider.calls == 1
        assert threads and threads[0] != threading.get_ident()

    async def test_wraps_an_async_provider_failure(self, build_client):
        h = build_client(
            provider=FakeAsyncProvider(assertion=RuntimeError("no identity"))
        )

        with pytest.raises(
            StripeWorkloadIdentityError, match="Unable to obtain a workload"
        ) as e:
            await list_customers_async(h.client)

        assert isinstance(e.value.__cause__, RuntimeError)
        assert h.transport.bodies == []

    async def test_rejects_an_empty_async_assertion(self, build_client):
        h = build_client(provider=FakeAsyncProvider(assertion=""))

        with pytest.raises(
            StripeWorkloadIdentityError, match="empty assertion"
        ):
            await list_customers_async(h.client)


@pytest.mark.anyio
class TestAsyncSingleFlight(object):
    def _spy_on_joins(self, credentials, expected):
        all_joined = threading.Event()
        joins = []
        original = credentials._join_or_start_exchange_locked

        def spy():
            result = original()
            joins.append(1)
            if len(joins) == expected:
                all_joined.set()
            return result

        credentials._join_or_start_exchange_locked = spy
        return all_joined

    async def test_collapses_simultaneous_requests(self, build_client):
        h = build_client()
        h.transport.gate_async()
        all_joined = self._spy_on_joins(h.credentials, 4)

        tasks = [
            asyncio.ensure_future(list_customers_async(h.client))
            for _ in range(4)
        ]
        assert await asyncio.to_thread(all_joined.wait, 10)
        h.transport.release_async()
        await asyncio.gather(*tasks)

        assert h.provider.calls == 1
        assert len(h.transport.bodies) == 1
        assert h.http.authorizations() == [f"Bearer {FAKE_TOKEN}"] * 4

    async def test_collapses_a_sync_and_an_async_caller(self, build_client):
        h = build_client()
        h.transport.gate_async()
        both_joined = self._spy_on_joins(h.credentials, 2)

        leader = asyncio.ensure_future(h.credentials.get_token_async())
        sync_waiter = asyncio.ensure_future(
            asyncio.to_thread(h.credentials.get_token)
        )
        assert await asyncio.to_thread(both_joined.wait, 10)
        h.transport.release_async()

        assert await asyncio.gather(leader, sync_waiter) == [
            FAKE_TOKEN,
            FAKE_TOKEN,
        ]
        assert len(h.transport.bodies) == 1

    async def test_reports_one_failure_to_every_waiter(self, build_client):
        h = build_client(
            exchanges=[
                rejection(400, error="invalid_grant"),
                token_response(FAKE_TOKEN),
            ]
        )
        h.transport.gate_async()
        all_joined = self._spy_on_joins(h.credentials, 3)

        tasks = [
            asyncio.ensure_future(h.credentials.get_token_async())
            for _ in range(3)
        ]
        assert await asyncio.to_thread(all_joined.wait, 10)
        h.transport.release_async()
        results = await asyncio.gather(*tasks, return_exceptions=True)

        assert all(isinstance(r, StripeWorkloadIdentityError) for r in results)
        assert len(h.transport.bodies) == 1
        assert h.credentials._in_flight is None
        assert await h.credentials.get_token_async() == FAKE_TOKEN

    async def test_a_cancelled_waiter_does_not_cancel_the_exchange(
        self, build_client
    ):
        h = build_client()
        h.transport.gate_async()
        both_joined = self._spy_on_joins(h.credentials, 2)

        leader = asyncio.ensure_future(h.credentials.get_token_async())
        waiter = asyncio.ensure_future(h.credentials.get_token_async())
        assert await asyncio.to_thread(both_joined.wait, 10)

        waiter.cancel()
        with pytest.raises(asyncio.CancelledError):
            await waiter
        h.transport.release_async()

        assert await leader == FAKE_TOKEN
        assert h.credentials._peek_cached_token() == FAKE_TOKEN

    async def test_a_cancelled_leader_does_not_wedge_later_calls(
        self, build_client
    ):
        h = build_client()
        h.transport.gate_async()
        both_joined = self._spy_on_joins(h.credentials, 2)

        leader = asyncio.ensure_future(h.credentials.get_token_async())
        waiter = asyncio.ensure_future(h.credentials.get_token_async())
        assert await asyncio.to_thread(both_joined.wait, 10)

        leader.cancel()
        with pytest.raises(asyncio.CancelledError):
            await leader
        with pytest.raises(StripeWorkloadIdentityError, match="aborted"):
            await waiter

        assert h.credentials._in_flight is None
        h.transport.release_async()
        assert await h.credentials.get_token_async() == FAKE_TOKEN

    async def test_collapses_simultaneous_refreshes(self, build_client):
        h = build_client(
            exchanges=[
                token_response(FAKE_TOKEN),
                token_response(FAKE_TOKEN_2),
            ]
        )
        await h.credentials.get_token_async()
        h.transport.gate_async()
        both_joined = self._spy_on_joins(h.credentials, 2)

        tasks = [
            asyncio.ensure_future(
                h.credentials.refresh_token_async(FAKE_TOKEN)
            )
            for _ in range(2)
        ]
        assert await asyncio.to_thread(both_joined.wait, 10)
        h.transport.release_async()

        assert await asyncio.gather(*tasks) == [FAKE_TOKEN_2, FAKE_TOKEN_2]
        assert len(h.transport.bodies) == 2

    async def test_a_stale_refresh_does_not_erase_a_newer_key(
        self, build_client
    ):
        h = build_client(
            exchanges=[
                token_response(FAKE_TOKEN),
                token_response(FAKE_TOKEN_2),
            ]
        )
        await h.credentials.get_token_async()
        await h.credentials.refresh_token_async(FAKE_TOKEN)

        assert await h.credentials.refresh_token_async(FAKE_TOKEN) == (
            FAKE_TOKEN_2
        )
        assert len(h.transport.bodies) == 2


class FakeAsyncHttpxResponse(object):
    def __init__(self, status_code=200, text="{}", headers=None):
        self.status_code = status_code
        self.text = text
        self.headers = headers or {}


def fake_httpx(response):
    """Records how the async token exchange drives an httpx-shaped library."""

    class Library(object):
        constructed = []
        posts = []

        class AsyncClient(object):
            def __init__(self, **kwargs):
                Library.constructed.append(kwargs)

            async def __aenter__(self):
                return self

            async def __aexit__(self, *_):
                return False

            async def post(self, url, **kwargs):
                Library.posts.append((url, kwargs))
                return response

    return Library


@pytest.mark.anyio
class TestPostWorkloadIdentityTokenAsync(object):
    async def test_posts_through_httpx_to_the_fixed_endpoint(self, mocker):
        library = fake_httpx(
            FakeAsyncHttpxResponse(201, '{"ok":true}', {"request-id": "r1"})
        )
        mocker.patch(
            "stripe._workload_identity._import_httpx", return_value=library
        )

        response = await post_workload_identity_token_async("a=b")

        assert response == WorkloadIdentityTokenResponse(
            201, '{"ok":true}', "r1"
        )
        assert library.constructed == [
            {"timeout": 30, "follow_redirects": False}
        ]
        ((url, kwargs),) = library.posts
        assert url == "https://access.stripe.com/wif/oauth2/token"
        assert kwargs["content"] == "a=b"
        assert kwargs["headers"] == {
            "Accept": "application/json",
            "Content-Type": "application/x-www-form-urlencoded",
        }

    async def test_rejects_a_redirect_instead_of_following_it(self, mocker):
        library = fake_httpx(FakeAsyncHttpxResponse(307))
        mocker.patch(
            "stripe._workload_identity._import_httpx", return_value=library
        )

        with pytest.raises(RuntimeError, match="redirect"):
            await post_workload_identity_token_async("a=b")

    async def test_falls_back_to_aiohttp(self, mocker):
        calls = {}

        class Response(object):
            status = 200
            headers = {"request-id": "r2"}

            async def text(self):
                return '{"ok":true}'

            async def __aenter__(self):
                return self

            async def __aexit__(self, *_):
                return False

        class Session(object):
            def __init__(self, **kwargs):
                calls["session"] = kwargs

            async def __aenter__(self):
                return self

            async def __aexit__(self, *_):
                return False

            def post(self, url, **kwargs):
                calls["post"] = (url, kwargs)
                return Response()

        library = mocker.Mock(
            ClientSession=Session,
            ClientTimeout=lambda total: ("timeout", total),
        )
        mocker.patch(
            "stripe._workload_identity._import_httpx", return_value=None
        )
        mocker.patch(
            "stripe._workload_identity._import_aiohttp", return_value=library
        )

        response = await post_workload_identity_token_async("a=b")

        assert response == WorkloadIdentityTokenResponse(
            200, '{"ok":true}', "r2"
        )
        assert calls["session"] == {
            "timeout": ("timeout", 30),
            "trust_env": True,
        }
        url, kwargs = calls["post"]
        assert url == "https://access.stripe.com/wif/oauth2/token"
        assert kwargs["data"] == "a=b"
        assert kwargs["allow_redirects"] is False

    async def test_explains_how_to_install_a_library_when_none_exists(
        self, mocker
    ):
        mocker.patch(
            "stripe._workload_identity._import_httpx", return_value=None
        )
        mocker.patch(
            "stripe._workload_identity._import_aiohttp", return_value=None
        )
        credentials = WorkloadIdentityCredentials(
            FAKE_CLIENT_ID, FakeProvider()
        )

        with pytest.raises(
            StripeWorkloadIdentityError, match="async HTTP library"
        ):
            await credentials.get_token_async()


@pytest.mark.anyio
@pytest.mark.parametrize("anyio_backend", ["trio"])
async def test_other_async_backends_get_a_clear_error(build_client):
    h = build_client()

    with pytest.raises(StripeWorkloadIdentityError, match="require asyncio"):
        await list_customers_async(h.client)

    assert h.transport.bodies == []

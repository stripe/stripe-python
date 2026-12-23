"""
Workload identity authentication: exchanges a cloud-signed identity assertion
for a short-lived Stripe restricted key, so a process can authenticate without
holding a long-lived secret key.

The core `stripe` package never imports a cloud SDK. It only consumes an object
that satisfies `WorkloadIdentityProvider`, such as the one returned by the
separately distributed `stripe-workload-identity-azure` package.
"""

import asyncio
import json
import math
import threading
import time
from concurrent.futures import Future
from dataclasses import dataclass
from typing import Any, Callable, Optional, Tuple
from urllib.parse import quote_plus, urlencode

from typing_extensions import Awaitable, Literal, Protocol

from stripe._error import StripeWorkloadIdentityError

WORKLOAD_IDENTITY_GRANT_TYPE = "urn:ietf:params:oauth:grant-type:jwt-bearer"

# The request body carries a signed identity assertion, which must never be
# redirected to an endpoint of the caller's choosing. None of the client's
# configurable base addresses, proxy or HTTP client settings apply here.
WORKLOAD_IDENTITY_TOKEN_URL = "https://access.stripe.com/wif/oauth2/token"
WORKLOAD_IDENTITY_TOKEN_TIMEOUT_SECONDS = 30

REFRESH_SAFETY_MARGIN_SECONDS = 120

SUPPORTED_WORKLOAD_IDENTITY_PROVIDERS: Tuple[str, ...] = ("azure",)

_EXCHANGE_GUIDANCE = (
    "Common causes: the workload identity client ID is invalid or not enabled "
    "for workload identity, the client is not configured in the Stripe "
    "Dashboard to trust this workload, or the process is not running on "
    "supported Azure infrastructure."
)

_ASSERTION_PROVIDER_GUIDANCE = (
    "Check that the process is running on supported infrastructure and is "
    "allowed to request an identity token. For local development, tests, and "
    "CI, use a test API key with stripe.StripeClient(api_key) or a fully "
    "mocked client instead."
)


class WorkloadIdentityProvider(Protocol):
    """
    The contract the core SDK expects from a workload identity adapter.

    It is structural on purpose: implement it to supply your own assertion
    source, or use an adapter package such as `stripe-workload-identity-azure`.
    """

    @property
    def provider(self) -> Literal["azure"]:
        """Identifies the cloud provider the assertion comes from."""
        ...

    def get_identity_assertion(self) -> str:
        """Resolves a signed workload identity assertion for this process."""
        ...


class AsyncWorkloadIdentityProvider(WorkloadIdentityProvider, Protocol):
    """
    A provider that can also resolve its assertion without blocking the event
    loop. Async requests use `get_identity_assertion_async` when it exists, and
    otherwise run `get_identity_assertion` in a worker thread.
    """

    async def get_identity_assertion_async(self) -> str:
        """Resolves a signed workload identity assertion for this process."""
        ...


@dataclass(frozen=True)
class WorkloadIdentityTokenResponse(object):
    status_code: int
    # Parsing is left to the caller so a malformed body can be reported as such.
    body: str
    request_id: Optional[str] = None


WorkloadIdentityTokenExchange = Callable[[str], WorkloadIdentityTokenResponse]
WorkloadIdentityTokenExchangeAsync = Callable[
    [str], Awaitable[WorkloadIdentityTokenResponse]
]

_TOKEN_EXCHANGE_HEADERS = {
    "Accept": "application/json",
    "Content-Type": "application/x-www-form-urlencoded",
}


def _redirect_error(status_code: int) -> RuntimeError:
    return RuntimeError(
        f"The token exchange responded with a redirect "
        f"(HTTP {status_code}), which is not followed."
    )


def post_workload_identity_token(body: str) -> WorkloadIdentityTokenResponse:
    """
    POSTs a form-encoded body to the fixed token exchange endpoint. Redirects
    are refused rather than followed.
    """
    import requests

    response = requests.post(
        WORKLOAD_IDENTITY_TOKEN_URL,
        data=body,
        headers=_TOKEN_EXCHANGE_HEADERS,
        timeout=WORKLOAD_IDENTITY_TOKEN_TIMEOUT_SECONDS,
        allow_redirects=False,
    )
    if 300 <= response.status_code < 400:
        raise _redirect_error(response.status_code)
    return WorkloadIdentityTokenResponse(
        status_code=response.status_code,
        body=response.text,
        request_id=response.headers.get("request-id"),
    )


def _import_httpx() -> Any:
    try:
        import httpx2

        return httpx2
    except ImportError:
        pass
    try:
        import httpx

        return httpx
    except ImportError:
        return None


def _import_aiohttp() -> Any:
    try:
        import aiohttp

        return aiohttp
    except ImportError:
        return None


async def post_workload_identity_token_async(
    body: str,
) -> WorkloadIdentityTokenResponse:
    """
    The async counterpart of `post_workload_identity_token`: the same fixed
    endpoint, no redirects, and the same timeout. It uses the async HTTP library
    the SDK already prefers (httpx, then aiohttp) with a throwaway client, so it
    never touches the caller's configured HTTP client or proxy settings.
    """
    httpx = _import_httpx()
    if httpx is not None:
        async with httpx.AsyncClient(
            timeout=WORKLOAD_IDENTITY_TOKEN_TIMEOUT_SECONDS,
            follow_redirects=False,
        ) as client:
            response = await client.post(
                WORKLOAD_IDENTITY_TOKEN_URL,
                content=body,
                headers=_TOKEN_EXCHANGE_HEADERS,
            )
        if 300 <= response.status_code < 400:
            raise _redirect_error(response.status_code)
        return WorkloadIdentityTokenResponse(
            status_code=response.status_code,
            body=response.text,
            request_id=response.headers.get("request-id"),
        )

    aiohttp = _import_aiohttp()
    if aiohttp is not None:
        async with aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(
                total=WORKLOAD_IDENTITY_TOKEN_TIMEOUT_SECONDS
            ),
            trust_env=True,
        ) as session:
            async with session.post(
                WORKLOAD_IDENTITY_TOKEN_URL,
                data=body,
                headers=_TOKEN_EXCHANGE_HEADERS,
                allow_redirects=False,
            ) as aiohttp_response:
                status_code = aiohttp_response.status
                text = await aiohttp_response.text()
                request_id = aiohttp_response.headers.get("request-id")
        if 300 <= status_code < 400:
            raise _redirect_error(status_code)
        return WorkloadIdentityTokenResponse(
            status_code=status_code, body=text, request_id=request_id
        )

    raise StripeWorkloadIdentityError(
        "Async requests with workload identity need an async HTTP library. "
        "Install one with `pip install stripe[async]` (httpx) or `pip "
        "install aiohttp`."
    )


def validate_workload_identity_provider(
    identity_provider: object,
) -> None:
    if identity_provider is None:
        raise StripeWorkloadIdentityError(
            "StripeClient.for_workload_identity requires a workload identity "
            "provider as its second argument, e.g. azure_workload_identity() "
            "from stripe_workload_identity_azure."
        )

    if not callable(
        getattr(identity_provider, "get_identity_assertion", None)
    ):
        raise StripeWorkloadIdentityError(
            "The workload identity provider is invalid: it must expose a "
            "get_identity_assertion() method. Use azure_workload_identity() "
            "from stripe_workload_identity_azure."
        )

    provider = getattr(identity_provider, "provider", None)
    if not isinstance(provider, str) or not provider:
        raise StripeWorkloadIdentityError(
            "The workload identity provider is invalid: it must expose a "
            "provider identifier. Use azure_workload_identity() from "
            "stripe_workload_identity_azure."
        )

    if provider not in SUPPORTED_WORKLOAD_IDENTITY_PROVIDERS:
        supported = ", ".join(SUPPORTED_WORKLOAD_IDENTITY_PROVIDERS)
        raise StripeWorkloadIdentityError(
            f"Unsupported workload identity cloud provider '{provider}'. "
            f"Only {supported} is supported."
        )


@dataclass(frozen=True)
class _CachedToken(object):
    access_token: str
    refresh_at: float


class _InFlightExchange(object):
    """
    Shared by every caller waiting on one exchange: the first caller performs
    it, the rest wait on `future` for the outcome. A `concurrent.futures.Future`
    lets a thread block on it and an event loop await it, so sync and async
    callers of one client share a single exchange.
    """

    def __init__(self) -> None:
        self.future: "Future[str]" = Future()


def _error(
    message: str,
    *,
    status_code: Optional[int] = None,
    request_id: Optional[str] = None,
    code: Optional[str] = None,
) -> StripeWorkloadIdentityError:
    return StripeWorkloadIdentityError(
        message,
        http_status=status_code,
        headers={"request-id": request_id} if request_id else None,
        code=code,
    )


def _parse_json_or_none(body: str) -> object:
    try:
        return json.loads(body)
    except ValueError:
        return None


def _read_raw(parsed: object, key: str) -> Any:
    if not isinstance(parsed, dict):
        return None
    return parsed.get(key)


def _read_string(parsed: object, key: str) -> Optional[str]:
    value = _read_raw(parsed, key)
    return value if isinstance(value, str) and value else None


def _sanitize_relayed_text(text: str, secret: str) -> str:
    """
    Prepares server-supplied text for inclusion in an error message. An error
    message ends up in logs, so a reflected credential is scrubbed rather than
    trusted not to be there.
    """
    sanitized = text
    if len(secret) >= 8:
        for form in (secret, quote_plus(secret)):
            sanitized = sanitized.replace(form, "[redacted]")
    return sanitized


def _sanitized_error_code(parsed: object, assertion: str) -> Optional[str]:
    code = _read_string(parsed, "error")
    return _sanitize_relayed_text(code, assertion) if code else None


def _describe_exchange_rejection(
    status_code: int, parsed: object, assertion: str
) -> str:
    error = _read_string(parsed, "error")
    description = _read_string(parsed, "error_description")

    message = (
        f"Stripe rejected the workload identity token exchange "
        f"(HTTP {status_code})"
    )
    if error:
        message += f": {_sanitize_relayed_text(error, assertion)}"
        if description:
            message += f" - {_sanitize_relayed_text(description, assertion)}"
    return f"{message}."


def _parse_lifetime_seconds(expires_in: object) -> float:
    if (
        isinstance(expires_in, (int, float))
        and not isinstance(expires_in, bool)
        and math.isfinite(expires_in)
        and expires_in > 0
    ):
        return float(expires_in)
    raise _error(
        "Invalid token lifetime received from the Stripe workload identity "
        f"token exchange: expected a positive finite number, got "
        f"{json.dumps(expires_in, default=repr)}."
    )


def _refresh_delay_seconds(lifetime_seconds: float) -> float:
    if lifetime_seconds <= REFRESH_SAFETY_MARGIN_SECONDS:
        raise _error(
            f"The Stripe workload identity token lifetime "
            f"({lifetime_seconds:g}s) is not longer than the "
            f"{REFRESH_SAFETY_MARGIN_SECONDS}s refresh safety margin."
        )
    return lifetime_seconds - REFRESH_SAFETY_MARGIN_SECONDS


def _transport_failure() -> StripeWorkloadIdentityError:
    # The request body carries the assertion, so only the transport failure
    # itself is surfaced, never the request that produced it.
    return _error(
        "Unable to reach the Stripe workload identity token exchange "
        f"at {WORKLOAD_IDENTITY_TOKEN_URL}."
    )


def _assertion_failure(provider_name: str) -> StripeWorkloadIdentityError:
    return _error(
        f"Unable to obtain a workload identity assertion from "
        f"'{provider_name}'. {_ASSERTION_PROVIDER_GUIDANCE}"
    )


def _checked_assertion(assertion: str, provider_name: str) -> str:
    if not isinstance(assertion, str) or not assertion:  # pyright: ignore[reportUnnecessaryIsInstance]
        raise _error(
            f"The '{provider_name}' workload identity provider returned "
            "an empty assertion."
        )
    return assertion


def _require_asyncio() -> None:
    """
    The async path waits with asyncio primitives, which do not exist under
    other backends such as trio. Say so up front instead of failing deep in an
    exchange with an unrelated "no running event loop" error.
    """
    try:
        asyncio.get_running_loop()
    except RuntimeError as e:
        raise _error(
            "Async requests with workload identity require asyncio. Other "
            "async backends, such as trio, are not supported."
        ) from e


class WorkloadIdentityCredentials(object):
    """
    Owns the workload identity credential for one client: it exchanges an
    identity assertion for a short-lived restricted key, caches that key in
    memory, refreshes it ahead of expiry, and collapses concurrent acquisitions
    into a single exchange.

    One instance is shared by a client and every client derived from it, so
    they all use the same cache.
    """

    def __init__(
        self,
        client_id: str,
        identity_provider: WorkloadIdentityProvider,
    ):
        self.client_id = client_id
        self.identity_provider = identity_provider

        # Test seams, not public options: a configurable transport would let an
        # assertion be redirected off Stripe.
        self._transport: WorkloadIdentityTokenExchange = (
            post_workload_identity_token
        )
        self._transport_async: WorkloadIdentityTokenExchangeAsync = (
            post_workload_identity_token_async
        )
        self._now: Callable[[], float] = time.monotonic

        self._lock = threading.Lock()
        self._cached: Optional[_CachedToken] = None
        self._in_flight: Optional[_InFlightExchange] = None

    def __repr__(self) -> str:
        return (
            f"WorkloadIdentityCredentials(client_id={self.client_id!r}, "
            f"provider={self.identity_provider.provider!r})"
        )

    def _peek_cached_token(self) -> Optional[str]:
        """The cached key, for tests and diagnostics."""
        with self._lock:
            return self._cached.access_token if self._cached else None

    def get_token(self) -> str:
        """
        Returns a usable restricted key, reusing the cached one until it is due
        for a proactive refresh.
        """
        with self._lock:
            cached = self._cached
            if cached is not None and self._now() < cached.refresh_at:
                return cached.access_token
            flight, is_leader = self._join_or_start_exchange_locked()
        return self._finish(flight, is_leader)

    async def get_token_async(self) -> str:
        """The async counterpart of `get_token`, sharing its cache and exchange."""
        _require_asyncio()
        with self._lock:
            cached = self._cached
            if cached is not None and self._now() < cached.refresh_at:
                return cached.access_token
            flight, is_leader = self._join_or_start_exchange_locked()
        return await self._finish_async(flight, is_leader)

    def refresh_token(self, stale_token: Optional[str]) -> str:
        """
        Replaces the key a request found to be rejected.

        `stale_token` is the key that request actually used. The cache is only
        discarded if it still holds that same key, so a late 401 cannot erase a
        newer key another request has already installed.
        """
        with self._lock:
            if (
                stale_token
                and self._cached is not None
                and self._cached.access_token == stale_token
            ):
                self._cached = None
            if self._cached is not None:
                return self._cached.access_token
            flight, is_leader = self._join_or_start_exchange_locked()
        return self._finish(flight, is_leader)

    async def refresh_token_async(self, stale_token: Optional[str]) -> str:
        """The async counterpart of `refresh_token`."""
        _require_asyncio()
        with self._lock:
            if (
                stale_token
                and self._cached is not None
                and self._cached.access_token == stale_token
            ):
                self._cached = None
            if self._cached is not None:
                return self._cached.access_token
            flight, is_leader = self._join_or_start_exchange_locked()
        return await self._finish_async(flight, is_leader)

    def _join_or_start_exchange_locked(
        self,
    ) -> Tuple[_InFlightExchange, bool]:
        if self._in_flight is not None:
            return self._in_flight, False
        self._in_flight = _InFlightExchange()
        return self._in_flight, True

    def _complete(
        self,
        flight: _InFlightExchange,
        token: Optional[str],
        error: Optional[BaseException],
    ) -> None:
        """
        Reports the leader's outcome to every waiter. The marker is cleared on
        success and on failure, so a failure reaches every waiter and a later
        call may try again.
        """
        with self._lock:
            if self._in_flight is flight:
                self._in_flight = None
        if error is None:
            assert token is not None
            flight.future.set_result(token)
        else:
            flight.future.set_exception(
                error
                if isinstance(error, Exception)
                else _error("The workload identity exchange was aborted.")
            )

    def _finish(self, flight: _InFlightExchange, is_leader: bool) -> str:
        """The leader performs the exchange; everyone else waits for its outcome."""
        if not is_leader:
            return flight.future.result()
        try:
            token = self._exchange()
        except BaseException as e:
            self._complete(flight, None, e)
            raise
        self._complete(flight, token, None)
        return token

    async def _finish_async(
        self, flight: _InFlightExchange, is_leader: bool
    ) -> str:
        """
        Waiters are shielded so that cancelling one of them cannot cancel the
        exchange the others are waiting on.
        """
        if not is_leader:
            return await asyncio.shield(asyncio.wrap_future(flight.future))
        try:
            token = await self._exchange_async()
        except BaseException as e:
            self._complete(flight, None, e)
            raise
        self._complete(flight, token, None)
        return token

    def _exchange(self) -> str:
        assertion = self._get_identity_assertion()

        try:
            response = self._transport(self._exchange_body(assertion))
        except Exception as e:
            raise _transport_failure() from e

        return self._accept_response(response, assertion)

    async def _exchange_async(self) -> str:
        assertion = await self._get_identity_assertion_async()

        try:
            response = await self._transport_async(
                self._exchange_body(assertion)
            )
        except StripeWorkloadIdentityError:
            raise
        except Exception as e:
            raise _transport_failure() from e

        return self._accept_response(response, assertion)

    def _exchange_body(self, assertion: str) -> str:
        return urlencode(
            {
                "grant_type": WORKLOAD_IDENTITY_GRANT_TYPE,
                "client_id": self.client_id,
                "assertion": assertion,
            }
        )

    def _accept_response(
        self, response: WorkloadIdentityTokenResponse, assertion: str
    ) -> str:
        parsed = _parse_json_or_none(response.body)

        if not 200 <= response.status_code < 300:
            raise _error(
                f"{_describe_exchange_rejection(response.status_code, parsed, assertion)} "
                f"{_EXCHANGE_GUIDANCE}",
                status_code=response.status_code,
                request_id=response.request_id,
                code=_sanitized_error_code(parsed, assertion),
            )

        access_token = _read_string(parsed, "access_token")
        if access_token is None:
            raise _error(
                "The Stripe workload identity token exchange returned a "
                "response without a usable access_token. "
                f"{_EXCHANGE_GUIDANCE}",
                status_code=response.status_code,
                request_id=response.request_id,
            )

        refresh_delay = _refresh_delay_seconds(
            _parse_lifetime_seconds(_read_raw(parsed, "expires_in"))
        )
        acquired_at = self._now()

        with self._lock:
            self._cached = _CachedToken(
                access_token=access_token,
                refresh_at=acquired_at + refresh_delay,
            )

        return access_token

    def _get_identity_assertion(self) -> str:
        provider_name = self.identity_provider.provider
        try:
            assertion = self.identity_provider.get_identity_assertion()
        except Exception as e:
            raise _assertion_failure(provider_name) from e

        return _checked_assertion(assertion, provider_name)

    async def _get_identity_assertion_async(self) -> str:
        provider_name = self.identity_provider.provider
        get_assertion_async = getattr(
            self.identity_provider, "get_identity_assertion_async", None
        )
        try:
            if callable(get_assertion_async):
                assertion = await get_assertion_async()
            else:
                assertion = await asyncio.to_thread(
                    self.identity_provider.get_identity_assertion
                )
        except Exception as e:
            raise _assertion_failure(provider_name) from e

        return _checked_assertion(assertion, provider_name)

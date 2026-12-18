"""
Workload identity authentication: exchanges a cloud-signed identity assertion
for a short-lived Stripe restricted key, so a process can authenticate without
holding a long-lived secret key.

The core `stripe` package never imports a cloud SDK. It only consumes an object
that satisfies `WorkloadIdentityProvider`, such as the one returned by the
separately distributed `stripe-workload-identity-azure` package.
"""

import json
import math
import threading
import time
from dataclasses import dataclass
from typing import Any, Callable, Optional, Tuple
from urllib.parse import quote_plus, urlencode

from typing_extensions import Literal, Protocol

from stripe._error import StripeWorkloadIdentityError

WORKLOAD_IDENTITY_GRANT_TYPE = "urn:ietf:params:oauth:grant-type:jwt-bearer"

# The request body carries a signed identity assertion, which must never be
# redirected to an endpoint of the caller's choosing. None of the client's
# configurable base addresses, proxy or HTTP client settings apply here.
WORKLOAD_IDENTITY_TOKEN_URL = "https://access.stripe.com/wif/oauth2/token"
WORKLOAD_IDENTITY_TOKEN_TIMEOUT_SECONDS = 30

REFRESH_SAFETY_MARGIN_SECONDS = 120

SUPPORTED_WORKLOAD_IDENTITY_PROVIDERS: Tuple[str, ...] = ("azure",)

_MAX_RELAYED_TEXT_LENGTH = 500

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


@dataclass(frozen=True)
class WorkloadIdentityTokenResponse(object):
    status_code: int
    # Parsing is left to the caller so a malformed body can be reported as such.
    body: str
    request_id: Optional[str] = None


WorkloadIdentityTokenExchange = Callable[[str], WorkloadIdentityTokenResponse]


def post_workload_identity_token(body: str) -> WorkloadIdentityTokenResponse:
    """
    POSTs a form-encoded body to the fixed token exchange endpoint. Redirects
    are refused rather than followed.
    """
    import requests

    response = requests.post(
        WORKLOAD_IDENTITY_TOKEN_URL,
        data=body,
        headers={
            "Accept": "application/json",
            "Content-Type": "application/x-www-form-urlencoded",
        },
        timeout=WORKLOAD_IDENTITY_TOKEN_TIMEOUT_SECONDS,
        allow_redirects=False,
    )
    if 300 <= response.status_code < 400:
        raise RuntimeError(
            f"The token exchange responded with a redirect "
            f"(HTTP {response.status_code}), which is not followed."
        )
    return WorkloadIdentityTokenResponse(
        status_code=response.status_code,
        body=response.text,
        request_id=response.headers.get("request-id"),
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
    it, the rest wait on `done` and then read the outcome.
    """

    def __init__(self) -> None:
        self.done = threading.Event()
        self.token: Optional[str] = None
        self.error: Optional[BaseException] = None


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
    trusted not to be there, and the text is length-bounded.
    """
    sanitized = text
    if len(secret) >= 8:
        for form in (secret, quote_plus(secret)):
            sanitized = sanitized.replace(form, "[redacted]")
    if len(sanitized) > _MAX_RELAYED_TEXT_LENGTH:
        sanitized = sanitized[:_MAX_RELAYED_TEXT_LENGTH] + "..."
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
        self._now: Callable[[], float] = time.monotonic

        self._lock = threading.Lock()
        self._cached: Optional[_CachedToken] = None
        self._in_flight: Optional[_InFlightExchange] = None

    def __repr__(self) -> str:
        return (
            f"WorkloadIdentityCredentials(client_id={self.client_id!r}, "
            f"provider={self.identity_provider.provider!r})"
        )

    def peek_cached_token(self) -> Optional[str]:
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

    def _join_or_start_exchange_locked(
        self,
    ) -> Tuple[_InFlightExchange, bool]:
        if self._in_flight is not None:
            return self._in_flight, False
        self._in_flight = _InFlightExchange()
        return self._in_flight, True

    def _finish(self, flight: _InFlightExchange, is_leader: bool) -> str:
        """
        The leader performs the exchange; everyone else waits for its outcome.
        The marker is cleared on success and on failure, so a failure is
        reported to every waiter and a later call may try again.
        """
        if is_leader:
            try:
                flight.token = self._exchange()
            except BaseException as e:
                flight.error = (
                    e
                    if isinstance(e, Exception)
                    else _error("The workload identity exchange was aborted.")
                )
                raise
            finally:
                with self._lock:
                    if self._in_flight is flight:
                        self._in_flight = None
                flight.done.set()
            return flight.token

        flight.done.wait()
        if flight.error is not None:
            raise flight.error
        assert flight.token is not None
        return flight.token

    def _exchange(self) -> str:
        assertion = self._get_identity_assertion()

        body = urlencode(
            {
                "grant_type": WORKLOAD_IDENTITY_GRANT_TYPE,
                "client_id": self.client_id,
                "assertion": assertion,
            }
        )

        try:
            response = self._transport(body)
        except Exception as e:
            # The request body carries the assertion, so only the transport
            # failure itself is surfaced, never the request that produced it.
            raise _error(
                "Unable to reach the Stripe workload identity token exchange "
                f"at {WORKLOAD_IDENTITY_TOKEN_URL}."
            ) from e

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
            raise _error(
                f"Unable to obtain a workload identity assertion from "
                f"'{provider_name}'. {_ASSERTION_PROVIDER_GUIDANCE}"
            ) from e

        if not isinstance(assertion, str) or not assertion:  # pyright: ignore[reportUnnecessaryIsInstance]
            raise _error(
                f"The '{provider_name}' workload identity provider returned "
                "an empty assertion."
            )

        return assertion

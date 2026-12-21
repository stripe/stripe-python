import asyncio
import inspect
from typing import TYPE_CHECKING, Any, Dict, Literal, Optional, Protocol

from azure.core.credentials import TokenCredential
from azure.identity import ManagedIdentityCredential

if TYPE_CHECKING:
    from azure.core.credentials_async import AsyncTokenCredential

__all__ = [
    "STRIPE_WORKLOAD_IDENTITY_AUDIENCE",
    "AsyncWorkloadIdentityProvider",
    "AzureWorkloadIdentityError",
    "WorkloadIdentityProvider",
    "azure_workload_identity",
]

STRIPE_WORKLOAD_IDENTITY_AUDIENCE = "https://access.stripe.com/wif"

_SETUP_GUIDANCE = (
    "Check that the process is running on Azure infrastructure with a "
    "managed identity enabled and, if it has more than one, that the "
    "identity's client_id was passed to azure_workload_identity(). For local "
    "development, unit tests, and CI that are not running on Azure, use a "
    "normal Stripe test API key with stripe.StripeClient(api_key) or a fully "
    "mocked client instead."
)


class WorkloadIdentityProvider(Protocol):
    """
    The structural contract the Stripe SDK consumes. It is duplicated here
    rather than imported so that this package does not depend on `stripe`, and
    `stripe` does not depend on the Azure SDK.
    """

    @property
    def provider(self) -> Literal["azure"]: ...

    def get_identity_assertion(self) -> str: ...


class AsyncWorkloadIdentityProvider(WorkloadIdentityProvider, Protocol):
    """
    A provider that can also resolve its assertion without blocking the event
    loop, which is what async requests use.
    """

    async def get_identity_assertion_async(self) -> str: ...


class AzureWorkloadIdentityError(Exception):
    """Raised when Azure would not produce a usable workload identity assertion."""


def _is_async_credential(credential: object) -> bool:
    return inspect.iscoroutinefunction(getattr(credential, "get_token", None))


def _acquisition_error(scope: str) -> AzureWorkloadIdentityError:
    return AzureWorkloadIdentityError(
        f"Unable to obtain an Azure workload identity assertion: "
        f"the credential could not get a token for scope '{scope}'. "
        f"{_SETUP_GUIDANCE}"
    )


def _token_from(access_token: object, scope: str) -> str:
    token = getattr(access_token, "token", None)
    if not isinstance(token, str) or not token:
        raise AzureWorkloadIdentityError(
            "Unable to obtain an Azure workload identity assertion: the "
            f"credential returned no token for scope '{scope}'. "
            f"{_SETUP_GUIDANCE}"
        )
    return token


class _AzureWorkloadIdentity(object):
    provider: Literal["azure"] = "azure"

    def __init__(
        self,
        credential: "TokenCredential | AsyncTokenCredential",
        audience: str,
        default_credential_kwargs: Optional[Dict[str, Any]] = None,
    ):
        self._credential: Any = credential
        self._audience = audience
        # Set only when the caller did not supply a credential: async requests
        # then build an async managed identity from these, because the
        # synchronous default cannot be awaited.
        self._default_credential_kwargs = default_credential_kwargs

    def __repr__(self) -> str:
        return f"azure_workload_identity(audience={self._audience!r})"

    def get_identity_assertion(self) -> str:
        scope = f"{self._audience}/.default"
        if _is_async_credential(self._credential):
            raise AzureWorkloadIdentityError(
                "The credential passed to azure_workload_identity() is "
                "asynchronous, so it can only be used for async requests. "
                "Pass a synchronous credential to use this client "
                "synchronously."
            )
        try:
            access_token = self._credential.get_token(scope)
        except Exception as e:
            raise _acquisition_error(scope) from e

        return _token_from(access_token, scope)

    async def get_identity_assertion_async(self) -> str:
        scope = f"{self._audience}/.default"
        try:
            access_token = await self._get_token_async(scope)
        except ImportError as e:
            raise AzureWorkloadIdentityError(
                "Async requests need an async transport for azure-identity. "
                "Install one with `pip install "
                "stripe-workload-identity-azure[async]`."
            ) from e
        except Exception as e:
            raise _acquisition_error(scope) from e

        return _token_from(access_token, scope)

    async def _get_token_async(self, scope: str) -> object:
        if self._default_credential_kwargs is not None:
            return await self._get_default_token_async(scope)
        if _is_async_credential(self._credential):
            return await self._credential.get_token(scope)
        # A synchronous credential blocks, so keep it off the event loop.
        return await asyncio.to_thread(self._credential.get_token, scope)

    async def _get_default_token_async(self, scope: str) -> object:
        # Imported here so that synchronous use never needs an async transport.
        from azure.identity.aio import (
            ManagedIdentityCredential as AsyncManagedIdentityCredential,
        )

        # Built and closed per call: an assertion is needed about once an hour,
        # and a credential that outlives the call would be tied to one event loop.
        credential = AsyncManagedIdentityCredential(
            **(self._default_credential_kwargs or {})
        )
        try:
            return await credential.get_token(scope)
        finally:
            close = getattr(credential, "close", None)
            if close is not None:
                await close()


def azure_workload_identity(
    credential: "Optional[TokenCredential | AsyncTokenCredential]" = None,
    audience: str = STRIPE_WORKLOAD_IDENTITY_AUDIENCE,
    **credential_kwargs: Any,
) -> AsyncWorkloadIdentityProvider:
    """
    Builds the Azure workload identity provider for
    `stripe.StripeClient.for_workload_identity`.

    Each call to `get_identity_assertion()` asks Microsoft Entra ID for an
    access token for `audience` that proves the calling Azure identity. Stripe
    exchanges that assertion for a short-lived restricted key; this package
    never sees the Stripe credential.

    By default the identity is `azure.identity.ManagedIdentityCredential`, built
    from `credential_kwargs` (for example `client_id=` to select a
    user-assigned identity). To use a different identity source, such as
    `DefaultAzureCredential`, pass your own `credential` instead.

    The provider also serves async requests through
    `get_identity_assertion_async()`. With the default identity it uses
    `azure.identity.aio.ManagedIdentityCredential`, which needs an async
    transport (`pip install stripe-workload-identity-azure[async]`). A
    `credential` from `azure.identity.aio` is awaited as is, and you remain
    responsible for closing it; a synchronous one is run in a worker thread.

    `audience` defaults to `STRIPE_WORKLOAD_IDENTITY_AUDIENCE`. Only set it if
    Stripe has told you to use a different value: an audience Stripe does not
    expect will cause every token exchange to be rejected.
    """
    if credential is not None and credential_kwargs:
        raise TypeError(
            "azure_workload_identity() only uses extra keyword arguments to "
            "build its default ManagedIdentityCredential; pass either "
            "`credential` or those arguments, not both."
        )

    if credential is None:
        return _AzureWorkloadIdentity(
            ManagedIdentityCredential(**credential_kwargs),
            audience,
            default_credential_kwargs=credential_kwargs,
        )

    return _AzureWorkloadIdentity(credential, audience)

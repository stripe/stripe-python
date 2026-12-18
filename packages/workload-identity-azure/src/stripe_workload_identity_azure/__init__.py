from typing import Any, Literal, Optional, Protocol

from azure.core.credentials import TokenCredential
from azure.identity import ManagedIdentityCredential

__all__ = [
    "STRIPE_WORKLOAD_IDENTITY_AUDIENCE",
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


class AzureWorkloadIdentityError(Exception):
    """Raised when Azure would not produce a usable workload identity assertion."""


class _AzureWorkloadIdentity(object):
    provider: Literal["azure"] = "azure"

    def __init__(self, credential: TokenCredential, audience: str):
        self._credential = credential
        self._audience = audience

    def __repr__(self) -> str:
        return f"azure_workload_identity(audience={self._audience!r})"

    def get_identity_assertion(self) -> str:
        scope = f"{self._audience}/.default"
        try:
            access_token = self._credential.get_token(scope)
        except Exception as e:
            raise AzureWorkloadIdentityError(
                f"Unable to obtain an Azure workload identity assertion: "
                f"the credential could not get a token for scope '{scope}'. "
                f"{_SETUP_GUIDANCE}"
            ) from e

        token = getattr(access_token, "token", None)
        if not isinstance(token, str) or not token:
            raise AzureWorkloadIdentityError(
                "Unable to obtain an Azure workload identity assertion: the "
                f"credential returned no token for scope '{scope}'. "
                f"{_SETUP_GUIDANCE}"
            )

        return token


def azure_workload_identity(
    credential: Optional[TokenCredential] = None,
    audience: str = STRIPE_WORKLOAD_IDENTITY_AUDIENCE,
    **credential_kwargs: Any,
) -> WorkloadIdentityProvider:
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
        credential = ManagedIdentityCredential(**credential_kwargs)

    return _AzureWorkloadIdentity(credential, audience)

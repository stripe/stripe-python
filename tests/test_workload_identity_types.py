# pyright: strict
from typing_extensions import Literal

from stripe import (
    StripeClient,
    StripeWorkloadIdentityError,
    WorkloadIdentityProvider,
)


class _CustomProvider(object):
    provider: Literal["azure"] = "azure"

    def get_identity_assertion(self) -> str:
        return "fake.assertion"


def test_custom_provider_satisfies_the_protocol() -> None:
    provider: WorkloadIdentityProvider = _CustomProvider()

    client = StripeClient.for_workload_identity(
        "oacli_test_fake",
        provider,
        stripe_account="acct_fake",
        max_network_retries=1,
    )

    assert isinstance(client, StripeClient)


def test_workload_identity_error_is_a_stripe_error() -> None:
    error = StripeWorkloadIdentityError("nope")

    assert isinstance(error, Exception)
    assert error.user_message == "nope"

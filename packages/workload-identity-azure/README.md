# stripe-workload-identity-azure

Azure workload identity adapter for [stripe-python](https://github.com/stripe/stripe-python).

It lets an application running on Azure authenticate to Stripe without holding a
long-lived Stripe secret key. The application proves where it is running instead
of storing a credential.

This is a separate distribution from `stripe` on purpose: the core `stripe`
package never depends on a cloud SDK, so Azure's dependencies are only installed
if you use this adapter.

## Installation

```sh
pip install stripe stripe-workload-identity-azure
```

To make async requests, install the `async` extra, which adds the async transport
`azure-identity` needs:

```sh
pip install stripe "stripe-workload-identity-azure[async]"
```

During private preview, versions are PEP 440 pre-releases (for example
`0.1.0a1`), so pass `--pre` or pin the version explicitly.

Requires **Python 3.9 or newer**. It depends on
[`azure-identity`](https://pypi.org/project/azure-identity/), and not on `stripe`.

## Usage

```python
from stripe import StripeClient
from stripe_workload_identity_azure import azure_workload_identity

client = StripeClient.for_workload_identity(
    "oacli_live_...",
    azure_workload_identity(),
)

customers = client.v1.customers.list()
```

Once constructed, the client behaves like any other `StripeClient`: resources,
request options, retries, idempotency, and error handling all work the same way.

## What it does

`azure_workload_identity()` returns a provider object that Stripe's SDK calls
when it needs a credential. On each call it asks Microsoft Entra ID for an access
token for the Stripe audience, by calling `get_token("https://access.stripe.com/wif/.default")`
on an [`azure-identity`](https://learn.microsoft.com/python/api/overview/azure/identity-readme)
credential.

| | |
| --- | --- |
| Audience | `https://access.stripe.com/wif` |
| Requested scope | `https://access.stripe.com/wif/.default` |

Stripe exchanges that token for a short-lived restricted key. This package never
sees the Stripe credential, it only produces the Azure assertion.

By default the credential is `azure.identity.ManagedIdentityCredential`. Extra
keyword arguments are passed to it, which is how you select a user-assigned
managed identity:

```python
azure_workload_identity(client_id="<user-assigned identity client ID>")
```

To use a different identity source, pass any `azure.core.credentials.TokenCredential`
instead:

```python
from azure.identity import DefaultAzureCredential

azure_workload_identity(DefaultAzureCredential())
```

Passing both a `credential` and extra keyword arguments is an error, since the
keyword arguments only configure the default credential.

For async requests, the provider also implements `get_identity_assertion_async()`.
With the default identity it uses `azure.identity.aio.ManagedIdentityCredential`,
created and closed for each assertion. A credential from `azure.identity.aio` is
awaited as is, and you remain responsible for closing it. A synchronous
credential is run in a worker thread, and an async credential cannot be used for
synchronous requests.

The audience can be overridden, for example if Stripe asks you to use a different
one before you've upgraded to a version of this package with a new default:

```python
azure_workload_identity(audience="...")
```

Overriding `audience` only works if the `federation_audience` on the Stripe-side
service principal matches.

This package does not cache the assertion itself, and the Stripe SDK only asks
for a new one when it needs to refresh its Stripe key. `azure-identity` caches
the tokens it obtains, so a repeated request can return the same token until it
is close to expiry.

### Signing algorithm

Currently, Microsoft Entra ID issues the token and signs it itself (RS256), 
and the caller cannot select the algorithm.

## Local development, tests, and CI

A managed identity token is only available on Azure infrastructure with a managed
identity assigned. Anywhere else, such as a laptop, a unit test, or a CI runner
that is not on Azure, use a normal Stripe test API key or a fully mocked client
instead:

```python
client = StripeClient(os.environ["STRIPE_TEST_API_KEY"])
```

## Writing your own provider

`StripeClient.for_workload_identity` accepts any object that satisfies the
`stripe.WorkloadIdentityProvider` protocol: a `provider` attribute and a
`get_identity_assertion()` method, and optionally an async
`get_identity_assertion_async()` method for async requests. This package duplicates that protocol locally
instead of importing it, so it does not depend on `stripe`.

## Troubleshooting

| Error | What to check |
| --- | --- |
| `Unable to obtain an Azure workload identity assertion` with `ManagedIdentityCredential authentication unavailable` as the cause | The process is not running on Azure, or no managed identity is assigned to the resource it runs on. |
| The same error with a message about multiple identities or an unknown client ID | The wrong identity is selected. Pass the identity's `client_id` to `azure_workload_identity()`. |
| `Async requests need an async transport for azure-identity` | Install the `async` extra: `pip install "stripe-workload-identity-azure[async]"`. |
| `returned no token` | Azure answered without a token. Retry, and if it persists contact Azure support. |
| `Stripe rejected the workload identity token exchange` | The Stripe client ID is wrong or not enabled for workload identity, the Dashboard configuration does not trust this workload (check the Microsoft Entra tenant and identity), or the audience does not match. |

The original error from `azure-identity` is available as `__cause__` on
`AzureWorkloadIdentityError`.


## License

MIT

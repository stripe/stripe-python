---
title: Add workload identity authentication for Azure (private preview)
semver_level: minor
---

- Add `StripeClient.for_workload_identity(client_id, provider, **client_kwargs)`, which authenticates with a short-lived restricted key obtained by exchanging an identity assertion from a cloud provider, instead of a long-lived API key. Currently supports Azure through the separately distributed `stripe-workload-identity-azure` package.
- Add `StripeWorkloadIdentityError` and the `WorkloadIdentityProvider` protocol for writing a custom provider.
- Async requests are not yet supported with workload identity.

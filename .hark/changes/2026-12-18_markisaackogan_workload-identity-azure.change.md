---
title: Add workload identity authentication for Azure
semver_level: minor
---

- Add `StripeClient.for_workload_identity(client_id, provider, **client_kwargs)`, which authenticates with a short-lived restricted key obtained by exchanging an identity assertion from a cloud provider, instead of a long-lived API key. 
- Add Azure support through the separately distributed `stripe-workload-identity-azure` package.
- Support async requests with workload identity, on `asyncio`, using an async HTTP library (`httpx` or `aiohttp`).
- Add `StripeWorkloadIdentityError` and the `WorkloadIdentityProvider` protocol for writing a custom provider.

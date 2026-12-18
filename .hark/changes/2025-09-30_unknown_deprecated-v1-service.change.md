---
title: Deprecated V1 service accessors under StripeClient
semver_level: major
released_in_version: 13.0.0
---

Service accessors living directly under StripeClient (e.g. `client.customers`, `client.products`) are deprecated in favor of accessing them through the `v1` namespace:

```diff
client = StripeClient("sk_test...")

# Accessing V1 Stripe services on a StripeClient should be through the V1 namespace
- client.customers().list()
+ client.v1().customers().list()
```

The top-level services will be removed from `StripeClient` in a future release.

Refer to the [migration guide](https://github.com/stripe/stripe-python/wiki/v1-namespace-in-StripeClient) for help upgrading.

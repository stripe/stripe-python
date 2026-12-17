---
title: Omit API keys from pickled StripeObjects
pr_url: https://github.com/stripe/stripe-python/pull/1959
semver_level: major
released_in_version: 17.0.0
---

StripeObject pickles no longer preserve API keys. Before making requests through an unpickled object, call `reattach_api_key(api_key)`. This also reattaches API keys to nested objects.

See the [v17 migration guide](https://github.com/stripe/stripe-python/wiki/Migration-guide-for-v17#api-keys-are-no-longer-preserved-in-pickled-stripeobjects) for details.

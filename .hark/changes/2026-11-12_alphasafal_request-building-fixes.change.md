---
title: "Fix request-building edge cases in raw requests, decimal encoding, JSON serialization, OAuth base URLs, and parameter mutation"
semver_level: patch
---

- Allow `raw_request` to accept upper-case HTTP methods
-` Decimal` and float values are sent in plain notation instead of scientific (`0.0000001`, not `1E-7`)
-  a V2 request body containing a `StripeObject` is serialized, and an unserializable value raises a clear `TypeError` instead of `Circular reference detected`; `
- stripe.OAuth.authorize_url` honors a `stripe.connect_api_base` set after import
- `client.oauth.authorize_url`, `client.oauth.deauthorize` and GET requests that merge `expand` no longer modify the caller's params dict"

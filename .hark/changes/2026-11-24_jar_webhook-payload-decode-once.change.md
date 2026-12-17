---
title: "`Webhook.construct_event` and `StripeClient.parse_event_notification` now decode the payload once and use that value for both signature verification and parsing"
semver_level: patch
released_in_version: 17.2.0
---

- Webhook payloads passed as a `memoryview` are now decoded and verified, instead of failing signature verification.

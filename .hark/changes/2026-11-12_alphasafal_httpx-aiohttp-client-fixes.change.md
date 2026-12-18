---
title: Fix timeout, connection cleanup and proxy handling in `HTTPXClient` and `AIOHTTPClient`
semver_level: patch
released_in_version: 17.2.0
---

- `HTTPXClient(timeout=None)` and `AIOHTTPClient(timeout=None)` now disable the timeout instead of applying a default value.
- `HTTPXClient.close_async()` now also closes the synchronous client when `allow_sync_methods=True`.
- `AIOHTTPClient` now picks the proxy by the URL's scheme, matching `RequestsClient` and `HTTPXClient`. A proxy dict with only `http` or only `https` no longer raises `KeyError`, different proxies for `http` and `https` are now supported, and requests with no matching proxy connect directly.

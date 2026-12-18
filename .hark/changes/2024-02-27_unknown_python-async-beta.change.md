---
title: "**Python async** - In this beta release, async support is now \"feature complete\"."
released_in_version: 8.5.0b2
---

If you notice missing async support for something, it's probably a bug! Usage instructions for the async interface are available in the [README.md](https://github.com/stripe/stripe-python/blob/beta/README.md#async).

* [#1253](https://github.com/stripe/stripe-python/pull/1253) Beta: Support 'allow_sync_methods=False' in HTTPXClient
* [#1254](https://github.com/stripe/stripe-python/pull/1254) Beta: add AIOHTTP http client
* [#1247](https://github.com/stripe/stripe-python/pull/1247) Make `ListObject.auto_paging_iter()` implement `AsyncIterator`

---
title: Keep API keys out of FastAPI JSON encoding
semver_level: patch
---

FastAPI JSON encoding of request options, Stripe clients, and event notifications no longer includes the configured API key.

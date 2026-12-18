---
title: Keep client secrets and OAuth credentials out of request logs
semver_level: patch
jira_tickets_closed:
- RUN_DEVSDK-3821
---

- Info-level request, response and retry logs show the URL without its query string, which can hold a `client_secret`. Debug logs still show the request params.
- Debug logs of `/oauth/token` requests show `[redacted]` in place of `code` and `refresh_token` in the request, and of `access_token` and `refresh_token` in the response.

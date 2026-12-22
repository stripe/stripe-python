---
title: Keep client secrets out of `INFO` request logs and mask OAuth credentials in `DEBUG` logs
semver_level: patch
jira_tickets_closed:
- RUN_DEVSDK-3821
---

`DEBUG` logs still include other request params and response bodies, which can contain a `client_secret`.

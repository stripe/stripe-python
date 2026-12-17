---
title: Fix serialization of map-of-objects fields (e.g. `PromotionCode.restrictions.currency_options`)
semver_level: patch
released_in_version: 17.2.0
---

- Fix `str()`, `repr()` and `to_dict()` raising `ValueError: Circular reference detected` or leaving nested objects unconverted.
- Fix a `null` value for these fields breaking deserialization.

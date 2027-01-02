# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from typing_extensions import NotRequired, TypedDict


class PersonListParams(TypedDict):
    limit: NotRequired[int]
    """
    The maximum number of items per page, from `1` to `20` inclusive. Defaults to `20`.
    """

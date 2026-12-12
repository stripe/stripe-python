# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from typing_extensions import NotRequired, TypedDict


class ExtensionListParams(TypedDict):
    interface_id: NotRequired[str]
    """
    Only return Extensions implementing this interface.
    """
    limit: NotRequired[int]
    """
    Maximum number of results to return, from 1 to 100. Defaults to 10.
    """

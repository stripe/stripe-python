# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from typing import List
from typing_extensions import Literal, NotRequired, TypedDict


class AccountListParams(TypedDict):
    applied_configurations: NotRequired[
        List[Literal["customer", "merchant", "recipient", "money_manager"]]
    ]
    """
    Filter only accounts that have all of the configurations specified. If omitted, returns all accounts regardless of which configurations they have.
    """
    closed: NotRequired[bool]
    """
    Filter by whether the account is closed. If omitted, returns only Accounts that are not closed.
    """
    limit: NotRequired[int]
    """
    The maximum number of items per page, from `1` to `20` inclusive. Defaults to `20`.
    """

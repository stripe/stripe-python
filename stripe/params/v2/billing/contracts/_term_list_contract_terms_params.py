# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from typing_extensions import Literal, NotRequired, TypedDict


class TermListContractTermsParams(TypedDict):
    limit: NotRequired[int]
    """
    The maximum number of terms to return on one page.
    """
    type: NotRequired[
        "Literal['pricing_override', 'recurring_price', 'scheduled_fee', 'time_commitment']|str"
    ]
    """
    Only return terms of this type, for example `pricing_override`.
    """

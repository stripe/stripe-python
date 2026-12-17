# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from typing import List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class ContractRetrieveParams(TypedDict):
    include: NotRequired[
        List[Union[Literal["billing_settings", "terms"], str]]
    ]
    """
    Extra data to add to the response. The response doesn't contain the contract's terms or billing settings unless you
    include them. For example, pass `include: ["terms"]` to get the terms.
    """

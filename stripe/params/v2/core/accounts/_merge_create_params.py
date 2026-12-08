# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from typing import Union
from typing_extensions import Literal, NotRequired, TypedDict


class MergeCreateParams(TypedDict):
    populate_null_target_fields_from_source: NotRequired[bool]
    """
    Whether to fill `null` fields on the target Account with corresponding values from the source when those fields would otherwise cause a conflict.
    If `true`, Stripe uses the source values, which may change the status of capabilities on the target Account.
    If `false`, Stripe reports those conflicts instead. Defaults to `false` for a new merge.
    If omitted when resubmitting a failed merge, Stripe uses the previously set value.
    """
    source: "MergeCreateParamsSource"
    """
    The source resource to merge onto the target Account.
    """


class MergeCreateParamsSource(TypedDict):
    customer: NotRequired[str]
    """
    ID of the [Customer](https://docs.stripe.com/api/customers/object). Required when `source.type` is `customer`.
    """
    type: Union[Literal["customer"], str]
    """
    The type of source resource to merge.
    """

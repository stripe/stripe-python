# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from typing import List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class ContractCancelParams(TypedDict):
    comment: NotRequired[str]
    """
    Optional cancellation comment.
    """
    effective_at: NotRequired["ContractCancelParamsEffectiveAt"]
    """
    When cancellation takes effect. Requests immediate cancellation if omitted.
    """
    feedback: NotRequired[
        "Literal['customer_service', 'low_quality', 'missing_features', 'other', 'switched_service', 'too_complex', 'too_expensive', 'unused']|str"
    ]
    """
    Optional cancellation feedback.
    """
    include: NotRequired[
        List[Union[Literal["billing_settings", "terms"], str]]
    ]
    """
    Extra data to add to the response. The response doesn't contain the contract's terms or billing settings unless you
    include them. For example, pass `include: ["terms"]` to get the terms.
    """
    proration_behavior: NotRequired["Literal['none', 'prorated']|str"]
    """
    Whether Stripe prorates charges for partial service periods when the cancellation takes effect. With `prorated`,
    Stripe credits the unused part of a period that the customer already paid for. With `none`, Stripe doesn't create
    debits or credits. Defaults to `prorated`. To specify per-term proration behavior, use `terms`.
    """
    terms: NotRequired[List["ContractCancelParamsTerm"]]
    """
    Proration settings for specific terms. Each entry overrides the top-level `proration_behavior` for one term. For
    example, set `proration_behavior: "none"` for a term to not give a credit for that term only.
    """


class ContractCancelParamsEffectiveAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The cancellation timestamp. Required only when `type` is `timestamp`.
    """
    type: Union[
        Literal[
            "billing_period_end", "now", "timestamp", "time_commitment_end"
        ],
        str,
    ]
    """
    How to determine the cancellation timestamp.
    """


class ContractCancelParamsTerm(TypedDict):
    proration_behavior: NotRequired["Literal['none', 'prorated']|str"]
    """
    Whether Stripe prorates charges for partial service periods of this term: `prorated` or `none`. If you omit it,
    Stripe uses the top-level `proration_behavior` of the request.
    """
    term: "ContractCancelParamsTermTerm"
    """
    The term that this setting applies to, by ID or `lookup_key`.
    """


class ContractCancelParamsTermTerm(TypedDict):
    id: NotRequired[str]
    """
    The ID of the term, for example `ctrm_123`. Required when `type` is `id`.
    """
    lookup_key: NotRequired[str]
    """
    The `lookup_key` of the term, for example `seats`. Required when `type` is `lookup_key`.
    """
    type: Literal["id", "lookup_key"]
    """
    How you identify the term: `id` or `lookup_key`.
    """

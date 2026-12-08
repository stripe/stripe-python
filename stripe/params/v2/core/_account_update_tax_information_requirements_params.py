# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from typing_extensions import NotRequired, TypedDict


class AccountUpdateTaxInformationRequirementsParams(TypedDict):
    us_w8_or_w9: NotRequired[
        "AccountUpdateTaxInformationRequirementsParamsUsW8OrW9"
    ]
    """
    W-8/W-9 collection options. Requires a recipient configuration when provided.
    Omitting these options leaves enrollment and tax information requests unchanged.
    """


class AccountUpdateTaxInformationRequirementsParamsUsW8OrW9(TypedDict):
    block_payouts: NotRequired[bool]
    """
    Whether to block payouts until collection is complete. Defaults to false; currently has no effect.
    """
    requested: bool
    """
    Whether to enroll in W-8/W-9 collection. Setting this to true creates or reuses a tax information request.
    Setting this to false disables enrollment and discards a pending request, preserving completed requests.
    """

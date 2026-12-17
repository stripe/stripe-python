# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import UntypedStripeObject
from stripe.v2._amount import AmountParam
from typing import Dict, Optional
from typing_extensions import Literal, NotRequired, TypedDict


class FinancialAccountUpdateParams(TypedDict):
    display_name: NotRequired[str]
    """
    A descriptive name for the FinancialAccount, up to 50 characters long. This name appears in the Stripe Dashboard and embedded components.
    """
    flow_settings: NotRequired["FinancialAccountUpdateParamsFlowSettings"]
    """
    Sparse flow setting updates. Omitting a field leaves its current value unchanged.
    """
    metadata: NotRequired[
        "Dict[str, Optional[str]]|UntypedStripeObject[Optional[str]]"
    ]
    """
    Set of key-value pairs that you can attach to the FinancialAccount. Individual keys can be unset by posting
    null to them.
    """


class FinancialAccountUpdateParamsFlowSettings(TypedDict):
    received_debits: NotRequired[
        "FinancialAccountUpdateParamsFlowSettingsReceivedDebits"
    ]
    """
    Settings for received debit flows.
    """


class FinancialAccountUpdateParamsFlowSettingsReceivedDebits(TypedDict):
    ach: NotRequired[
        "FinancialAccountUpdateParamsFlowSettingsReceivedDebitsAch"
    ]
    """
    Settings for ACH received debits.
    """


class FinancialAccountUpdateParamsFlowSettingsReceivedDebitsAch(TypedDict):
    enabled: NotRequired[bool]
    """
    Whether ACH received debits are enabled. Omit to preserve the current setting, which defaults to true.
    """
    mandate_behavior: NotRequired[Literal["optional", "required"]]
    """
    Whether ACH debits need a matching active SpendingMandate.
    If `required`, every non-micro deposit ACH debit without an active SpendingMandate is rejected.
    If `optional`, ACH debits are allowed with or without one.
    """
    transaction_limit: NotRequired[AmountParam]
    """
    Account-level per-debit limit. Set to null to clear the limit.
    """

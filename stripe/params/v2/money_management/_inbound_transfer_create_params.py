# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import UntypedStripeObject
from stripe.v2._amount import AmountParam
from typing import Dict
from typing_extensions import NotRequired, TypedDict

_InboundTransferCreateParamsBase = TypedDict(
    "InboundTransferCreateParams",
    {"from": "InboundTransferCreateParamsFrom"},
)


class InboundTransferCreateParams(_InboundTransferCreateParamsBase):
    amount: AmountParam
    """
    The amount and currency to credit to the FinancialAccount.
    """
    description: NotRequired[str]
    """
    An optional, freeform description field intended to store metadata.
    """
    metadata: NotRequired["Dict[str, str]|UntypedStripeObject[str]"]
    """
    Set of key-value pairs that you can attach to an object. This can be useful for storing additional information about the object in a structured format.
    """
    network_details: NotRequired["InboundTransferCreateParamsNetworkDetails"]
    """
    Network-specific details for the InboundTransfer.
    """
    statement_descriptor: NotRequired[str]
    """
    An optional statement descriptor surfaced on the payer's bank statement. Max 10 characters.
    When omitted, Stripe sends its default descriptor.
    """
    to: "InboundTransferCreateParamsTo"
    """
    The FinancialAccount and currency to credit with the transferred funds.
    """


class InboundTransferCreateParamsFrom(TypedDict):
    currency: NotRequired[str]
    """
    An optional currency field used to specify which currency is debited from the Payment Method.
    Since many Payment Methods support only one currency, this field is optional.
    """
    payment_method: str
    """
    ID of the verified bank account credential to debit for this InboundTransfer (for example, `usba_`), not a Payments API `pm_` PaymentMethod.
    """


class InboundTransferCreateParamsNetworkDetails(TypedDict):
    ach: "InboundTransferCreateParamsNetworkDetailsAch"
    """
    ACH-specific network details. Only applied when the transfer routes over ACH.
    """


class InboundTransferCreateParamsNetworkDetailsAch(TypedDict):
    addenda: NotRequired[str]
    """
    Optional freeform payment-related information written into the type-7 ACH
    addenda record of the NACHA submission. Max 80 characters.
    """


class InboundTransferCreateParamsTo(TypedDict):
    currency: str
    """
    The currency to credit to the FinancialAccount.
    """
    financial_account: str
    """
    The FinancialAccount that receives the funds.
    """

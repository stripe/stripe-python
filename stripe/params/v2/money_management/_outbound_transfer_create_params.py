# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import UntypedStripeObject
from stripe.v2._amount import AmountParam
from typing import Dict, List, Union
from typing_extensions import Literal, NotRequired, TypedDict

_OutboundTransferCreateParamsBase = TypedDict(
    "OutboundTransferCreateParams",
    {"from": "OutboundTransferCreateParamsFrom"},
)


class OutboundTransferCreateParams(_OutboundTransferCreateParamsBase):
    amount: AmountParam
    """
    The "presentment amount" for the OutboundTransfer.
    """
    delivery_options: NotRequired[
        "OutboundTransferCreateParamsDeliveryOptions"
    ]
    """
    Delivery options to be used to send the OutboundTransfer.
    """
    description: NotRequired[str]
    """
    An arbitrary string attached to the OutboundTransfer. Often useful for displaying to users.
    """
    metadata: NotRequired["Dict[str, str]|UntypedStripeObject[str]"]
    """
    Set of key-value pairs that you can attach to an object. This can be useful for storing additional information about the object in a structured format.
    """
    recipient_verification: NotRequired[str]
    """
    The recipient verification id for this OutboundTransfer. Only required for countries with regulatory mandates to verify recipient names before OutboundTransfer creation.
    """
    statement_descriptor: NotRequired[str]
    """
    The description that appears on the receiving end for an OutboundTransfer (for example, on a bank statement). Must be between 3 and 22 characters long for most payout methods (500 for FinancialAccount payout methods), and not contain profanity.
    """
    to: "OutboundTransferCreateParamsTo"
    """
    To which payout method to send the OutboundTransfer.
    """


class OutboundTransferCreateParamsDeliveryOptions(TypedDict):
    bank_account: NotRequired["Literal['automatic', 'local', 'wire']|str"]
    """
    Open Enum. Method for bank account.
    """


class OutboundTransferCreateParamsFrom(TypedDict):
    currency: str
    """
    Describes the FinancialAmount's currency drawn from.
    """
    financial_account: str
    """
    The FinancialAccount that funds were pulled from.
    """


class OutboundTransferCreateParamsTo(TypedDict):
    currency: NotRequired[str]
    """
    Describes the currency to send to the recipient.
    If included, this currency must match a currency supported by the payout method.
    Can be omitted in the following cases:
    - payout method only supports one currency
    - payout method supports multiple currencies and one of the currencies matches the FA currency
    - payout method supports multiple currencies and one of the currencies matches the presentment currency
    Note - when both FA currency and presentment currency are supported, we pick the FA currency to minimize FX.
    """
    payout_method: str
    """
    The payout method which the OutboundTransfer uses to send payout.
    """
    payout_method_options: NotRequired[
        "OutboundTransferCreateParamsToPayoutMethodOptions"
    ]
    """
    Payout method options for the OutboundTransfer.
    """


class OutboundTransferCreateParamsToPayoutMethodOptions(TypedDict):
    bank_account: NotRequired[
        "OutboundTransferCreateParamsToPayoutMethodOptionsBankAccount"
    ]
    """
    Options for bank account payout methods.
    """


class OutboundTransferCreateParamsToPayoutMethodOptionsBankAccount(TypedDict):
    preferred_network_options: NotRequired[
        "OutboundTransferCreateParamsToPayoutMethodOptionsBankAccountPreferredNetworkOptions"
    ]
    """
    Per-network configuration options.
    """
    preferred_networks: List[
        Union[
            Literal[
                "ach",
                "becs",
                "eft",
                "fedwire",
                "fps",
                "npp",
                "rtp",
                "sepa",
                "sepa_credit",
                "sepa_instant",
                "swift",
                "tips",
            ],
            str,
        ]
    ]
    """
    The preferred networks to use for this OutboundTransfer.
    """


class OutboundTransferCreateParamsToPayoutMethodOptionsBankAccountPreferredNetworkOptions(
    TypedDict,
):
    ach: NotRequired[
        "OutboundTransferCreateParamsToPayoutMethodOptionsBankAccountPreferredNetworkOptionsAch"
    ]
    """
    ACH-specific network options.
    """


class OutboundTransferCreateParamsToPayoutMethodOptionsBankAccountPreferredNetworkOptionsAch(
    TypedDict,
):
    addenda: NotRequired[str]
    """
    Freeform ACH addenda (max 80 characters) included in the NACHA submission.
    """

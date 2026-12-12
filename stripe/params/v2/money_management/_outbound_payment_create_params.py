# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import UntypedStripeObject
from stripe.v2._amount import AmountParam
from typing import Dict, List, Union
from typing_extensions import Literal, NotRequired, TypedDict

_OutboundPaymentCreateParamsBase = TypedDict(
    "OutboundPaymentCreateParams",
    {"from": "OutboundPaymentCreateParamsFrom"},
)


class OutboundPaymentCreateParams(_OutboundPaymentCreateParamsBase):
    amount: AmountParam
    """
    The requested amount and currency for the OutboundPayment.
    """
    delivery_options: NotRequired["OutboundPaymentCreateParamsDeliveryOptions"]
    """
    Delivery options to be used to send the OutboundPayment.
    """
    description: NotRequired[str]
    """
    An arbitrary string attached to the OutboundPayment. Often useful for displaying to users.
    """
    metadata: NotRequired["Dict[str, str]|UntypedStripeObject[str]"]
    """
    Set of key-value pairs that you can attach to an object. This can be useful for storing additional information about the object in a structured format.
    """
    outbound_payment_quote: NotRequired[str]
    """
    The quote for this OutboundPayment. Only required for countries with regulatory mandates to display fee estimates before OutboundPayment creation.
    """
    purpose: NotRequired["Literal['payroll']|str"]
    """
    The purpose of the OutboundPayment.
    """
    recipient_notification: NotRequired[
        "OutboundPaymentCreateParamsRecipientNotification"
    ]
    """
    Details about the notification settings for the OutboundPayment recipient.
    """
    recipient_verification: NotRequired[str]
    """
    The ID of the RecipientVerification for this OutboundPayment. Required where recipient-name verification is mandated before creating an OutboundPayment.
    """
    statement_descriptor: NotRequired[str]
    """
    The description that appears on the receiving end for an OutboundPayment (for example, on a bank statement). Must be between 3 and 22 characters long for most payout methods (500 for FinancialAccount payout methods), and not contain profanity.
    """
    to: "OutboundPaymentCreateParamsTo"
    """
    To which payout method to send the OutboundPayment.
    """


class OutboundPaymentCreateParamsDeliveryOptions(TypedDict):
    bank_account: NotRequired["Literal['automatic', 'local', 'wire']|str"]
    """
    Open Enum. Method for bank account.
    """
    paper_check: NotRequired[
        "OutboundPaymentCreateParamsDeliveryOptionsPaperCheck"
    ]
    """
    Delivery options for paper check.
    """
    speed: NotRequired[
        "Literal['instant', 'next_business_day', 'standard']|str"
    ]
    """
    Open Enum. Speed of the payout.
    """


class OutboundPaymentCreateParamsDeliveryOptionsPaperCheck(TypedDict):
    attachment: NotRequired[str]
    """
    The ID of a file to include as an attachment with the paper check.
    """
    memo: NotRequired[str]
    """
    Memo printed on the memo field of the check.
    """
    shipping_speed: NotRequired["Literal['priority', 'standard']|str"]
    """
    Open Enum. Shipping speed of the paper check. Defaults to standard.
    """
    signature: str
    """
    Signature for the paper check.
    """


class OutboundPaymentCreateParamsFrom(TypedDict):
    currency: str
    """
    Describes the FinancialAmount's currency drawn from.
    """
    financial_account: str
    """
    The FinancialAccount that funds were pulled from.
    """


class OutboundPaymentCreateParamsRecipientNotification(TypedDict):
    setting: Literal["configured", "none"]
    """
    Closed Enum. Configuration option to enable or disable notifications to recipients.
    Do not send notifications when `setting` is `none`. Use the account setting when `setting` is `configured` or omitted.
    """


class OutboundPaymentCreateParamsTo(TypedDict):
    currency: NotRequired[str]
    """
    Describes the currency to send to the recipient.
    If included, this currency must match a currency supported by the payout method.
    Can be omitted in the following cases:
    - payout method only supports one currency
    - payout method supports multiple currencies and one matches `from.currency`
    - payout method supports multiple currencies and one matches `amount.currency`
    When both `from.currency` and `amount.currency` are supported, Stripe selects `from.currency` to minimize currency conversion.
    """
    payout_method: NotRequired[str]
    """
    The payout method which the OutboundPayment uses to send payout.
    """
    payout_method_options: NotRequired[
        "OutboundPaymentCreateParamsToPayoutMethodOptions"
    ]
    """
    Payout method options for the OutboundPayment.
    """
    recipient: str
    """
    To which account the OutboundPayment is sent.
    """


class OutboundPaymentCreateParamsToPayoutMethodOptions(TypedDict):
    bank_account: NotRequired[
        "OutboundPaymentCreateParamsToPayoutMethodOptionsBankAccount"
    ]
    """
    Options for bank account payout methods.
    """
    check_send: NotRequired[
        "OutboundPaymentCreateParamsToPayoutMethodOptionsCheckSend"
    ]
    """
    Options for check send payout methods.
    """


class OutboundPaymentCreateParamsToPayoutMethodOptionsBankAccount(TypedDict):
    preferred_network_options: NotRequired[
        "OutboundPaymentCreateParamsToPayoutMethodOptionsBankAccountPreferredNetworkOptions"
    ]
    """
    Per-network configuration options.
    """
    preferred_networks: NotRequired[
        List[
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
    ]
    """
    The preferred networks to use for this OutboundPayment.
    """


class OutboundPaymentCreateParamsToPayoutMethodOptionsBankAccountPreferredNetworkOptions(
    TypedDict,
):
    ach: NotRequired[
        "OutboundPaymentCreateParamsToPayoutMethodOptionsBankAccountPreferredNetworkOptionsAch"
    ]
    """
    ACH-specific network options.
    """


class OutboundPaymentCreateParamsToPayoutMethodOptionsBankAccountPreferredNetworkOptionsAch(
    TypedDict,
):
    addenda: NotRequired[str]
    """
    Freeform ACH addenda (max 80 characters) included in the NACHA submission.
    """
    submission: NotRequired["Literal['next_day', 'same_day']|str"]
    """
    Open Enum. ACH submission timing.
    """
    transaction_purpose: NotRequired["Literal['payroll']|str"]
    """
    The transaction purpose for this ACH payment.
    """


class OutboundPaymentCreateParamsToPayoutMethodOptionsCheckSend(TypedDict):
    attachment_file: NotRequired[str]
    """
    The ID of a file to include as an attachment with the check.
    """
    memo: NotRequired[str]
    """
    Memo printed on the memo field of the check.
    """
    shipping_speed: NotRequired["Literal['priority', 'standard']|str"]
    """
    Open Enum. Shipping speed of the check. Defaults to standard.
    """
    signature: str
    """
    Signature printed on the check.
    """

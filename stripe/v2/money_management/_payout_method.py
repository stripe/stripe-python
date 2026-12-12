# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import StripeObject
from typing import ClassVar, List, Optional, Union
from typing_extensions import Literal


class PayoutMethod(StripeObject):
    """
    Use the PayoutMethods API to list and interact with PayoutMethod objects.
    """

    OBJECT_NAME: ClassVar[Literal["v2.money_management.payout_method"]] = (
        "v2.money_management.payout_method"
    )

    class AlternativeReference(StripeObject):
        id: str
        """
        The ID of the alternative resource being referenced.
        """
        type: Union[Literal["external_account", "payment_method"], str]
        """
        The type of the alternative reference (e.g., external_account for V1 external accounts).
        """

    class ApplePay(StripeObject):
        dynamic_last4: str
        """
        The last four digits of the device account number (DPAN).
        """
        exp_month: str
        """
        The month the card expires.
        """
        exp_year: str
        """
        The year the card expires.
        """
        fingerprint: str
        """
        Uniquely identifies this particular Apple-Pay-registered DPAN (Device PAN). Refer to
        https://support.stripe.com/questions/how-do-card-numbers-work-with-apple-pay-and-google-pay-and-what-is-dynamic-last4 for more info on DPANs.
        """
        last4: str
        """
        The last 4 digits of the card number.
        """
        supported_currencies: List[str]
        """
        The list of currencies supported by this card.
        """

    class BankAccount(StripeObject):
        bank_account_type: Literal["checking", "futsu", "savings", "toza"]
        """
        The type of bank account. `futsu` and `toza` are Japan-specific types.
        """
        bank_name: str
        """
        The name of the bank this bank account is in. This field is populated automatically by Stripe.
        """
        branch_number: Optional[str]
        """
        The branch number of the bank account, if present.
        """
        country: str
        """
        The country code of the bank account.
        """
        enabled_delivery_schemes: List[str]
        """
        List of enabled flows for this bank account (wire or local).
        """
        financial_connections_account: Optional[str]
        """
        The ID of the Financial Connections Account used to create the bank account.
        """
        fingerprint: Optional[str]
        """
        Uniquely identifies this particular bank account. You can use this attribute to check whether two
        recipients who've signed up with you are using the same bank account, for example.
        """
        last4: str
        """
        The last 4 digits of the account number.
        """
        routing_number: Optional[str]
        """
        The routing number of the bank account, if present.
        """
        supported_currencies: List[str]
        """
        The list of currencies supported by this bank account.
        """
        swift_code: Optional[str]
        """
        The swift code of the bank or financial institution.
        """

    class Card(StripeObject):
        exp_month: str
        """
        The month the card expires.
        """
        exp_year: str
        """
        The year the card expires.
        """
        fingerprint: str
        """
        Uniquely identifies this particular card number. You can use this attribute to check whether two
        recipients who've signed up with you are using the same card number, for example.
        """
        last4: str
        """
        The last 4 digits of the card number.
        """
        supported_currencies: List[str]
        """
        The list of currencies supported by this bank account.
        """

    class CheckSend(StripeObject):
        class MailingAddress(StripeObject):
            city: str
            """
            City.
            """
            country: str
            """
            Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
            """
            line1: str
            """
            Address line 1 (e.g., street, PO Box, or company name).
            """
            line2: Optional[str]
            """
            Address line 2 (e.g., apartment, suite, unit, or building).
            """
            postal_code: str
            """
            ZIP or postal code.
            """
            state: str
            """
            State.
            """

        mailing_address: MailingAddress
        """
        The US mailing address the check is sent to.
        """
        payee_name: str
        """
        The name printed on the check's payee line.
        """
        _inner_class_types = {"mailing_address": MailingAddress}

    class CryptoWallet(StripeObject):
        address: str
        """
        Destination wallet address.
        """
        memo: Optional[str]
        """
        Optional field, required if network supports memos (only "stellar" currently).
        """
        network: Union[
            Literal[
                "arbitrum",
                "avalanche_c_chain",
                "base",
                "ethereum",
                "optimism",
                "polygon",
                "solana",
                "stellar",
                "tempo",
            ],
            str,
        ]
        """
        Which rail is being used to make an outbound money movement to this wallet.
        """

    class NetworkBusinessProfileWallet(StripeObject):
        network_business_profile: str
        """
        The Network ID of the Stripe profile.
        """

    class Pix(StripeObject):
        br_code: Optional[str]
        """
        A static PIX QR code payload generated by the destination bank.
        Exactly one of pix_key or br_code must be set.
        """
        pix_key: Optional[str]
        """
        The PIX key for the destination. May be a phone number, email address, CPF, CNPJ, or random key.
        Exactly one of pix_key or br_code must be set.
        Annotated as TAX_ID_SECRET because a PIX key can be a CPF or CNPJ (Brazilian tax IDs), which are
        classified as sensitive under LGPD and consistent with how CPF/CNPJ are annotated elsewhere in the codebase.
        """

    class UsageStatus(StripeObject):
        payments: Literal[
            "disabled", "eligible", "ineligible", "invalid", "requires_action"
        ]
        """
        Payments status - used when sending OutboundPayments (sending funds to recipients).
        If disabled, enable the payout method by creating an OutboundSetupIntent using [`POST /v2/money_management/outbound_setup_intents`](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents/create).
        """
        transfers: Literal[
            "disabled", "eligible", "ineligible", "invalid", "requires_action"
        ]
        """
        Transfers status - used when making an OutboundTransfer (sending funds to yourself).
        If disabled, enable the payout method by creating an OutboundSetupIntent using [`POST /v2/money_management/outbound_setup_intents`](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents/create).
        """

    alternative_reference: Optional[AlternativeReference]
    """
    The alternative reference for this payout method, if it's a projected payout method.
    """
    apple_pay: Optional[ApplePay]
    """
    The PayoutMethodApplePay object details.
    """
    archived: bool
    """
    Whether the payout method was archived. Payout methods can be archived through the /archive API,
    and they will not be automatically archived by Stripe. Archived payout methods cannot be used
    for outbound money movement.
    """
    available_payout_speeds: List[Literal["instant", "standard"]]
    """
    A set of available payout speeds for this payout method.
    """
    bank_account: Optional[BankAccount]
    """
    The PayoutMethodBankAccount object details.
    """
    card: Optional[Card]
    """
    The PayoutMethodCard object details.
    """
    check_send: Optional[CheckSend]
    """
    The PayoutMethodCheckSend object details.
    """
    created: str
    """
    Created timestamp.
    """
    crypto_wallet: Optional[CryptoWallet]
    """
    The PayoutMethodCryptoWallet object details.
    """
    id: str
    """
    ID of the PayoutMethod object.
    """
    latest_outbound_setup_intent: Optional[str]
    """
    ID of the underlying active OutboundSetupIntent object, if any.
    """
    livemode: bool
    """
    Has the value `true` if the object exists in live mode or the value `false` if the object exists in test mode.
    """
    network_business_profile_wallet: Optional[NetworkBusinessProfileWallet]
    """
    The PayoutMethodNetworkBusinessProfileWallet object details.
    """
    object: Literal["v2.money_management.payout_method"]
    """
    String representing the object's type. Objects of the same type share the same value of the object field.
    """
    pix: Optional[Pix]
    """
    The PayoutMethodPix object details.
    """
    restricted: bool
    """
    Whether the Payout Method is currently unusable for money movement, despite potentially being correctly set up.
    Please reach out to Stripe Support for more information.
    """
    type: Union[
        Literal[
            "apple_pay",
            "bank_account",
            "card",
            "check_send",
            "crypto_wallet",
            "network_business_profile_wallet",
            "pix",
        ],
        str,
    ]
    """
    Open Enum. The type of payout method.
    """
    usage_status: UsageStatus
    """
    Indicates whether the payout method has met the necessary requirements for outbound money movement.
    """
    _inner_class_types = {
        "alternative_reference": AlternativeReference,
        "apple_pay": ApplePay,
        "bank_account": BankAccount,
        "card": Card,
        "check_send": CheckSend,
        "crypto_wallet": CryptoWallet,
        "network_business_profile_wallet": NetworkBusinessProfileWallet,
        "pix": Pix,
        "usage_status": UsageStatus,
    }

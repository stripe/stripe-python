# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._request_options import RequestOptions
from stripe._stripe_object import UntypedStripeObject
from typing import Dict, List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class PaymentEvaluationCreateParams(RequestOptions):
    client_device_metadata_details: NotRequired[
        "PaymentEvaluationCreateParamsClientDeviceMetadataDetails"
    ]
    """
    Details about the Client Device Metadata to associate with the payment evaluation.
    """
    customer_details: "PaymentEvaluationCreateParamsCustomerDetails"
    """
    Details about the customer associated with the payment evaluation.
    """
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """
    metadata: NotRequired["Dict[str, str]|UntypedStripeObject[str]"]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.
    """
    payment_details: "PaymentEvaluationCreateParamsPaymentDetails"
    """
    Details about the payment.
    """
    requested_signals: NotRequired[
        List[
            Union[
                Literal[
                    "bank_initiated_return",
                    "bot",
                    "card_testing",
                    "early_fraud_warning",
                    "fraudulent_dispute",
                    "fraudulent_payment",
                ],
                str,
            ]
        ]
    ]
    """
    The signals to return in the Payment Evaluation response. Must include `fraudulent_payment`. If omitted, defaults to requesting only `fraudulent_payment`.
    """


class PaymentEvaluationCreateParamsClientDeviceMetadataDetails(TypedDict):
    data: NotRequired[
        "PaymentEvaluationCreateParamsClientDeviceMetadataDetailsData"
    ]
    """
    Direct client device attributes such as IP address and user agent. Use this as an alternative to radar_session when a Radar Session isn't available.
    """
    radar_session: NotRequired[str]
    """
    ID for the Radar Session to associate with the payment evaluation. A [Radar Session](https://docs.stripe.com/radar/radar-session) is a snapshot of the browser metadata and device details that help Radar make more accurate predictions on your payments.
    """


class PaymentEvaluationCreateParamsClientDeviceMetadataDetailsData(TypedDict):
    ip: str
    """
    The IP address of the client device.
    """
    pasted_fields: NotRequired[List[Literal["cvc", "exp", "number", "zip"]]]
    """
    Pasted fields from the checkout flow.
    """
    referrer: NotRequired[str]
    """
    The referrer of the client device.
    """
    time_on_page_ms: NotRequired[int]
    """
    The time on page in milliseconds.
    """
    user_agent: str
    """
    The user agent of the client device.
    """


class PaymentEvaluationCreateParamsCustomerDetails(TypedDict):
    customer: NotRequired[str]
    """
    The ID of the customer associated with the payment evaluation.
    """
    customer_account: NotRequired[str]
    """
    The ID of the Account representing the customer associated with the payment evaluation.
    """
    email: NotRequired[str]
    """
    The customer's email address.
    """
    name: NotRequired[str]
    """
    The customer's full name or business name.
    """
    phone: NotRequired[str]
    """
    The customer's phone number.
    """


class PaymentEvaluationCreateParamsPaymentDetails(TypedDict):
    amount: int
    """
    The intended amount to collect with this payment. A positive integer representing how much to charge in the [smallest currency unit](https://docs.stripe.com/currencies#zero-decimal) (for example, 100 cents to charge 1.00 USD or 100 to charge 100 Yen, a zero-decimal currency).
    """
    currency: str
    """
    Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
    """
    description: NotRequired[str]
    """
    An arbitrary string attached to the object. Often useful for displaying to users.
    """
    money_movement_details: NotRequired[
        "PaymentEvaluationCreateParamsPaymentDetailsMoneyMovementDetails"
    ]
    """
    Details about the payment's customer presence and type.
    """
    payment_method_details: (
        "PaymentEvaluationCreateParamsPaymentDetailsPaymentMethodDetails"
    )
    """
    Details about the payment method to use for the payment.
    """
    shipping_details: NotRequired[
        "PaymentEvaluationCreateParamsPaymentDetailsShippingDetails"
    ]
    """
    Shipping details for the payment evaluation.
    """
    statement_descriptor: NotRequired[str]
    """
    Payment statement descriptor.
    """


class PaymentEvaluationCreateParamsPaymentDetailsMoneyMovementDetails(
    TypedDict,
):
    card: NotRequired[
        "PaymentEvaluationCreateParamsPaymentDetailsMoneyMovementDetailsCard"
    ]
    """
    Describes card money movement details.
    """
    money_movement_type: Union[
        Literal["card", "sepa_debit", "us_bank_account"], str
    ]
    """
    Describes the type of money movement.
    """
    sepa_debit: NotRequired[
        "PaymentEvaluationCreateParamsPaymentDetailsMoneyMovementDetailsSepaDebit"
    ]
    """
    Describes SEPA debit money movement details.
    """
    us_bank_account: NotRequired[
        "PaymentEvaluationCreateParamsPaymentDetailsMoneyMovementDetailsUsBankAccount"
    ]
    """
    Describes US bank account money movement details.
    """


class PaymentEvaluationCreateParamsPaymentDetailsMoneyMovementDetailsCard(
    TypedDict,
):
    customer_presence: NotRequired["Literal['off_session', 'on_session']|str"]
    """
    Describes the presence of the customer during the payment.
    """
    payment_type: NotRequired[
        "Literal['one_off', 'recurring', 'setup_one_off', 'setup_recurring']|str"
    ]
    """
    Describes the type of payment.
    """


class PaymentEvaluationCreateParamsPaymentDetailsMoneyMovementDetailsSepaDebit(
    TypedDict,
):
    creditor_id: NotRequired[str]
    """
    Supply the SEPA Creditor Identifier configured for the intended debit with your selected processor. Obtain it from your processor's SEPA configuration API or onboarding/support information. Do not supply a statement descriptor, IBAN, processor merchant-account ID, or mandate reference. If the creditor identifier is unknown, omit it.
    """
    customer_presence: NotRequired["Literal['off_session', 'on_session']|str"]
    """
    Describes the presence of the customer during the payment.
    """
    payment_type: NotRequired[Literal["one_off", "recurring"]]
    """
    Describes whether this payment is one-off or recurring.
    """


class PaymentEvaluationCreateParamsPaymentDetailsMoneyMovementDetailsUsBankAccount(
    TypedDict,
):
    customer_presence: NotRequired["Literal['off_session', 'on_session']|str"]
    """
    Describes the presence of the customer during the payment.
    """
    payment_type: NotRequired[Literal["one_off", "recurring"]]
    """
    Describes the type of US bank account payment.
    """


class PaymentEvaluationCreateParamsPaymentDetailsPaymentMethodDetails(
    TypedDict,
):
    billing_details: NotRequired[
        "PaymentEvaluationCreateParamsPaymentDetailsPaymentMethodDetailsBillingDetails"
    ]
    """
    Billing information associated with the payment evaluation.
    """
    card: NotRequired[
        "PaymentEvaluationCreateParamsPaymentDetailsPaymentMethodDetailsCard"
    ]
    """
    Masked/raw PAN card details to use as an alternative to a payment_method token.
    """
    cashapp: NotRequired[
        "PaymentEvaluationCreateParamsPaymentDetailsPaymentMethodDetailsCashapp"
    ]
    """
    Inline Cash App Pay details.
    """
    payment_method: NotRequired[str]
    """
    ID of the payment method used in this payment evaluation.
    """
    paypal: NotRequired[
        "PaymentEvaluationCreateParamsPaymentDetailsPaymentMethodDetailsPaypal"
    ]
    """
    Inline PayPal details.
    """
    type: NotRequired["Literal['card', 'cashapp', 'paypal']|str"]
    """
    Type of the inline payment method details. Required when `payment_method` is omitted.
    """


class PaymentEvaluationCreateParamsPaymentDetailsPaymentMethodDetailsBillingDetails(
    TypedDict,
):
    address: NotRequired[
        "PaymentEvaluationCreateParamsPaymentDetailsPaymentMethodDetailsBillingDetailsAddress"
    ]
    """
    Billing address.
    """
    email: NotRequired[str]
    """
    Email address.
    """
    name: NotRequired[str]
    """
    Full name.
    """
    phone: NotRequired[str]
    """
    Billing phone number (including extension).
    """


class PaymentEvaluationCreateParamsPaymentDetailsPaymentMethodDetailsBillingDetailsAddress(
    TypedDict,
):
    city: NotRequired[str]
    """
    City, district, suburb, town, or village.
    """
    country: NotRequired[str]
    """
    Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
    """
    line1: NotRequired[str]
    """
    Address line 1, such as the street, PO Box, or company name.
    """
    line2: NotRequired[str]
    """
    Address line 2, such as the apartment, suite, unit, or building.
    """
    postal_code: NotRequired[str]
    """
    ZIP or postal code.
    """
    state: NotRequired[str]
    """
    State, county, province, or region ([ISO 3166-2](https://en.wikipedia.org/wiki/ISO_3166-2)).
    """


class PaymentEvaluationCreateParamsPaymentDetailsPaymentMethodDetailsCard(
    TypedDict,
):
    cvc: NotRequired[str]
    """
    The CVC of the card.
    """
    exp_month: int
    """
    Two-digit number representing the card's expiration month.
    """
    exp_year: int
    """
    Four-digit number representing the card's expiration year.
    """
    first6: NotRequired[str]
    """
    First six digits of the card number.
    """
    last4: NotRequired[str]
    """
    Last four digits of the card number.
    """
    number: NotRequired[str]
    """
    The card number, as a string without any separators.
    """


class PaymentEvaluationCreateParamsPaymentDetailsPaymentMethodDetailsCashapp(
    TypedDict,
):
    buyer_id: str
    """
    A unique and immutable identifier assigned by Cash App to every buyer.
    """
    cashtag: NotRequired[str]
    """
    A public identifier for buyers using Cash App.
    """


class PaymentEvaluationCreateParamsPaymentDetailsPaymentMethodDetailsPaypal(
    TypedDict,
):
    country: NotRequired[str]
    """
    Two-letter ISO code representing the buyer's country.
    """
    payer_email: str
    """
    PayPal account owner's email.
    """
    payer_id: str
    """
    PayPal account PayerID. This identifier uniquely identifies the PayPal customer.
    """
    payer_name: NotRequired[str]
    """
    PayPal account owner's full name.
    """


class PaymentEvaluationCreateParamsPaymentDetailsShippingDetails(TypedDict):
    address: NotRequired[
        "PaymentEvaluationCreateParamsPaymentDetailsShippingDetailsAddress"
    ]
    """
    Shipping address.
    """
    name: NotRequired[str]
    """
    Shipping name.
    """
    phone: NotRequired[str]
    """
    Shipping phone number.
    """


class PaymentEvaluationCreateParamsPaymentDetailsShippingDetailsAddress(
    TypedDict,
):
    city: NotRequired[str]
    """
    City, district, suburb, town, or village.
    """
    country: NotRequired[str]
    """
    Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
    """
    line1: NotRequired[str]
    """
    Address line 1, such as the street, PO Box, or company name.
    """
    line2: NotRequired[str]
    """
    Address line 2, such as the apartment, suite, unit, or building.
    """
    postal_code: NotRequired[str]
    """
    ZIP or postal code.
    """
    state: NotRequired[str]
    """
    State, county, province, or region ([ISO 3166-2](https://en.wikipedia.org/wiki/ISO_3166-2)).
    """

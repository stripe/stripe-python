# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._request_options import RequestOptions
from stripe._stripe_object import UntypedStripeObject
from typing import Dict, List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class PaymentRecordReportPaymentParams(RequestOptions):
    amount_requested: "PaymentRecordReportPaymentParamsAmountRequested"
    """
    The amount you initially requested for this payment.
    """
    canceled: NotRequired["PaymentRecordReportPaymentParamsCanceled"]
    """
    Information about the payment attempt cancelation.
    """
    customer_details: NotRequired[
        "PaymentRecordReportPaymentParamsCustomerDetails"
    ]
    """
    Customer information for this payment.
    """
    customer_presence: NotRequired["Literal['off_session', 'on_session']|str"]
    """
    Indicates whether the customer was present in your checkout flow during this payment.
    """
    description: NotRequired[str]
    """
    An arbitrary string attached to the object. Often useful for displaying to users.
    """
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """
    failed: NotRequired["PaymentRecordReportPaymentParamsFailed"]
    """
    Information about the payment attempt failure.
    """
    guaranteed: NotRequired["PaymentRecordReportPaymentParamsGuaranteed"]
    """
    Information about the payment attempt guarantee.
    """
    initiated_at: int
    """
    When the reported payment was initiated. Measured in seconds since the Unix epoch.
    """
    metadata: NotRequired[
        "Literal['']|Dict[str, str]|UntypedStripeObject[str]"
    ]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.
    """
    outcome: NotRequired["Literal['canceled', 'failed', 'guaranteed']|str"]
    """
    The outcome of the reported payment.
    """
    payment_method_details: (
        "PaymentRecordReportPaymentParamsPaymentMethodDetails"
    )
    """
    Information about the Payment Method debited for this payment.
    """
    processor_details: NotRequired[
        "PaymentRecordReportPaymentParamsProcessorDetails"
    ]
    """
    Processor information for this payment.
    """
    shipping_details: NotRequired[
        "PaymentRecordReportPaymentParamsShippingDetails"
    ]
    """
    Shipping information for this payment.
    """


class PaymentRecordReportPaymentParamsAmountRequested(TypedDict):
    currency: str
    """
    Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
    """
    value: int
    """
    A positive integer representing the amount in the currency's [minor unit](https://docs.stripe.com/currencies#zero-decimal). For example, `100` can represent 1 USD or 100 JPY.
    """


class PaymentRecordReportPaymentParamsCanceled(TypedDict):
    canceled_at: NotRequired[int]
    """
    When the reported payment was canceled. Measured in seconds since the Unix epoch.
    """
    payment_evaluations: NotRequired[List[str]]
    """
    Payment evaluations associated with this reported payment.
    """
    reason: NotRequired[
        "Literal['blocked_for_fraud', 'merchant_canceled', 'rerouted']|str"
    ]
    """
    The reason the payment attempt was canceled.
    """


class PaymentRecordReportPaymentParamsCustomerDetails(TypedDict):
    customer: NotRequired[str]
    """
    The customer who made the payment.
    """
    email: NotRequired[str]
    """
    The customer's email address.
    """
    name: NotRequired[str]
    """
    The customer's name.
    """
    phone: NotRequired[str]
    """
    The customer's phone number.
    """


class PaymentRecordReportPaymentParamsFailed(TypedDict):
    failed_at: NotRequired[int]
    """
    When the reported payment failed. Measured in seconds since the Unix epoch.
    """
    failure_code: NotRequired[
        "Literal['authentication_failure', 'expired_payment_method', 'incorrect_cvc', 'incorrect_number', 'incorrect_postal_code', 'insufficient_funds', 'payment_method_customer_decline', 'payment_method_provider_unknown_outcome', 'payment_method_restricted', 'processing_error']|str"
    ]
    """
    The failure code for this payment attempt. Must be one of `payment_method_customer_decline`, `payment_method_provider_unknown_outcome`, `authentication_failure`, `expired_payment_method`, `incorrect_cvc`, `incorrect_number`, `incorrect_postal_code`, `insufficient_funds`, `processing_error`, or `payment_method_restricted`.
    """
    payment_evaluations: NotRequired[List[str]]
    """
    Payment evaluations associated with this reported payment.
    """
    processor_details: NotRequired[
        "PaymentRecordReportPaymentParamsFailedProcessorDetails"
    ]
    """
    Processor information for this payment.
    """


class PaymentRecordReportPaymentParamsFailedProcessorDetails(TypedDict):
    custom: NotRequired[
        "PaymentRecordReportPaymentParamsFailedProcessorDetailsCustom"
    ]
    """
    Information about the custom processor used to make this payment.
    """
    type: Literal["custom"]
    """
    The type of the processor details. An additional hash is included on processor_details with a name matching this value. It contains additional information specific to the processor.
    """


class PaymentRecordReportPaymentParamsFailedProcessorDetailsCustom(TypedDict):
    payment_reference: str
    """
    An opaque string for manual reconciliation of this payment, for example a check number or a payment processor ID.
    """


class PaymentRecordReportPaymentParamsGuaranteed(TypedDict):
    guaranteed_at: NotRequired[int]
    """
    When the reported payment was guaranteed. Measured in seconds since the Unix epoch.
    """
    payment_evaluations: NotRequired[List[str]]
    """
    Payment evaluations associated with this reported payment.
    """
    processor_details: NotRequired[
        "PaymentRecordReportPaymentParamsGuaranteedProcessorDetails"
    ]
    """
    Processor information for this payment.
    """


class PaymentRecordReportPaymentParamsGuaranteedProcessorDetails(TypedDict):
    custom: NotRequired[
        "PaymentRecordReportPaymentParamsGuaranteedProcessorDetailsCustom"
    ]
    """
    Information about the custom processor used to make this payment.
    """
    type: Literal["custom"]
    """
    The type of the processor details. An additional hash is included on processor_details with a name matching this value. It contains additional information specific to the processor.
    """


class PaymentRecordReportPaymentParamsGuaranteedProcessorDetailsCustom(
    TypedDict,
):
    payment_reference: str
    """
    An opaque string for manual reconciliation of this payment, for example a check number or a payment processor ID.
    """


class PaymentRecordReportPaymentParamsPaymentMethodDetails(TypedDict):
    billing_details: NotRequired[
        "PaymentRecordReportPaymentParamsPaymentMethodDetailsBillingDetails"
    ]
    """
    The billing details associated with the method of payment.
    """
    card: NotRequired[
        "PaymentRecordReportPaymentParamsPaymentMethodDetailsCard"
    ]
    """
    Information about the card payment method used to make this payment.
    """
    custom: NotRequired[
        "PaymentRecordReportPaymentParamsPaymentMethodDetailsCustom"
    ]
    """
    Information about the custom (user-defined) payment method used to make this payment.
    """
    payment_method: NotRequired[str]
    """
    ID of the Stripe Payment Method used to make this payment.
    """
    type: NotRequired["Literal['card', 'custom', 'us_bank_account']|str"]
    """
    The type of the payment method details. An additional hash is included on the payment_method_details with a name matching this value. It contains additional information specific to the type.
    """
    us_bank_account: NotRequired[
        "PaymentRecordReportPaymentParamsPaymentMethodDetailsUsBankAccount"
    ]
    """
    Details about the US bank account payment method.
    """


class PaymentRecordReportPaymentParamsPaymentMethodDetailsBillingDetails(
    TypedDict,
):
    address: NotRequired[
        "PaymentRecordReportPaymentParamsPaymentMethodDetailsBillingDetailsAddress"
    ]
    """
    The billing address associated with the method of payment.
    """
    email: NotRequired[str]
    """
    The billing email associated with the method of payment.
    """
    name: NotRequired[str]
    """
    The billing name associated with the method of payment.
    """
    phone: NotRequired[str]
    """
    The billing phone number associated with the method of payment.
    """


class PaymentRecordReportPaymentParamsPaymentMethodDetailsBillingDetailsAddress(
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


class PaymentRecordReportPaymentParamsPaymentMethodDetailsCard(TypedDict):
    checks: NotRequired[
        "PaymentRecordReportPaymentParamsPaymentMethodDetailsCardChecks"
    ]
    """
    Verification checks performed on the card.
    """
    mcc: NotRequired[str]
    """
    The merchant category code (MCC) for this payment attempt, as a four-digit string. For example, `5812`.
    """
    network: NotRequired[
        "Literal['amex', 'cartes_bancaires', 'diners', 'discover', 'eftpos_au', 'interac', 'jcb', 'link', 'mastercard', 'unionpay', 'unknown', 'visa']|str"
    ]
    """
    Identifies which network this charge was processed on. Can be `amex`, `cartes_bancaires`, `diners`, `discover`, `eftpos_au`, `interac`, `jcb`, `link`, `mastercard`, `unionpay`, `visa`, or `unknown`.
    """
    network_advice_code: NotRequired[str]
    """
    Advice code from the card network for the failed payment.
    """
    network_decline_code: NotRequired[str]
    """
    Decline code from the card network for the failed payment.
    """
    three_d_secure: NotRequired[
        "PaymentRecordReportPaymentParamsPaymentMethodDetailsCardThreeDSecure"
    ]
    """
    Populated if this transaction used 3D Secure authentication.
    """


class PaymentRecordReportPaymentParamsPaymentMethodDetailsCardChecks(
    TypedDict
):
    address_line1_check: NotRequired[
        "Literal['fail', 'pass', 'unavailable', 'unchecked']|str"
    ]
    """
    The result of the check on the cardholder's address line 1.
    """
    address_postal_code_check: NotRequired[
        "Literal['fail', 'pass', 'unavailable', 'unchecked']|str"
    ]
    """
    The result of the check on the cardholder's postal code.
    """
    cvc_check: NotRequired[
        "Literal['fail', 'pass', 'unavailable', 'unchecked']|str"
    ]
    """
    The result of the check on the card's CVC.
    """


class PaymentRecordReportPaymentParamsPaymentMethodDetailsCardThreeDSecure(
    TypedDict,
):
    authentication_flow: NotRequired[
        "Literal['challenge', 'frictionless']|str"
    ]
    """
    For authenticated transactions: Indicates how the issuing bank authenticated the customer.
    """
    electronic_commerce_indicator: NotRequired[
        "Literal['01', '02', '05', '06', '07']|str"
    ]
    """
    The Electronic Commerce Indicator (ECI). A protocol-level field indicating what degree of authentication was performed.
    """
    exemption_indicator: NotRequired["Literal['low_risk', 'none']|str"]
    """
    The exemption requested via 3DS and accepted by the issuer at authentication time.
    """
    result: Union[
        Literal[
            "attempt_acknowledged",
            "authenticated",
            "exempted",
            "failed",
            "not_supported",
            "processing_error",
        ],
        str,
    ]
    """
    Indicates the outcome of 3D Secure authentication.
    """
    result_reason: NotRequired[
        "Literal['abandoned', 'canceled', 'card_not_enrolled', 'network_not_supported', 'protocol_error', 'rejected']|str"
    ]
    """
    Additional information about why 3D Secure succeeded or failed, based on the `result`.
    """
    version: Union[Literal["1.0.2", "2.1.0", "2.2.0", "2.3.0", "2.3.1"], str]
    """
    The version of 3D Secure that was used.
    """


class PaymentRecordReportPaymentParamsPaymentMethodDetailsCustom(TypedDict):
    display_name: NotRequired[str]
    """
    Display name for the custom (user-defined) payment method type used to make this payment.
    """
    type: NotRequired[str]
    """
    The custom payment method type associated with this payment.
    """


class PaymentRecordReportPaymentParamsPaymentMethodDetailsUsBankAccount(
    TypedDict,
):
    return_code: NotRequired[str]
    """
    NACHA ACH return code for a failed US bank account payment.
    """


class PaymentRecordReportPaymentParamsProcessorDetails(TypedDict):
    custom: NotRequired[
        "PaymentRecordReportPaymentParamsProcessorDetailsCustom"
    ]
    """
    Information about the custom processor used to make this payment.
    """
    type: Literal["custom"]
    """
    The type of the processor details. An additional hash is included on processor_details with a name matching this value. It contains additional information specific to the processor.
    """


class PaymentRecordReportPaymentParamsProcessorDetailsCustom(TypedDict):
    payment_reference: str
    """
    An opaque string for manual reconciliation of this payment, for example a check number or a payment processor ID.
    """


class PaymentRecordReportPaymentParamsShippingDetails(TypedDict):
    address: NotRequired[
        "PaymentRecordReportPaymentParamsShippingDetailsAddress"
    ]
    """
    The physical shipping address.
    """
    name: NotRequired[str]
    """
    The shipping recipient's name.
    """
    phone: NotRequired[str]
    """
    The shipping recipient's phone number.
    """


class PaymentRecordReportPaymentParamsShippingDetailsAddress(TypedDict):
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

# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._expandable_field import ExpandableField
from stripe._list_object import ListObject
from stripe._listable_api_resource import ListableAPIResource
from stripe._stripe_object import StripeObject, UntypedStripeObject
from stripe._util import class_method_variant, sanitize_id
from typing import ClassVar, List, Optional, Union, cast, overload
from typing_extensions import Literal, Unpack, TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._mandate import Mandate
    from stripe._payment_method import PaymentMethod
    from stripe.params._payment_attempt_record_list_params import (
        PaymentAttemptRecordListParams,
    )
    from stripe.params._payment_attempt_record_report_authenticated_params import (
        PaymentAttemptRecordReportAuthenticatedParams,
    )
    from stripe.params._payment_attempt_record_report_authorized_params import (
        PaymentAttemptRecordReportAuthorizedParams,
    )
    from stripe.params._payment_attempt_record_report_canceled_params import (
        PaymentAttemptRecordReportCanceledParams,
    )
    from stripe.params._payment_attempt_record_report_early_fraud_warning_params import (
        PaymentAttemptRecordReportEarlyFraudWarningParams,
    )
    from stripe.params._payment_attempt_record_report_failed_params import (
        PaymentAttemptRecordReportFailedParams,
    )
    from stripe.params._payment_attempt_record_report_guaranteed_params import (
        PaymentAttemptRecordReportGuaranteedParams,
    )
    from stripe.params._payment_attempt_record_report_informational_params import (
        PaymentAttemptRecordReportInformationalParams,
    )
    from stripe.params._payment_attempt_record_report_refund_params import (
        PaymentAttemptRecordReportRefundParams,
    )
    from stripe.params._payment_attempt_record_retrieve_params import (
        PaymentAttemptRecordRetrieveParams,
    )


class PaymentAttemptRecord(ListableAPIResource["PaymentAttemptRecord"]):
    """
    A Payment Attempt Record represents an individual attempt at making a payment, on or off Stripe.
    Each payment attempt tries to collect a fixed amount of money from a fixed customer and payment
    method. Payment Attempt Records are attached to Payment Records. Only one attempt per Payment Record
    can have guaranteed funds.
    """

    OBJECT_NAME: ClassVar[Literal["payment_attempt_record"]] = (
        "payment_attempt_record"
    )

    class Amount(StripeObject):
        currency: str
        """
        Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
        """
        value: int
        """
        A positive integer representing the amount in the currency's [minor unit](https://docs.stripe.com/currencies#zero-decimal). For example, `100` can represent 1 USD or 100 JPY.
        """

    class AmountAuthorized(StripeObject):
        currency: str
        """
        Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
        """
        value: int
        """
        A positive integer representing the amount in the currency's [minor unit](https://docs.stripe.com/currencies#zero-decimal). For example, `100` can represent 1 USD or 100 JPY.
        """

    class AmountCanceled(StripeObject):
        currency: str
        """
        Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
        """
        value: int
        """
        A positive integer representing the amount in the currency's [minor unit](https://docs.stripe.com/currencies#zero-decimal). For example, `100` can represent 1 USD or 100 JPY.
        """

    class AmountFailed(StripeObject):
        currency: str
        """
        Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
        """
        value: int
        """
        A positive integer representing the amount in the currency's [minor unit](https://docs.stripe.com/currencies#zero-decimal). For example, `100` can represent 1 USD or 100 JPY.
        """

    class AmountGuaranteed(StripeObject):
        currency: str
        """
        Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
        """
        value: int
        """
        A positive integer representing the amount in the currency's [minor unit](https://docs.stripe.com/currencies#zero-decimal). For example, `100` can represent 1 USD or 100 JPY.
        """

    class AmountRefunded(StripeObject):
        currency: str
        """
        Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
        """
        value: int
        """
        A positive integer representing the amount in the currency's [minor unit](https://docs.stripe.com/currencies#zero-decimal). For example, `100` can represent 1 USD or 100 JPY.
        """

    class AmountRequested(StripeObject):
        currency: str
        """
        Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
        """
        value: int
        """
        A positive integer representing the amount in the currency's [minor unit](https://docs.stripe.com/currencies#zero-decimal). For example, `100` can represent 1 USD or 100 JPY.
        """

    class CustomerDetails(StripeObject):
        customer: Optional[str]
        """
        ID of the Stripe Customer associated with this payment.
        """
        email: Optional[str]
        """
        The customer's email address.
        """
        name: Optional[str]
        """
        The customer's name.
        """
        phone: Optional[str]
        """
        The customer's phone number.
        """

    class DisputeDetails(StripeObject):
        class Reinstated(StripeObject):
            currency: str
            """
            Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
            """
            value: int
            """
            A positive integer representing the amount in the currency's [minor unit](https://docs.stripe.com/currencies#zero-decimal). For example, `100` can represent 1 USD or 100 JPY.
            """

        class Withdrawn(StripeObject):
            currency: str
            """
            Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
            """
            value: int
            """
            A positive integer representing the amount in the currency's [minor unit](https://docs.stripe.com/currencies#zero-decimal). For example, `100` can represent 1 USD or 100 JPY.
            """

        reinstated: UntypedStripeObject[Reinstated]
        """
        Total amounts reinstated across all disputes, keyed by currency, with each value containing the total for that currency. Withdrawals are not subtracted from these totals.
        """
        withdrawn: UntypedStripeObject[Withdrawn]
        """
        Total amounts withdrawn across all disputes, keyed by currency, with each value containing the total for that currency. Reinstatements are not subtracted from these totals.
        """
        _inner_class_types = {"reinstated": Reinstated, "withdrawn": Withdrawn}
        _inner_class_dicts = ["reinstated", "withdrawn"]

    class FailureDetails(StripeObject):
        code: Optional[str]
        """
        For some errors that could be handled programmatically, a short string indicating the [error code](https://docs.stripe.com/error-codes) reported.
        """
        decline_code: Optional[str]
        """
        The normalized Stripe [decline code](https://docs.stripe.com/declines/codes) for the failure, if available. Adds detail to `code`, which is the main reason for the failure. Mostly present for card declines.
        """
        message: Optional[str]
        """
        A human-readable message providing more details about the error. For card errors, these messages can be shown to your users.
        """
        processor_decline_code: Optional[str]
        """
        The raw decline code reported by the processor.
        """
        processor_message: Optional[str]
        """
        The raw message reported by the processor.
        """
        type: Optional[
            Union[
                Literal[
                    "authentication_failed",
                    "authorization_failed",
                    "authorization_partially_failed",
                    "capture_failed",
                ],
                str,
            ]
        ]
        """
        The type of failure that occurred
        """

    class PaymentMethodDetails(StripeObject):
        class AchCreditTransfer(StripeObject):
            account_number: Optional[str]
            """
            Account number to transfer funds to.
            """
            bank_name: Optional[str]
            """
            Name of the bank associated with the routing number.
            """
            routing_number: Optional[str]
            """
            Routing transit number for the bank account to transfer funds to.
            """
            swift_code: Optional[str]
            """
            SWIFT code of the bank associated with the routing number.
            """

        class AchDebit(StripeObject):
            account_holder_type: Optional[
                Union[Literal["company", "individual"], str]
            ]
            """
            Type of entity that holds the account. This can be either `individual` or `company`.
            """
            bank_name: Optional[str]
            """
            Name of the bank associated with the bank account.
            """
            country: Optional[str]
            """
            Two-letter ISO code representing the country the bank account is located in.
            """
            fingerprint: Optional[str]
            """
            Uniquely identifies this particular bank account. You can use this attribute to check whether two bank accounts are the same.
            """
            last4: Optional[str]
            """
            Last four digits of the bank account number.
            """
            routing_number: Optional[str]
            """
            Routing transit number of the bank account.
            """

        class AcssDebit(StripeObject):
            bank_name: Optional[str]
            """
            Name of the bank associated with the bank account.
            """
            expected_debit_date: Optional[str]
            """
            Estimated date to debit the customer's bank account. A date string in YYYY-MM-DD format.
            """
            fingerprint: Optional[str]
            """
            Uniquely identifies this particular bank account. You can use this attribute to check whether two bank accounts are the same.
            """
            institution_number: Optional[str]
            """
            Institution number of the bank account
            """
            last4: Optional[str]
            """
            Last four digits of the bank account number.
            """
            mandate: Optional[str]
            """
            ID of the mandate used to make this payment.
            """
            payment_reference: Optional[str]
            """
            The payment reference for this transaction. Your customer's bank can use it to locate the payment.
            """
            transit_number: Optional[str]
            """
            Transit number of the bank account.
            """

        class AeonPay(StripeObject):
            pass

        class Affirm(StripeObject):
            location: Optional[str]
            """
            ID of the location that this reader is assigned to.
            """
            reader: Optional[str]
            """
            ID of the reader this transaction was made on.
            """
            transaction_id: Optional[str]
            """
            The Affirm transaction ID associated with this payment.
            """

        class AfterpayClearpay(StripeObject):
            order_id: Optional[str]
            """
            The Afterpay order ID associated with this payment intent.
            """
            reference: Optional[str]
            """
            Order identifier shown to the merchant in Afterpay's online portal.
            """

        class Alipay(StripeObject):
            buyer_id: Optional[str]
            """
            Uniquely identifies this particular Alipay account. You can use this attribute to check whether two Alipay accounts are the same.
            """
            fingerprint: Optional[str]
            """
            Uniquely identifies this particular Alipay account. You can use this attribute to check whether two Alipay accounts are the same.
            """
            transaction_id: Optional[str]
            """
            Transaction ID of this particular Alipay transaction.
            """

        class Alma(StripeObject):
            class Installments(StripeObject):
                count: int
                """
                The number of installments.
                """

            installments: Optional[Installments]
            transaction_id: Optional[str]
            """
            The Alma transaction ID associated with this payment.
            """
            _inner_class_types = {"installments": Installments}

        class AmazonPay(StripeObject):
            class Funding(StripeObject):
                class Card(StripeObject):
                    brand: Optional[str]
                    """
                    Card brand. Can be `American Express`, `Cartes Bancaires`, `Diners Club`, `Discover`, `Eftpos Australia`, `Girocard`, `JCB`, `MasterCard`, `UnionPay`, `Visa`, or `Unknown`.
                    """
                    brand_product: Optional[str]
                    """
                    The [product code](https://stripe.com/docs/card-product-codes) that identifies the specific program or product associated with a card. (For internal use only and not typically available in standard API requests.)
                    """
                    country: Optional[str]
                    """
                    Two-letter ISO code representing the country of the card. You could use this attribute to get a sense of the international breakdown of cards you've collected.
                    """
                    exp_month: Optional[int]
                    """
                    Two-digit number representing the card's expiration month.
                    """
                    exp_year: Optional[int]
                    """
                    Four-digit number representing the card's expiration year.
                    """
                    funding: Optional[str]
                    """
                    Card funding type. Can be `credit`, `debit`, `prepaid`, or `unknown`.
                    """
                    last4: Optional[str]
                    """
                    The last four digits of the card.
                    """

                card: Optional[Card]
                type: Optional[Union[Literal["card"], str]]
                """
                funding type of the underlying payment method.
                """
                _inner_class_types = {"card": Card}

            funding: Optional[Funding]
            transaction_id: Optional[str]
            """
            The Amazon Pay transaction ID associated with this payment.
            """
            _inner_class_types = {"funding": Funding}

        class AuBecsDebit(StripeObject):
            bsb_number: Optional[str]
            """
            Bank-State-Branch number of the bank account.
            """
            expected_debit_date: Optional[str]
            """
            Estimated date to debit the customer's bank account. A date string in YYYY-MM-DD format.
            """
            fingerprint: Optional[str]
            """
            Uniquely identifies this particular bank account. You can use this attribute to check whether two bank accounts are the same.
            """
            last4: Optional[str]
            """
            Last four digits of the bank account number.
            """
            mandate: Optional[str]
            """
            ID of the mandate used to make this payment.
            """
            payment_reference: Optional[str]
            """
            The payment reference for this transaction. Your customer's bank can use it to locate the payment.
            """

        class AuPay(StripeObject):
            pass

        class BacsDebit(StripeObject):
            expected_debit_date: Optional[str]
            """
            Estimated date to debit the customer's bank account. A date string in YYYY-MM-DD format.
            """
            fingerprint: Optional[str]
            """
            Uniquely identifies this particular bank account. You can use this attribute to check whether two bank accounts are the same.
            """
            last4: Optional[str]
            """
            Last four digits of the bank account number.
            """
            mandate: Optional[str]
            """
            ID of the mandate used to make this payment.
            """
            payment_reference: Optional[str]
            """
            The payment reference for this transaction. Your customer's bank can use it to locate the payment.
            """
            sort_code: Optional[str]
            """
            Sort code of the bank account. (e.g., `10-20-30`)
            """

        class Bancontact(StripeObject):
            bank_code: Optional[str]
            """
            Bank code of bank associated with the bank account.
            """
            bank_name: Optional[str]
            """
            Name of the bank associated with the bank account.
            """
            bic: Optional[str]
            """
            Bank Identifier Code of the bank associated with the bank account.
            """
            generated_sepa_debit: Optional[ExpandableField["PaymentMethod"]]
            """
            The ID of the SEPA Direct Debit PaymentMethod which was generated by this Charge.
            """
            generated_sepa_debit_mandate: Optional[ExpandableField["Mandate"]]
            """
            The mandate for the SEPA Direct Debit PaymentMethod which was generated by this Charge.
            """
            iban_last4: Optional[str]
            """
            Last four characters of the IBAN.
            """
            preferred_language: Optional[
                Union[Literal["de", "en", "fr", "nl"], str]
            ]
            """
            Preferred language of the Bancontact authorization page that the customer is redirected to. Can be one of `en`, `de`, `fr`, or `nl`
            """
            verified_name: Optional[str]
            """
            Owner's verified full name. Values are verified or provided by Bancontact directly (if supported) at the time of authorization or settlement. They cannot be set or mutated.
            """

        class Billie(StripeObject):
            transaction_id: Optional[str]
            """
            The Billie transaction ID associated with this payment.
            """

        class BillingDetails(StripeObject):
            class Address(StripeObject):
                city: Optional[str]
                """
                City, district, suburb, town, or village.
                """
                country: Optional[str]
                """
                Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
                """
                line1: Optional[str]
                """
                Address line 1, such as the street, PO Box, or company name.
                """
                line2: Optional[str]
                """
                Address line 2, such as the apartment, suite, unit, or building.
                """
                postal_code: Optional[str]
                """
                ZIP or postal code.
                """
                state: Optional[str]
                """
                State, county, province, or region ([ISO 3166-2](https://en.wikipedia.org/wiki/ISO_3166-2)).
                """

            address: Address
            """
            A representation of a physical address.
            """
            email: Optional[str]
            """
            The billing email associated with the method of payment.
            """
            name: Optional[str]
            """
            The billing name associated with the method of payment.
            """
            phone: Optional[str]
            """
            The billing phone number associated with the method of payment.
            """
            _inner_class_types = {"address": Address}

        class Bizum(StripeObject):
            buyer_id: Optional[str]
            """
            A unique identifier for the buyer as determined by the local payment processor.
            """
            transaction_id: Optional[str]
            """
            The Bizum transaction ID associated with this payment.
            """

        class Blik(StripeObject):
            buyer_id: Optional[str]
            """
            A unique and immutable identifier assigned by BLIK to every buyer.
            """

        class Boleto(StripeObject):
            tax_id: Optional[str]
            """
            The tax ID of the customer (CPF for individuals consumers or CNPJ for businesses consumers)
            """

        class Card(StripeObject):
            class Checks(StripeObject):
                address_line1_check: Optional[
                    Union[
                        Literal["fail", "pass", "unavailable", "unchecked"],
                        str,
                    ]
                ]
                """
                If you provide a value for `address.line1`, the check result is one of `pass`, `fail`, `unavailable`, or `unchecked`.
                """
                address_postal_code_check: Optional[
                    Union[
                        Literal["fail", "pass", "unavailable", "unchecked"],
                        str,
                    ]
                ]
                """
                If you provide an address postal code, the check result is one of `pass`, `fail`, `unavailable`, or `unchecked`.
                """
                cvc_check: Optional[
                    Union[
                        Literal["fail", "pass", "unavailable", "unchecked"],
                        str,
                    ]
                ]
                """
                If you provide a CVC, the check results is one of `pass`, `fail`, `unavailable`, or `unchecked`.
                """

            class Installments(StripeObject):
                class Plan(StripeObject):
                    count: Optional[int]
                    """
                    For `fixed_count` installment plans, this is the number of installment payments your customer will make to their credit card.
                    """
                    interval: Optional[Literal["month"]]
                    """
                    For `fixed_count` installment plans, this is the interval between installment payments your customer will make to their credit card. One of `month`.
                    """
                    type: Union[
                        Literal["bonus", "fixed_count", "revolving"], str
                    ]
                    """
                    Type of installment plan, one of `fixed_count`, `revolving`, or `bonus`.
                    """

                plan: Optional[Plan]
                """
                Installment plan selected for the payment.
                """
                _inner_class_types = {"plan": Plan}

            class NetworkToken(StripeObject):
                used: bool
                """
                Indicates if Stripe used a network token, either user provided or Stripe managed when processing the transaction.
                """

            class ThreeDSecure(StripeObject):
                authentication_flow: Optional[
                    Union[Literal["challenge", "frictionless"], str]
                ]
                """
                For authenticated transactions: Indicates how the issuing bank authenticated the customer.
                """
                electronic_commerce_indicator: Optional[
                    Union[
                        Literal["01", "02", "03", "04", "05", "06", "07"], str
                    ]
                ]
                """
                The Electronic Commerce Indicator (ECI). A protocol-level field indicating what degree of authentication was performed.
                """
                exemption_indicator: Optional[
                    Union[Literal["low_risk", "none"], str]
                ]
                """
                The exemption requested via 3DS and accepted by the issuer at authentication time.
                """
                exemption_indicator_applied: Optional[bool]
                """
                Whether Stripe requested the value of `exemption_indicator` in the transaction. This will depend on the outcome of Stripe's internal risk assessment.
                """
                result: Optional[
                    Union[
                        Literal[
                            "attempt_acknowledged",
                            "authenticated",
                            "data_share_only",
                            "exempted",
                            "failed",
                            "not_supported",
                            "processing_error",
                        ],
                        str,
                    ]
                ]
                """
                Indicates the outcome of 3D Secure authentication.
                """
                result_reason: Optional[
                    Union[
                        Literal[
                            "abandoned",
                            "bypassed",
                            "canceled",
                            "card_not_enrolled",
                            "network_not_supported",
                            "protocol_error",
                            "rejected",
                        ],
                        str,
                    ]
                ]
                """
                Additional information about why 3D Secure succeeded or failed, based on the `result`.
                """
                version: Optional[
                    Union[
                        Literal["1.0.2", "2.1.0", "2.2.0", "2.3.0", "2.3.1"],
                        str,
                    ]
                ]
                """
                The version of 3D Secure that was used.
                """

            class Wallet(StripeObject):
                class ApplePay(StripeObject):
                    type: str
                    """
                    Type of the apple_pay transaction, one of `apple_pay` or `apple_pay_later`.
                    """

                class GooglePay(StripeObject):
                    pass

                class Link(StripeObject):
                    funding_source_group: Optional[str]
                    """
                    The [funding source group code](https://docs.stripe.com/payments/link/link-payment-methods) applied to this Link payment at confirmation time.
                    """

                apple_pay: Optional[ApplePay]
                dynamic_last4: Optional[str]
                """
                (For tokenized numbers only.) The last four digits of the device account number.
                """
                google_pay: Optional[GooglePay]
                link: Optional[Link]
                type: str
                """
                The type of the card wallet, one of `apple_pay`, `google_pay`, or `link`. An additional hash is included on the Wallet subhash with a name matching this value. It contains additional information specific to the card wallet type.
                """
                _inner_class_types = {
                    "apple_pay": ApplePay,
                    "google_pay": GooglePay,
                    "link": Link,
                }

            authorization_code: Optional[str]
            """
            The authorization code of the payment.
            """
            brand: Optional[
                Union[
                    Literal[
                        "amex",
                        "cartes_bancaires",
                        "diners",
                        "discover",
                        "eftpos_au",
                        "interac",
                        "jcb",
                        "link",
                        "mastercard",
                        "unionpay",
                        "unknown",
                        "visa",
                    ],
                    str,
                ]
            ]
            """
            Card brand. Can be `amex`, `cartes_bancaires`, `diners`, `discover`, `eftpos_au`, `interac`, `jcb`, `link`, `mastercard`, `unionpay`, `visa` or `unknown`.
            """
            capture_before: Optional[int]
            """
            When using manual capture, a future timestamp at which the charge will be automatically refunded if uncaptured.
            """
            checks: Optional[Checks]
            """
            Check results by Card networks on Card address and CVC at time of payment.
            """
            country: Optional[str]
            """
            Two-letter ISO code representing the country of the card. You could use this attribute to get a sense of the international breakdown of cards you've collected.
            """
            description: Optional[str]
            """
            A high-level description of the type of cards issued in this range.
            """
            exp_month: Optional[int]
            """
            Two-digit number representing the card's expiration month.
            """
            exp_year: Optional[int]
            """
            Four-digit number representing the card's expiration year.
            """
            fingerprint: Optional[str]
            """
            Uniquely identifies this particular card number. You can use this attribute to check whether two customers who've signed up with you are using the same card number, for example. For payment methods that tokenize card information (Apple Pay, Google Pay), the tokenized number might be provided instead of the underlying card number.

            *As of May 1, 2021, card fingerprint in India for Connect changed to allow two fingerprints for the same card---one for India and one for the rest of the world.*
            """
            funding: Optional[
                Union[Literal["credit", "debit", "prepaid", "unknown"], str]
            ]
            """
            Card funding type. Can be `credit`, `debit`, `prepaid`, or `unknown`.
            """
            iin: Optional[str]
            """
            Issuer identification number of the card.
            """
            installments: Optional[Installments]
            """
            Installment details for this payment.
            """
            issuer: Optional[str]
            """
            The name of the card's issuing bank.
            """
            last4: Optional[str]
            """
            The last four digits of the card.
            """
            mcc: Optional[str]
            """
            The merchant category code (MCC) for this payment attempt, as a four-digit string. For example, `5812`.
            """
            moto: Optional[bool]
            """
            True if this payment was marked as MOTO and out of scope for SCA.
            """
            network: Optional[
                Union[
                    Literal[
                        "amex",
                        "cartes_bancaires",
                        "diners",
                        "discover",
                        "eftpos_au",
                        "interac",
                        "jcb",
                        "link",
                        "mastercard",
                        "unionpay",
                        "unknown",
                        "visa",
                    ],
                    str,
                ]
            ]
            """
            Identifies which network this charge was processed on. Can be `amex`, `cartes_bancaires`, `diners`, `discover`, `eftpos_au`, `interac`, `jcb`, `link`, `mastercard`, `unionpay`, `visa`, or `unknown`.
            """
            network_advice_code: Optional[str]
            """
            Advice code from the card network for the failed payment.
            """
            network_decline_code: Optional[str]
            """
            Decline code from the card network for the failed payment.
            """
            network_token: Optional[NetworkToken]
            """
            If this card has network token credentials, this contains the details of the network token credentials.
            """
            network_transaction_id: Optional[str]
            """
            This is used by the financial networks to identify a transaction. Visa calls this the Transaction ID, Mastercard calls this the Trace ID, and American Express calls this the Acquirer Reference Data. This value will be present if it is returned by the financial network in the authorization response, and null otherwise.
            """
            stored_credential_usage: Optional[
                Union[Literal["installment", "recurring", "unscheduled"], str]
            ]
            """
            The transaction type that was passed for an off-session, Merchant-Initiated transaction, one of `recurring`, `unscheduled`, or `installment`.
            """
            three_d_secure: Optional[ThreeDSecure]
            """
            Populated if this transaction used 3D Secure authentication.
            """
            wallet: Optional[Wallet]
            """
            If this Card is part of a card wallet, this contains the details of the card wallet.
            """
            _inner_class_types = {
                "checks": Checks,
                "installments": Installments,
                "network_token": NetworkToken,
                "three_d_secure": ThreeDSecure,
                "wallet": Wallet,
            }

        class CardPresent(StripeObject):
            class Benefits(StripeObject):
                class FrMealVoucher(StripeObject):
                    siret: str
                    """
                    The 14-digit SIRET of the meal voucher acceptor used for this charge.
                    """

                fr_meal_voucher: Optional[FrMealVoucher]
                issuer: Optional[str]
                """
                Issuer of the benefit card utilized on this payment
                """
                _inner_class_types = {"fr_meal_voucher": FrMealVoucher}

            class Fleet(StripeObject):
                class TransactionDatum(StripeObject):
                    prompt: Literal[
                        "additional_fleet_data_1",
                        "additional_fleet_data_2",
                        "driver_id",
                        "employee_number",
                        "entered_data_alphanumeric",
                        "entered_data_numeric",
                        "generic_id",
                        "invoice_number",
                        "odometer",
                        "postal_code",
                        "reefer_hours",
                        "replacement_car",
                        "trailer_number",
                        "trip_number",
                        "unit_number",
                        "vehicle_id",
                        "vehicle_tag",
                        "work_order",
                    ]
                    """
                    The prompt that the Terminal SDK displays to collect this Fleet value.
                    """
                    receipt_behavior: Literal["omit", "print"]
                    """
                    Whether the collected value is printed on the receipt.
                    """
                    value: str
                    """
                    The value collected for this Fleet prompt.
                    """

                transaction_data: List[TransactionDatum]
                """
                Fleet prompts and values collected for this transaction.
                """
                _inner_class_types = {"transaction_data": TransactionDatum}

            class Multicapture(StripeObject):
                status: Literal["available", "unavailable"]
                """
                Indicates whether or not multiple captures are supported.
                """

            class Offline(StripeObject):
                stored_at: Optional[int]
                """
                Time at which the payment was collected while offline
                """
                type: Optional[Literal["deferred"]]
                """
                The method used to process this payment method offline. Only deferred is allowed.
                """

            class Reauthorization(StripeObject):
                status: Union[Literal["available", "unavailable"], str]
                """
                Indicates whether or not the reauthorization feature is supported.
                """

            class Receipt(StripeObject):
                class CardholderMessage(StripeObject):
                    destinations: List[
                        Union[
                            Literal[
                                "cardholder_receipt",
                                "merchant_receipt",
                                "point_of_sale",
                            ],
                            str,
                        ]
                    ]
                    """
                    Where the message must be printed or displayed. An empty list means the message must not be shown.
                    """
                    value: str
                    """
                    The message from the card issuer, such as the remaining balance.
                    """

                account_type: Optional[
                    Union[
                        Literal["checking", "credit", "prepaid", "unknown"],
                        str,
                    ]
                ]
                """
                The type of account being debited or credited
                """
                application_cryptogram: Optional[str]
                """
                The Application Cryptogram, a unique value generated by the card to authenticate the transaction with issuers.
                """
                application_preferred_name: Optional[str]
                """
                The Application Identifier (AID) on the card used to determine which networks are eligible to process the transaction. Referenced from EMV tag 9F12, data encoded on the card's chip.
                """
                authorization_code: Optional[str]
                """
                Identifier for this transaction.
                """
                authorization_response_code: Optional[str]
                """
                EMV tag 8A. A code returned by the card issuer.
                """
                cardholder_message: Optional[CardholderMessage]
                """
                A message from the card issuer to show to the cardholder, and where it must be shown.
                """
                cardholder_verification_method: Optional[str]
                """
                Describes the method used by the cardholder to verify ownership of the card. One of the following: `approval`, `failure`, `none`, `offline_pin`, `offline_pin_and_signature`, `online_pin`, or `signature`.
                """
                dedicated_file_name: Optional[str]
                """
                Similar to the application_preferred_name, identifying the applications (AIDs) available on the card. Referenced from EMV tag 84.
                """
                terminal_verification_results: Optional[str]
                """
                A 5-byte string that records the checks and validations that occur between the card and the terminal. These checks determine how the terminal processes the transaction and what risk tolerance is acceptable. Referenced from EMV Tag 95.
                """
                transaction_status_information: Optional[str]
                """
                An indication of which steps were completed during the card read process. Referenced from EMV Tag 9B.
                """
                _inner_class_types = {"cardholder_message": CardholderMessage}

            class Wallet(StripeObject):
                type: Union[
                    Literal[
                        "apple_pay", "google_pay", "samsung_pay", "unknown"
                    ],
                    str,
                ]
                """
                The type of mobile wallet, one of `apple_pay`, `google_pay`, `samsung_pay`, or `unknown`.
                """

            amount_authorized: Optional[int]
            """
            The authorized amount
            """
            benefits: Optional[Benefits]
            brand: Optional[str]
            """
            Card brand. Can be `amex`, `cartes_bancaires`, `diners`, `discover`, `eftpos_au`, `jcb`, `link`, `mastercard`, `unionpay`, `visa` or `unknown`.
            """
            brand_product: Optional[str]
            """
            The [product code](https://stripe.com/docs/card-product-codes) that identifies the specific program or product associated with a card.
            """
            capture_before: Optional[int]
            """
            When using manual capture, a future timestamp after which the charge will be automatically refunded if uncaptured.
            """
            cardholder_name: Optional[str]
            """
            The cardholder name as read from the card, in [ISO 7813](https://en.wikipedia.org/wiki/ISO/IEC_7813) format. May include alphanumeric characters, special characters and first/last name separator (`/`). In some cases, the cardholder name may not be available depending on how the issuer has configured the card. Cardholder name is typically not available on swipe or contactless payments, such as those made with Apple Pay and Google Pay.
            """
            country: Optional[str]
            """
            Two-letter ISO code representing the country of the card. You could use this attribute to get a sense of the international breakdown of cards you've collected.
            """
            description: Optional[str]
            """
            A high-level description of the type of cards issued in this range. (For internal use only and not typically available in standard API requests.)
            """
            emv_auth_data: Optional[str]
            """
            Authorization response cryptogram.
            """
            exp_month: int
            """
            Two-digit number representing the card's expiration month.
            """
            exp_year: int
            """
            Four-digit number representing the card's expiration year.
            """
            fingerprint: Optional[str]
            """
            Uniquely identifies this particular card number. You can use this attribute to check whether two customers who've signed up with you are using the same card number, for example. For payment methods that tokenize card information (Apple Pay, Google Pay), the tokenized number might be provided instead of the underlying card number.

            *As of May 1, 2021, card fingerprint in India for Connect changed to allow two fingerprints for the same card---one for India and one for the rest of the world.*
            """
            fleet: Optional[Fleet]
            funding: Optional[str]
            """
            Card funding type. Can be `credit`, `debit`, `prepaid`, or `unknown`.
            """
            generated_card: Optional[str]
            """
            ID of a card PaymentMethod generated from the card_present PaymentMethod that may be attached to a Customer for future transactions. Only present if it was possible to generate a card PaymentMethod.
            """
            iin: Optional[str]
            """
            Issuer identification number of the card. (For internal use only and not typically available in standard API requests.)
            """
            incremental_authorization_supported: bool
            """
            Whether this [PaymentIntent](https://docs.stripe.com/api/payment_intents) is eligible for incremental authorizations. Request support using [request_incremental_authorization_support](https://docs.stripe.com/api/payment_intents/create#create_payment_intent-payment_method_options-card_present-request_incremental_authorization_support).
            """
            issuer: Optional[str]
            """
            The name of the card's issuing bank. (For internal use only and not typically available in standard API requests.)
            """
            last4: Optional[str]
            """
            The last four digits of the card.
            """
            location: Optional[str]
            """
            ID of the [location](https://docs.stripe.com/api/terminal/locations) that this transaction's reader is assigned to.
            """
            multicapture: Optional[Multicapture]
            network: Optional[str]
            """
            Identifies which network this charge was processed on. Can be `amex`, `cartes_bancaires`, `diners`, `discover`, `eftpos_au`, `interac`, `jcb`, `link`, `mastercard`, `unionpay`, `visa`, or `unknown`.
            """
            network_transaction_id: Optional[str]
            """
            This is used by the financial networks to identify a transaction. Visa calls this the Transaction ID, Mastercard calls this the Trace ID, and American Express calls this the Acquirer Reference Data. This value will be present if it is returned by the financial network in the authorization response, and null otherwise.
            """
            offline: Optional[Offline]
            """
            Details about payments collected offline.
            """
            overcapture_supported: bool
            """
            Defines whether the authorized amount can be over-captured or not
            """
            preferred_locales: Optional[List[str]]
            """
            The languages that the issuing bank recommends using for localizing any customer-facing text, as read from the card. Referenced from EMV tag 5F2D, data encoded on the card's chip.
            """
            read_method: Optional[
                Union[
                    Literal[
                        "contact_emv",
                        "contactless_emv",
                        "contactless_magstripe_mode",
                        "magnetic_stripe_fallback",
                        "magnetic_stripe_track2",
                    ],
                    str,
                ]
            ]
            """
            How card details were read in this transaction.
            """
            reader: Optional[str]
            """
            ID of the [reader](https://docs.stripe.com/api/terminal/readers) this transaction was made on.
            """
            reauthorization: Optional[Reauthorization]
            """
            Whether the PaymentIntent can be reauthorized or not.
            """
            reauthorize_before: Optional[int]
            """
            The time at which the associated PaymentIntent will transition to a terminal state if it is not reauthorized.
            """
            receipt: Optional[Receipt]
            """
            A collection of fields required to be displayed on receipts. Only required for EMV transactions.
            """
            retrieval_reference_number: Optional[str]
            """
            The retrieval reference number assigned to this transaction.
            """
            wallet: Optional[Wallet]
            _inner_class_types = {
                "benefits": Benefits,
                "fleet": Fleet,
                "multicapture": Multicapture,
                "offline": Offline,
                "reauthorization": Reauthorization,
                "receipt": Receipt,
                "wallet": Wallet,
            }

        class Carecredit(StripeObject):
            pass

        class Cashapp(StripeObject):
            buyer_id: Optional[str]
            """
            A unique and immutable identifier assigned by Cash App to every buyer.
            """
            cashtag: Optional[str]
            """
            A public identifier for buyers using Cash App.
            """
            transaction_id: Optional[str]
            """
            A unique and immutable identifier of payments assigned by Cash App.
            """

        class Crypto(StripeObject):
            amount_received: Optional[int]
            """
            The amount received for the crypto payment.
            """
            amount_requested: Optional[int]
            """
            The amount requested for the crypto payment.
            """
            buyer_address: Optional[str]
            """
            The wallet address of the customer.
            """
            network: Optional[
                Union[
                    Literal[
                        "base",
                        "ethereum",
                        "polygon",
                        "solana",
                        "sui",
                        "tempo",
                        "tron",
                    ],
                    str,
                ]
            ]
            """
            The blockchain network that the transaction was sent on.
            """
            token_currency: Optional[
                Union[
                    Literal[
                        "ousd",
                        "phantom_cash",
                        "usdc",
                        "usdg",
                        "usdp",
                        "usdsui",
                        "usdt",
                    ],
                    str,
                ]
            ]
            """
            The token currency that the transaction was sent with.
            """
            transaction_hash: Optional[str]
            """
            The blockchain transaction hash of the crypto payment.
            """

        class Custom(StripeObject):
            display_name: str
            """
            Display name for the custom (user-defined) payment method type used to make this payment.
            """
            type: Optional[str]
            """
            The custom payment method type associated with this payment.
            """

        class CustomerBalance(StripeObject):
            pass

        class Dbarai(StripeObject):
            pass

        class Eps(StripeObject):
            bank: Optional[
                Union[
                    Literal[
                        "arzte_und_apotheker_bank",
                        "austrian_anadi_bank_ag",
                        "bank_austria",
                        "bankhaus_carl_spangler",
                        "bankhaus_schelhammer_und_schattera_ag",
                        "bawag_psk_ag",
                        "bks_bank_ag",
                        "brull_kallmus_bank_ag",
                        "btv_vier_lander_bank",
                        "capital_bank_grawe_gruppe_ag",
                        "deutsche_bank_ag",
                        "dolomitenbank",
                        "easybank_ag",
                        "erste_bank_und_sparkassen",
                        "hypo_alpeadriabank_international_ag",
                        "hypo_bank_burgenland_aktiengesellschaft",
                        "hypo_noe_lb_fur_niederosterreich_u_wien",
                        "hypo_oberosterreich_salzburg_steiermark",
                        "hypo_tirol_bank_ag",
                        "hypo_vorarlberg_bank_ag",
                        "marchfelder_bank",
                        "oberbank_ag",
                        "raiffeisen_bankengruppe_osterreich",
                        "schoellerbank_ag",
                        "sparda_bank_wien",
                        "volksbank_gruppe",
                        "volkskreditbank_ag",
                        "vr_bank_braunau",
                    ],
                    str,
                ]
            ]
            """
            The customer's bank. Should be one of `arzte_und_apotheker_bank`, `austrian_anadi_bank_ag`, `bank_austria`, `bankhaus_carl_spangler`, `bankhaus_schelhammer_und_schattera_ag`, `bawag_psk_ag`, `bks_bank_ag`, `brull_kallmus_bank_ag`, `btv_vier_lander_bank`, `capital_bank_grawe_gruppe_ag`, `deutsche_bank_ag`, `dolomitenbank`, `easybank_ag`, `erste_bank_und_sparkassen`, `hypo_alpeadriabank_international_ag`, `hypo_noe_lb_fur_niederosterreich_u_wien`, `hypo_oberosterreich_salzburg_steiermark`, `hypo_tirol_bank_ag`, `hypo_vorarlberg_bank_ag`, `hypo_bank_burgenland_aktiengesellschaft`, `marchfelder_bank`, `oberbank_ag`, `raiffeisen_bankengruppe_osterreich`, `schoellerbank_ag`, `sparda_bank_wien`, `volksbank_gruppe`, `volkskreditbank_ag`, or `vr_bank_braunau`
            """
            verified_name: Optional[str]
            """
            Owner's verified full name. Values are verified or provided by EPS directly (if supported) at the time of authorization or settlement. They cannot be set or mutated. EPS rarely provides this information so the attribute is usually empty.
            """

        class Fpx(StripeObject):
            account_holder_type: Optional[
                Union[Literal["company", "individual"], str]
            ]
            """
            Account holder type, if provided. Can be one of `individual` or `company`.
            """
            bank: Union[
                Literal[
                    "affin_bank",
                    "agrobank",
                    "alliance_bank",
                    "ambank",
                    "bank_islam",
                    "bank_muamalat",
                    "bank_of_china",
                    "bank_rakyat",
                    "bnp_paribas",
                    "bsn",
                    "cimb",
                    "citibank",
                    "deutsche_bank",
                    "hong_leong_bank",
                    "hsbc",
                    "kfh",
                    "maybank2e",
                    "maybank2u",
                    "mbsb_bank",
                    "ocbc",
                    "pb_enterprise",
                    "public_bank",
                    "rhb",
                    "standard_chartered",
                    "uob",
                ],
                str,
            ]
            """
            The customer's bank. Can be one of `affin_bank`, `agrobank`, `alliance_bank`, `ambank`, `bank_islam`, `bank_muamalat`, `bnp_paribas`, `bank_rakyat`, `bsn`, `cimb`, `citibank`, `hong_leong_bank`, `hsbc`, `kfh`, `maybank2u`, `ocbc`, `public_bank`, `rhb`, `standard_chartered`, `uob`, `deutsche_bank`, `maybank2e`, `mbsb_bank`, `pb_enterprise`, or `bank_of_china`.
            """
            transaction_id: Optional[str]
            """
            Unique transaction id generated by FPX for every request from the merchant
            """

        class Getflex(StripeObject):
            pass

        class GiftCard(StripeObject):
            class Balance(StripeObject):
                amount: Optional[int]
                """
                The balance amount in the smallest currency unit.
                """
                currency: Optional[str]
                """
                The currency of the balance.
                """

            balance: Optional[Balance]
            """
            The balance of the gift card after the transaction.
            """
            brand: Optional[
                Union[Literal["fiserv_valuelink", "givex", "svs"], str]
            ]
            """
            The brand of the gift card.
            """
            exp_month: Optional[int]
            """
            The expiration month of the gift card.
            """
            exp_year: Optional[int]
            """
            The expiration year of the gift card.
            """
            fingerprint: Optional[str]
            """
            Uniquely identifies this particular gift card number. You can use this attribute to check whether two transactions were made using the same gift card.
            """
            first6: Optional[str]
            """
            The first six digits of the gift card number.
            """
            last4: Optional[str]
            """
            The last four digits of the gift card number.
            """
            location: Optional[str]
            """
            ID of the [location](https://docs.stripe.com/api/terminal/locations) that this transaction's reader is assigned to.
            """
            reader: Optional[str]
            """
            ID of the [reader](https://docs.stripe.com/api/terminal/readers) this transaction was made on.
            """
            transaction_id: Optional[str]
            """
            The transaction ID from the gift card processor.
            """
            _inner_class_types = {"balance": Balance}

        class Giropay(StripeObject):
            bank_code: Optional[str]
            """
            Bank code of bank associated with the bank account.
            """
            bank_name: Optional[str]
            """
            Name of the bank associated with the bank account.
            """
            bic: Optional[str]
            """
            Bank Identifier Code of the bank associated with the bank account.
            """
            verified_name: Optional[str]
            """
            Owner's verified full name. Values are verified or provided by Giropay directly (if supported) at the time of authorization or settlement. They cannot be set or mutated. Giropay rarely provides this information so the attribute is usually empty.
            """

        class Gopay(StripeObject):
            pass

        class Grabpay(StripeObject):
            transaction_id: Optional[str]
            """
            Unique transaction id generated by GrabPay
            """

        class IdBankTransfer(StripeObject):
            account_number: str
            """
            Account number of the bank account to transfer funds to.
            """
            bank: Union[
                Literal["bca", "bni", "bri", "cimb", "mandiri", "permata"], str
            ]
            """
            Bank where the account is located.
            """
            bank_code: Optional[str]
            """
            Local bank code of the bank.
            """
            bank_name: Optional[str]
            """
            Name of the bank associated with the bank account.
            """
            display_name: Optional[str]
            """
            Merchant name and billing details name, for the customer to check for the correct merchant when performing the bank transfer.
            """

        class Ideal(StripeObject):
            bank: Optional[
                Union[
                    Literal[
                        "abn_amro",
                        "adyen",
                        "asn_bank",
                        "bunq",
                        "buut",
                        "finom",
                        "handelsbanken",
                        "ing",
                        "knab",
                        "mollie",
                        "moneyou",
                        "n26",
                        "nn",
                        "rabobank",
                        "regiobank",
                        "revolut",
                        "sns_bank",
                        "triodos_bank",
                        "van_lanschot",
                        "yoursafe",
                    ],
                    str,
                ]
            ]
            """
            The customer's bank. Can be one of `abn_amro`, `adyen`, `asn_bank`, `bunq`, `buut`, `finom`, `handelsbanken`, `ing`, `knab`, `mollie`, `moneyou`, `n26`, `nn`, `rabobank`, `regiobank`, `revolut`, `sns_bank`, `triodos_bank`, `van_lanschot`, or `yoursafe`.
            """
            bic: Optional[
                Union[
                    Literal[
                        "ABNANL2A",
                        "ADYBNL2A",
                        "ASNBNL21",
                        "BITSNL2A",
                        "BUNQNL2A",
                        "BUUTNL2A",
                        "FNOMNL22",
                        "FVLBNL22",
                        "HANDNL2A",
                        "INGBNL2A",
                        "KNABNL2H",
                        "MLLENL2A",
                        "MOYONL21",
                        "NNBANL2G",
                        "NTSBDEB1",
                        "RABONL2U",
                        "RBRBNL21",
                        "REVOIE23",
                        "REVOLT21",
                        "SNSBNL2A",
                        "TRIONL2U",
                    ],
                    str,
                ]
            ]
            """
            The Bank Identifier Code of the customer's bank.
            """
            generated_sepa_debit: Optional[ExpandableField["PaymentMethod"]]
            """
            The ID of the SEPA Direct Debit PaymentMethod which was generated by this Charge.
            """
            generated_sepa_debit_mandate: Optional[ExpandableField["Mandate"]]
            """
            The mandate for the SEPA Direct Debit PaymentMethod which was generated by this Charge.
            """
            iban_last4: Optional[str]
            """
            Last four characters of the IBAN.
            """
            transaction_id: Optional[str]
            """
            Unique transaction ID generated by iDEAL.
            """
            verified_name: Optional[str]
            """
            Owner's verified full name. Values are verified or provided by iDEAL directly (if supported) at the time of authorization or settlement. They cannot be set or mutated.
            """

        class InteracPresent(StripeObject):
            class Receipt(StripeObject):
                account_type: Optional[
                    Union[Literal["checking", "savings", "unknown"], str]
                ]
                """
                The type of account being debited or credited
                """
                application_cryptogram: Optional[str]
                """
                The Application Cryptogram, a unique value generated by the card to authenticate the transaction with issuers.
                """
                application_preferred_name: Optional[str]
                """
                The Application Identifier (AID) on the card used to determine which networks are eligible to process the transaction. Referenced from EMV tag 9F12, data encoded on the card's chip.
                """
                authorization_code: Optional[str]
                """
                Identifier for this transaction.
                """
                authorization_response_code: Optional[str]
                """
                EMV tag 8A. A code returned by the card issuer.
                """
                cardholder_verification_method: Optional[str]
                """
                Describes the method used by the cardholder to verify ownership of the card. One of the following: `approval`, `failure`, `none`, `offline_pin`, `offline_pin_and_signature`, `online_pin`, or `signature`.
                """
                dedicated_file_name: Optional[str]
                """
                Similar to the application_preferred_name, identifying the applications (AIDs) available on the card. Referenced from EMV tag 84.
                """
                terminal_verification_results: Optional[str]
                """
                A 5-byte string that records the checks and validations that occur between the card and the terminal. These checks determine how the terminal processes the transaction and what risk tolerance is acceptable. Referenced from EMV Tag 95.
                """
                transaction_status_information: Optional[str]
                """
                An indication of which steps were completed during the card read process. Referenced from EMV Tag 9B.
                """

            brand: Optional[str]
            """
            Card brand. Can be `interac`, `mastercard` or `visa`.
            """
            cardholder_name: Optional[str]
            """
            The cardholder name as read from the card, in [ISO 7813](https://en.wikipedia.org/wiki/ISO/IEC_7813) format. May include alphanumeric characters, special characters and first/last name separator (`/`). In some cases, the cardholder name may not be available depending on how the issuer has configured the card. Cardholder name is typically not available on swipe or contactless payments, such as those made with Apple Pay and Google Pay.
            """
            country: Optional[str]
            """
            Two-letter ISO code representing the country of the card. You could use this attribute to get a sense of the international breakdown of cards you've collected.
            """
            description: Optional[str]
            """
            A high-level description of the type of cards issued in this range. (For internal use only and not typically available in standard API requests.)
            """
            emv_auth_data: Optional[str]
            """
            Authorization response cryptogram.
            """
            exp_month: int
            """
            Two-digit number representing the card's expiration month.
            """
            exp_year: int
            """
            Four-digit number representing the card's expiration year.
            """
            fingerprint: Optional[str]
            """
            Uniquely identifies this particular card number. You can use this attribute to check whether two customers who've signed up with you are using the same card number, for example. For payment methods that tokenize card information (Apple Pay, Google Pay), the tokenized number might be provided instead of the underlying card number.

            *As of May 1, 2021, card fingerprint in India for Connect changed to allow two fingerprints for the same card---one for India and one for the rest of the world.*
            """
            funding: Optional[str]
            """
            Card funding type. Can be `credit`, `debit`, `prepaid`, or `unknown`.
            """
            generated_card: Optional[str]
            """
            ID of a card PaymentMethod generated from the card_present PaymentMethod that may be attached to a Customer for future transactions. Only present if it was possible to generate a card PaymentMethod.
            """
            iin: Optional[str]
            """
            Issuer identification number of the card. (For internal use only and not typically available in standard API requests.)
            """
            issuer: Optional[str]
            """
            The name of the card's issuing bank. (For internal use only and not typically available in standard API requests.)
            """
            last4: Optional[str]
            """
            The last four digits of the card.
            """
            location: Optional[str]
            """
            ID of the [location](https://docs.stripe.com/api/terminal/locations) that this transaction's reader is assigned to.
            """
            network: Optional[str]
            """
            Identifies which network this charge was processed on. Can be `amex`, `cartes_bancaires`, `diners`, `discover`, `eftpos_au`, `interac`, `jcb`, `link`, `mastercard`, `unionpay`, `visa`, or `unknown`.
            """
            network_transaction_id: Optional[str]
            """
            This is used by the financial networks to identify a transaction. Visa calls this the Transaction ID, Mastercard calls this the Trace ID, and American Express calls this the Acquirer Reference Data. This value will be present if it is returned by the financial network in the authorization response, and null otherwise.
            """
            preferred_locales: Optional[List[str]]
            """
            The languages that the issuing bank recommends using for localizing any customer-facing text, as read from the card. Referenced from EMV tag 5F2D, data encoded on the card's chip.
            """
            read_method: Optional[
                Union[
                    Literal[
                        "contact_emv",
                        "contactless_emv",
                        "contactless_magstripe_mode",
                        "magnetic_stripe_fallback",
                        "magnetic_stripe_track2",
                    ],
                    str,
                ]
            ]
            """
            How card details were read in this transaction.
            """
            reader: Optional[str]
            """
            ID of the [reader](https://docs.stripe.com/api/terminal/readers) this transaction was made on.
            """
            receipt: Optional[Receipt]
            """
            A collection of fields required to be displayed on receipts. Only required for EMV transactions.
            """
            _inner_class_types = {"receipt": Receipt}

        class KakaoPay(StripeObject):
            buyer_id: Optional[str]
            """
            A unique identifier for the buyer as determined by the local payment processor.
            """
            transaction_id: Optional[str]
            """
            The Kakao Pay transaction ID associated with this payment.
            """

        class Klarna(StripeObject):
            class PayerDetails(StripeObject):
                class Address(StripeObject):
                    country: Optional[str]
                    """
                    The payer address country
                    """

                address: Optional[Address]
                """
                The payer's address
                """
                _inner_class_types = {"address": Address}

            location: Optional[str]
            """
            ID of the [location](https://docs.stripe.com/api/terminal/locations) that this transaction's reader is assigned to.
            """
            payer_details: Optional[PayerDetails]
            """
            The payer details for this transaction.
            """
            payment_method_category: Optional[str]
            """
            The Klarna payment method used for this transaction. Can be one of `pay_later`, `pay_now`, `pay_with_financing`, or `pay_in_installments`
            """
            preferred_locale: Optional[str]
            """
            Preferred language of the Klarna authorization page that the customer is redirected to. Can be one of `de-AT`, `en-AT`, `nl-BE`, `fr-BE`, `en-BE`, `de-DE`, `en-DE`, `da-DK`, `en-DK`, `es-ES`, `en-ES`, `fi-FI`, `sv-FI`, `en-FI`, `en-GB`, `en-IE`, `it-IT`, `en-IT`, `nl-NL`, `en-NL`, `nb-NO`, `en-NO`, `sv-SE`, `en-SE`, `en-US`, `es-US`, `fr-FR`, `en-FR`, `cs-CZ`, `en-CZ`, `ro-RO`, `en-RO`, `el-GR`, `en-GR`, `en-AU`, `en-NZ`, `en-CA`, `fr-CA`, `pl-PL`, `en-PL`, `pt-PT`, `en-PT`, `de-CH`, `fr-CH`, `it-CH`, or `en-CH`
            """
            reader: Optional[str]
            """
            ID of the [reader](https://docs.stripe.com/api/terminal/readers) this transaction was made on.
            """
            _inner_class_types = {"payer_details": PayerDetails}

        class Konbini(StripeObject):
            class Store(StripeObject):
                chain: Optional[
                    Union[
                        Literal[
                            "familymart", "lawson", "ministop", "seicomart"
                        ],
                        str,
                    ]
                ]
                """
                The name of the convenience store chain where the payment was completed.
                """

            store: Optional[Store]
            """
            If the payment succeeded, this contains the details of the convenience store where the payment was completed.
            """
            _inner_class_types = {"store": Store}

        class KrCard(StripeObject):
            brand: Optional[
                Union[
                    Literal[
                        "bc",
                        "citi",
                        "hana",
                        "hyundai",
                        "jeju",
                        "jeonbuk",
                        "kakaobank",
                        "kbank",
                        "kdbbank",
                        "kookmin",
                        "kwangju",
                        "lotte",
                        "mg",
                        "nh",
                        "post",
                        "samsung",
                        "savingsbank",
                        "shinhan",
                        "shinhyup",
                        "suhyup",
                        "tossbank",
                        "woori",
                    ],
                    str,
                ]
            ]
            """
            The local credit or debit card brand.
            """
            buyer_id: Optional[str]
            """
            A unique identifier for the buyer as determined by the local payment processor.
            """
            last4: Optional[str]
            """
            The last four digits of the card. This may not be present for American Express cards.
            """
            transaction_id: Optional[str]
            """
            The Korean Card transaction ID associated with this payment.
            """

        class Link(StripeObject):
            class FundingSource(StripeObject):
                class Card(StripeObject):
                    class Checks(StripeObject):
                        address_line1_check: Optional[
                            Union[
                                Literal[
                                    "fail", "pass", "unavailable", "unchecked"
                                ],
                                str,
                            ]
                        ]
                        """
                        If you provide a value for `address.line1`, the check result is one of `pass`, `fail`, `unavailable`, or `unchecked`.
                        """
                        address_postal_code_check: Optional[
                            Union[
                                Literal[
                                    "fail", "pass", "unavailable", "unchecked"
                                ],
                                str,
                            ]
                        ]
                        """
                        If you provide an address postal code, the check result is one of `pass`, `fail`, `unavailable`, or `unchecked`.
                        """
                        cvc_check: Optional[
                            Union[
                                Literal[
                                    "fail", "pass", "unavailable", "unchecked"
                                ],
                                str,
                            ]
                        ]
                        """
                        If you provide a CVC, the check results is one of `pass`, `fail`, `unavailable`, or `unchecked`.
                        """

                    class NetworkToken(StripeObject):
                        used: bool
                        """
                        Indicates if Stripe used a network token, either user provided or Stripe managed when processing the transaction.
                        """

                    class ThreeDSecure(StripeObject):
                        authentication_flow: Optional[
                            Union[Literal["challenge", "frictionless"], str]
                        ]
                        """
                        For authenticated transactions: Indicates how the issuing bank authenticated the customer.
                        """
                        electronic_commerce_indicator: Optional[
                            Union[
                                Literal[
                                    "01", "02", "03", "04", "05", "06", "07"
                                ],
                                str,
                            ]
                        ]
                        """
                        The Electronic Commerce Indicator (ECI). A protocol-level field indicating what degree of authentication was performed.
                        """
                        exemption_indicator: Optional[
                            Union[Literal["low_risk", "none"], str]
                        ]
                        """
                        The exemption requested via 3DS and accepted by the issuer at authentication time.
                        """
                        exemption_indicator_applied: Optional[bool]
                        """
                        Whether Stripe requested the value of `exemption_indicator` in the transaction. This will depend on the outcome of Stripe's internal risk assessment.
                        """
                        result: Optional[
                            Union[
                                Literal[
                                    "attempt_acknowledged",
                                    "authenticated",
                                    "data_share_only",
                                    "exempted",
                                    "failed",
                                    "not_supported",
                                    "processing_error",
                                ],
                                str,
                            ]
                        ]
                        """
                        Indicates the outcome of 3D Secure authentication.
                        """
                        result_reason: Optional[
                            Union[
                                Literal[
                                    "abandoned",
                                    "bypassed",
                                    "canceled",
                                    "card_not_enrolled",
                                    "network_not_supported",
                                    "protocol_error",
                                    "rejected",
                                ],
                                str,
                            ]
                        ]
                        """
                        Additional information about why 3D Secure succeeded or failed, based on the `result`.
                        """
                        version: Optional[
                            Union[
                                Literal[
                                    "1.0.2", "2.1.0", "2.2.0", "2.3.0", "2.3.1"
                                ],
                                str,
                            ]
                        ]
                        """
                        The version of 3D Secure that was used.
                        """

                    authorization_code: Optional[str]
                    """
                    The authorization code of the payment.
                    """
                    brand: Optional[
                        Union[
                            Literal[
                                "amex",
                                "cartes_bancaires",
                                "diners",
                                "discover",
                                "eftpos_au",
                                "interac",
                                "jcb",
                                "link",
                                "mastercard",
                                "unionpay",
                                "unknown",
                                "visa",
                            ],
                            str,
                        ]
                    ]
                    """
                    Card brand. Can be `amex`, `cartes_bancaires`, `diners`, `discover`, `eftpos_au`, `jcb`, `link`, `mastercard`, `unionpay`, `visa` or `unknown`.
                    """
                    checks: Optional[Checks]
                    """
                    Check results by Card networks on Card address and CVC at time of payment.
                    """
                    country: Optional[str]
                    """
                    Two-letter ISO code representing the country of the card. You could use this attribute to get a sense of the international breakdown of cards you've collected.
                    """
                    description: Optional[str]
                    """
                    A high-level description of the type of cards issued in this range.
                    """
                    exp_month: Optional[int]
                    """
                    Two-digit number representing the card's expiration month.
                    """
                    exp_year: Optional[int]
                    """
                    Four-digit number representing the card's expiration year.
                    """
                    fingerprint: Optional[str]
                    """
                    Uniquely identifies this particular card number. You can use this attribute to check whether two customers who've signed up with you are using the same card number, for example. For payment methods that tokenize card information (Apple Pay, Google Pay), the tokenized number might be provided instead of the underlying card number.

                    *As of May 1, 2021, card fingerprint in India for Connect changed to allow two fingerprints for the same card---one for India and one for the rest of the world.*
                    """
                    funding: Optional[
                        Union[
                            Literal["credit", "debit", "prepaid", "unknown"],
                            str,
                        ]
                    ]
                    """
                    Card funding type. Can be `credit`, `debit`, `prepaid`, or `unknown`.
                    """
                    iin: Optional[str]
                    """
                    Issuer identification number of the card.
                    """
                    issuer: Optional[str]
                    """
                    The name of the card's issuing bank.
                    """
                    last4: Optional[str]
                    """
                    The last four digits of the card.
                    """
                    network: Optional[
                        Union[
                            Literal[
                                "amex",
                                "cartes_bancaires",
                                "diners",
                                "discover",
                                "eftpos_au",
                                "interac",
                                "jcb",
                                "link",
                                "mastercard",
                                "unionpay",
                                "unknown",
                                "visa",
                            ],
                            str,
                        ]
                    ]
                    """
                    Identifies which network this charge was processed on. Can be `amex`, `cartes_bancaires`, `diners`, `discover`, `eftpos_au`, `interac`, `jcb`, `link`, `mastercard`, `unionpay`, `visa`, or `unknown`.
                    """
                    network_advice_code: Optional[str]
                    """
                    Advice code from the card network for the failed payment.
                    """
                    network_decline_code: Optional[str]
                    """
                    Decline code from the card network for the failed payment.
                    """
                    network_token: Optional[NetworkToken]
                    """
                    If this card has network token credentials, this contains the details of the network token credentials.
                    """
                    network_transaction_id: Optional[str]
                    """
                    This is used by the financial networks to identify a transaction. Visa calls this the Transaction ID, Mastercard calls this the Trace ID, and American Express calls this the Acquirer Reference Data. This value will be present if it is returned by the financial network in the authorization response, and null otherwise.
                    """
                    three_d_secure: Optional[ThreeDSecure]
                    """
                    Populated if this transaction used 3D Secure authentication.
                    """
                    _inner_class_types = {
                        "checks": Checks,
                        "network_token": NetworkToken,
                        "three_d_secure": ThreeDSecure,
                    }

                card: Optional[Card]
                type: Optional[Union[Literal["card"], str]]
                """
                The type of the underlying funding source.
                """
                _inner_class_types = {"card": Card}

            country: Optional[str]
            """
            Two-letter ISO code representing the funding source country beneath the Link payment. You could use this attribute to get a sense of international fees.
            """
            funding_source_group: Optional[str]
            """
            The [funding source group code](https://docs.stripe.com/payments/link/link-payment-methods) applied to this Link payment at confirmation time.
            """
            funding_sources: Optional[List[FundingSource]]
            """
            The underlying funding sources used to fund the Link payment.
            """
            _inner_class_types = {"funding_sources": FundingSource}

        class MbWay(StripeObject):
            pass

        class Merpay(StripeObject):
            pass

        class Mobilepay(StripeObject):
            class Card(StripeObject):
                brand: Optional[str]
                """
                Brand of the card used in the transaction
                """
                country: Optional[str]
                """
                Two-letter ISO code representing the country of the card
                """
                exp_month: Optional[int]
                """
                Two digit number representing the card's expiration month
                """
                exp_year: Optional[int]
                """
                Two digit number representing the card's expiration year
                """
                last4: Optional[str]
                """
                The last 4 digits of the card
                """

            card: Optional[Card]
            """
            Internal card details
            """
            _inner_class_types = {"card": Card}

        class Momo(StripeObject):
            fingerprint: Optional[str]
            """
            Uniquely identifies this particular MoMo account. You can use this attribute to check whether two MoMo accounts are the same.
            """
            mandate: Optional[str]
            """
            ID of the multi-use Mandate created by, or used to make, this MoMo payment.
            """

        class Multibanco(StripeObject):
            entity: Optional[str]
            """
            Entity number associated with this Multibanco payment.
            """
            reference: Optional[str]
            """
            Reference number associated with this Multibanco payment.
            """

        class NaverPay(StripeObject):
            buyer_id: Optional[str]
            """
            A unique identifier for the buyer as determined by the local payment processor.
            """
            transaction_id: Optional[str]
            """
            The Naver Pay transaction ID associated with this payment.
            """

        class NzBankAccount(StripeObject):
            account_holder_name: Optional[str]
            """
            The name on the bank account. Only present if the account holder name is different from the name of the authorized signatory collected in the PaymentMethod's billing details.
            """
            bank_code: str
            """
            The numeric code for the bank account's bank.
            """
            bank_name: str
            """
            The name of the bank.
            """
            branch_code: str
            """
            The numeric code for the bank account's bank branch.
            """
            expected_debit_date: Optional[str]
            """
            Estimated date to debit the customer's bank account. A date string in YYYY-MM-DD format.
            """
            last4: str
            """
            Last four digits of the bank account number.
            """
            payment_reference: Optional[str]
            """
            The payment reference for this transaction. Your customer's bank can use it to locate the payment.
            """
            suffix: Optional[str]
            """
            The suffix of the bank account number.
            """

        class Oxxo(StripeObject):
            number: Optional[str]
            """
            OXXO reference number
            """

        class P24(StripeObject):
            bank: Optional[
                Union[
                    Literal[
                        "alior_bank",
                        "bank_millennium",
                        "bank_nowy_bfg_sa",
                        "bank_pekao_sa",
                        "banki_spbdzielcze",
                        "blik",
                        "bnp_paribas",
                        "boz",
                        "citi_handlowy",
                        "credit_agricole",
                        "envelobank",
                        "etransfer_pocztowy24",
                        "getin_bank",
                        "ideabank",
                        "ing",
                        "inteligo",
                        "mbank_mtransfer",
                        "nest_przelew",
                        "noble_pay",
                        "pbac_z_ipko",
                        "plus_bank",
                        "santander_przelew24",
                        "tmobile_usbugi_bankowe",
                        "toyota_bank",
                        "velobank",
                        "volkswagen_bank",
                    ],
                    str,
                ]
            ]
            """
            The customer's bank. Can be one of `ing`, `citi_handlowy`, `tmobile_usbugi_bankowe`, `plus_bank`, `etransfer_pocztowy24`, `banki_spbdzielcze`, `bank_nowy_bfg_sa`, `getin_bank`, `velobank`, `blik`, `noble_pay`, `ideabank`, `envelobank`, `santander_przelew24`, `nest_przelew`, `mbank_mtransfer`, `inteligo`, `pbac_z_ipko`, `bnp_paribas`, `credit_agricole`, `toyota_bank`, `bank_pekao_sa`, `volkswagen_bank`, `bank_millennium`, `alior_bank`, or `boz`.
            """
            reference: Optional[str]
            """
            Unique reference for this Przelewy24 payment.
            """
            verified_name: Optional[str]
            """
            Owner's verified full name. Values are verified or provided by Przelewy24 directly (if supported) at the time of authorization or settlement. They cannot be set or mutated. Przelewy24 rarely provides this information so the attribute is usually empty.
            """

        class PayByBank(StripeObject):
            pass

        class Payco(StripeObject):
            buyer_id: Optional[str]
            """
            A unique identifier for the buyer as determined by the local payment processor.
            """
            transaction_id: Optional[str]
            """
            The Payco transaction ID associated with this payment.
            """

        class Paynow(StripeObject):
            location: Optional[str]
            """
            ID of the [location](https://docs.stripe.com/api/terminal/locations) that this transaction's reader is assigned to.
            """
            reader: Optional[str]
            """
            ID of the [reader](https://docs.stripe.com/api/terminal/readers) this transaction was made on.
            """
            reference: Optional[str]
            """
            Reference number associated with this PayNow payment
            """

        class Paypal(StripeObject):
            class SellerProtection(StripeObject):
                dispute_categories: Optional[
                    List[
                        Union[
                            Literal["fraudulent", "product_not_received"], str
                        ]
                    ]
                ]
                """
                An array of conditions that are covered for the transaction, if applicable.
                """
                status: Union[
                    Literal["eligible", "not_eligible", "partially_eligible"],
                    str,
                ]
                """
                Indicates whether the transaction is eligible for PayPal's seller protection.
                """

            class Shipping(StripeObject):
                city: Optional[str]
                """
                City, district, suburb, town, or village.
                """
                country: Optional[str]
                """
                Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
                """
                line1: Optional[str]
                """
                Address line 1, such as the street, PO Box, or company name.
                """
                line2: Optional[str]
                """
                Address line 2, such as the apartment, suite, unit, or building.
                """
                postal_code: Optional[str]
                """
                ZIP or postal code.
                """
                state: Optional[str]
                """
                State, county, province, or region ([ISO 3166-2](https://en.wikipedia.org/wiki/ISO_3166-2)).
                """

            class VerifiedAddress(StripeObject):
                city: Optional[str]
                """
                City, district, suburb, town, or village.
                """
                country: Optional[str]
                """
                Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
                """
                line1: Optional[str]
                """
                Address line 1, such as the street, PO Box, or company name.
                """
                line2: Optional[str]
                """
                Address line 2, such as the apartment, suite, unit, or building.
                """
                postal_code: Optional[str]
                """
                ZIP or postal code.
                """
                state: Optional[str]
                """
                State, county, province, or region ([ISO 3166-2](https://en.wikipedia.org/wiki/ISO_3166-2)).
                """

            country: Optional[str]
            """
            Two-letter ISO code representing the buyer's country. Values are provided by PayPal directly (if supported) at the time of authorization or settlement. They cannot be set or mutated.
            """
            payer_email: Optional[str]
            """
            Owner's email. Values are provided by PayPal directly
            (if supported) at the time of authorization or settlement. They cannot be set or mutated.
            """
            payer_id: Optional[str]
            """
            PayPal account PayerID. This identifier uniquely identifies the PayPal customer.
            """
            payer_name: Optional[str]
            """
            Owner's full name. Values provided by PayPal directly
            (if supported) at the time of authorization or settlement. They cannot be set or mutated.
            """
            seller_protection: Optional[SellerProtection]
            """
            The level of protection offered as defined by PayPal Seller Protection for Merchants, for this transaction.
            """
            shipping: Optional[Shipping]
            """
            The shipping address for the customer, as supplied by the merchant at the point of payment
            execution. This shipping address will not be updated if the merchant updates the shipping
            address on the PaymentIntent after the PaymentIntent was successfully confirmed.
            """
            transaction_id: Optional[str]
            """
            A unique ID generated by PayPal for this transaction.
            """
            verified_address: Optional[VerifiedAddress]
            """
            The shipping address for the customer, as supplied by the merchant at the point of payment
            execution. This shipping address will not be updated if the merchant updates the shipping
            address on the PaymentIntent after the PaymentIntent was successfully confirmed.
            """
            verified_email: Optional[str]
            """
            Owner's verified email. Values are verified or provided by PayPal directly
            (if supported) at the time of authorization or settlement. They cannot be set or mutated.
            """
            verified_name: Optional[str]
            """
            Owner's verified full name. Values are verified or provided by PayPal directly
            (if supported) at the time of authorization or settlement. They cannot be set or mutated.
            """
            _inner_class_types = {
                "seller_protection": SellerProtection,
                "shipping": Shipping,
                "verified_address": VerifiedAddress,
            }

        class Paypay(StripeObject):
            fingerprint: Optional[str]
            """
            Uniquely identifies this particular PayPay account. You can use this attribute to check whether two PayPay accounts are the same.
            """
            mandate: Optional[str]
            """
            ID of the multi-use Mandate created by, or used to make, this PayPay payment.
            """

        class Payto(StripeObject):
            bsb_number: Optional[str]
            """
            Bank-State-Branch number of the bank account.
            """
            last4: Optional[str]
            """
            Last four digits of the bank account number.
            """
            mandate: Optional[str]
            """
            ID of the mandate used to make this payment.
            """
            pay_id: Optional[str]
            """
            The PayID alias for the bank account.
            """

        class Pix(StripeObject):
            bank_transaction_id: Optional[str]
            """
            Unique transaction id generated by BCB
            """
            mandate: Optional[str]
            """
            ID of the multi use Mandate generated by the PaymentIntent or SetupIntent.
            """

        class Promptpay(StripeObject):
            reference: Optional[str]
            """
            Bill reference generated by PromptPay
            """

        class Qris(StripeObject):
            pass

        class RakutenPay(StripeObject):
            pass

        class Rechnung(StripeObject):
            payment_portal_url: Optional[str]
            """
            Payment portal URL.
            """

        class RevolutPay(StripeObject):
            class Funding(StripeObject):
                class Card(StripeObject):
                    brand: Optional[str]
                    """
                    Card brand. Can be `amex`, `cartes_bancaires`, `diners`, `discover`, `eftpos_au`, `jcb`, `link`, `mastercard`, `unionpay`, `visa` or `unknown`.
                    """
                    brand_product: Optional[str]
                    """
                    The [product code](https://stripe.com/docs/card-product-codes) that identifies the specific program or product associated with a card. (For internal use only and not typically available in standard API requests.)
                    """
                    country: Optional[str]
                    """
                    Two-letter ISO code representing the country of the card. You could use this attribute to get a sense of the international breakdown of cards you've collected.
                    """
                    exp_month: Optional[int]
                    """
                    Two-digit number representing the card's expiration month.
                    """
                    exp_year: Optional[int]
                    """
                    Four-digit number representing the card's expiration year.
                    """
                    funding: Optional[str]
                    """
                    Card funding type. Can be `credit`, `debit`, `prepaid`, or `unknown`.
                    """
                    last4: Optional[str]
                    """
                    The last four digits of the card.
                    """

                card: Optional[Card]
                type: Optional[Union[Literal["card"], str]]
                """
                Funding type of the underlying payment method.
                """
                _inner_class_types = {"card": Card}

            funding: Optional[Funding]
            transaction_id: Optional[str]
            """
            The Revolut Pay transaction ID associated with this payment.
            """
            _inner_class_types = {"funding": Funding}

        class SamsungPay(StripeObject):
            buyer_id: Optional[str]
            """
            A unique identifier for the buyer as determined by the local payment processor.
            """
            transaction_id: Optional[str]
            """
            The Samsung Pay transaction ID associated with this payment.
            """

        class Satispay(StripeObject):
            transaction_id: Optional[str]
            """
            The Satispay transaction ID associated with this payment.
            """

        class Scalapay(StripeObject):
            transaction_id: Optional[str]
            """
            The Scalapay transaction ID associated with this payment.
            """

        class SepaCreditTransfer(StripeObject):
            bank_name: Optional[str]
            """
            Name of the bank associated with the bank account.
            """
            bic: Optional[str]
            """
            Bank Identifier Code of the bank associated with the bank account.
            """
            iban: Optional[str]
            """
            IBAN of the bank account to transfer funds to.
            """

        class SepaDebit(StripeObject):
            bank_code: Optional[str]
            """
            Bank code of bank associated with the bank account.
            """
            branch_code: Optional[str]
            """
            Branch code of bank associated with the bank account.
            """
            country: Optional[str]
            """
            Two-letter ISO code representing the country the bank account is located in.
            """
            expected_debit_date: Optional[str]
            """
            Estimated date to debit the customer's bank account. A date string in YYYY-MM-DD format.
            """
            fingerprint: Optional[str]
            """
            Uniquely identifies this particular bank account. You can use this attribute to check whether two bank accounts are the same.
            """
            last4: Optional[str]
            """
            Last four characters of the IBAN.
            """
            mandate: Optional[str]
            """
            Find the ID of the mandate used for this payment under the [payment_method_details.sepa_debit.mandate](https://docs.stripe.com/api/charges/object#charge_object-payment_method_details-sepa_debit-mandate) property on the Charge. Use this mandate ID to [retrieve the Mandate](https://docs.stripe.com/api/mandates/retrieve).
            """
            payment_reference: Optional[str]
            """
            The payment reference for this transaction. Your customer's bank can use it to locate the payment.
            """

        class Sequra(StripeObject):
            transaction_id: Optional[str]
            """
            The SeQura transaction ID associated with this payment.
            """

        class Sezzle(StripeObject):
            pass

        class Shopeepay(StripeObject):
            pass

        class Sofort(StripeObject):
            bank_code: Optional[str]
            """
            Bank code of bank associated with the bank account.
            """
            bank_name: Optional[str]
            """
            Name of the bank associated with the bank account.
            """
            bic: Optional[str]
            """
            Bank Identifier Code of the bank associated with the bank account.
            """
            country: Optional[str]
            """
            Two-letter ISO code representing the country the bank account is located in.
            """
            generated_sepa_debit: Optional[ExpandableField["PaymentMethod"]]
            """
            The ID of the SEPA Direct Debit PaymentMethod which was generated by this Charge.
            """
            generated_sepa_debit_mandate: Optional[ExpandableField["Mandate"]]
            """
            The mandate for the SEPA Direct Debit PaymentMethod which was generated by this Charge.
            """
            iban_last4: Optional[str]
            """
            Last four characters of the IBAN.
            """
            preferred_language: Optional[
                Union[Literal["de", "en", "es", "fr", "it", "nl", "pl"], str]
            ]
            """
            Preferred language of the SOFORT authorization page that the customer is redirected to. Can be one of `de`, `en`, `es`, `fr`, `it`, `nl`, or `pl`
            """
            verified_name: Optional[str]
            """
            Owner's verified full name. Values are verified or provided by SOFORT directly (if supported) at the time of authorization or settlement. They cannot be set or mutated.
            """

        class StripeAccount(StripeObject):
            pass

        class StripeBalance(StripeObject):
            account: Optional[str]
            """
            The connected account ID whose Stripe balance to use as the source of payment
            """

        class Sunbit(StripeObject):
            transaction_id: Optional[str]
            """
            The Sunbit transaction ID associated with this payment.
            """

        class Swish(StripeObject):
            fingerprint: Optional[str]
            """
            Uniquely identifies the payer's Swish account. You can use this attribute to check whether two Swish transactions were paid for by the same payer
            """
            location: Optional[str]
            """
            ID of the [location](https://docs.stripe.com/api/terminal/locations) that this transaction's reader is assigned to.
            """
            payment_reference: Optional[str]
            """
            Payer bank reference number for the payment
            """
            reader: Optional[str]
            """
            ID of the [reader](https://docs.stripe.com/api/terminal/readers) this transaction was made on.
            """
            verified_phone_last4: Optional[str]
            """
            The last four digits of the Swish account phone number
            """

        class Tamara(StripeObject):
            transaction_id: Optional[str]
            """
            The Tamara transaction ID associated with this payment.
            """

        class TossPay(StripeObject):
            buyer_id: Optional[str]
            """
            The buyer identifier provided by NICE for this Toss Pay account, when available.
            """

        class Twint(StripeObject):
            mandate: Optional[str]
            """
            ID of the multi use Mandate generated by the PaymentIntent or SetupIntent.
            """

        class Upi(StripeObject):
            vpa: Optional[str]
            """
            Customer's unique Virtual Payment Address.
            """

        class UsBankAccount(StripeObject):
            account_holder_type: Optional[
                Union[Literal["company", "individual"], str]
            ]
            """
            The type of entity that holds the account. This can be either 'individual' or 'company'.
            """
            account_type: Optional[Union[Literal["checking", "savings"], str]]
            """
            The type of the bank account. This can be either 'checking' or 'savings'.
            """
            bank_name: Optional[str]
            """
            Name of the bank associated with the bank account.
            """
            expected_debit_date: Optional[str]
            """
            Estimated date to debit the customer's bank account. A date string in YYYY-MM-DD format.
            """
            fingerprint: Optional[str]
            """
            Uniquely identifies this particular bank account. You can use this attribute to check whether two bank accounts are the same.
            """
            last4: Optional[str]
            """
            Last four digits of the bank account number.
            """
            mandate: Optional[ExpandableField["Mandate"]]
            """
            ID of the mandate used to make this payment.
            """
            payment_reference: Optional[str]
            """
            The ACH payment reference for this transaction.
            """
            return_code: Optional[str]
            """
            NACHA ACH return code for a failed US bank account payment.
            """
            routing_number: Optional[str]
            """
            The routing number for the bank account.
            """

        class Vipps(StripeObject):
            class Card(StripeObject):
                brand: Optional[str]
                """
                Brand of the card used in the transaction
                """
                country: Optional[str]
                """
                Two-letter ISO code representing the country of the card
                """
                exp_month: Optional[int]
                """
                Two digit number representing the card's expiration month
                """
                exp_year: Optional[int]
                """
                Two digit number representing the card's expiration year
                """
                last4: Optional[str]
                """
                The last 4 digits of the card
                """

            card: Optional[Card]
            """
            Internal card details
            """
            reference: Optional[str]
            """
            The order reference that will be displayed to customers in the Vipps application
            """
            _inner_class_types = {"card": Card}

        class Wechat(StripeObject):
            pass

        class WechatPay(StripeObject):
            fingerprint: Optional[str]
            """
            Uniquely identifies this particular WeChat Pay account. You can use this attribute to check whether two WeChat accounts are the same.
            """
            location: Optional[str]
            """
            ID of the [location](https://docs.stripe.com/api/terminal/locations) that this transaction's reader is assigned to.
            """
            reader: Optional[str]
            """
            ID of the [reader](https://docs.stripe.com/api/terminal/readers) this transaction was made on.
            """
            transaction_id: Optional[str]
            """
            Transaction ID of this particular WeChat Pay transaction.
            """

        class Zip(StripeObject):
            pass

        ach_credit_transfer: Optional[AchCreditTransfer]
        ach_debit: Optional[AchDebit]
        acss_debit: Optional[AcssDebit]
        aeon_pay: Optional[AeonPay]
        affirm: Optional[Affirm]
        afterpay_clearpay: Optional[AfterpayClearpay]
        alipay: Optional[Alipay]
        alma: Optional[Alma]
        amazon_pay: Optional[AmazonPay]
        au_becs_debit: Optional[AuBecsDebit]
        au_pay: Optional[AuPay]
        bacs_debit: Optional[BacsDebit]
        bancontact: Optional[Bancontact]
        billie: Optional[Billie]
        billing_details: Optional[BillingDetails]
        """
        The billing details associated with the method of payment.
        """
        bizum: Optional[Bizum]
        blik: Optional[Blik]
        boleto: Optional[Boleto]
        card: Optional[Card]
        """
        Details of the card used for this payment attempt.
        """
        card_present: Optional[CardPresent]
        carecredit: Optional[Carecredit]
        cashapp: Optional[Cashapp]
        crypto: Optional[Crypto]
        custom: Optional[Custom]
        """
        Custom Payment Methods represent Payment Method types not modeled directly in
        the Stripe API. This resource consists of details about the custom payment method
        used for this payment attempt.
        """
        customer_balance: Optional[CustomerBalance]
        dbarai: Optional[Dbarai]
        eps: Optional[Eps]
        fpx: Optional[Fpx]
        getflex: Optional[Getflex]
        gift_card: Optional[GiftCard]
        giropay: Optional[Giropay]
        gopay: Optional[Gopay]
        grabpay: Optional[Grabpay]
        id_bank_transfer: Optional[IdBankTransfer]
        ideal: Optional[Ideal]
        interac_present: Optional[InteracPresent]
        kakao_pay: Optional[KakaoPay]
        klarna: Optional[Klarna]
        konbini: Optional[Konbini]
        kr_card: Optional[KrCard]
        link: Optional[Link]
        mb_way: Optional[MbWay]
        merpay: Optional[Merpay]
        mobilepay: Optional[Mobilepay]
        momo: Optional[Momo]
        multibanco: Optional[Multibanco]
        naver_pay: Optional[NaverPay]
        nz_bank_account: Optional[NzBankAccount]
        oxxo: Optional[Oxxo]
        p24: Optional[P24]
        pay_by_bank: Optional[PayByBank]
        payco: Optional[Payco]
        payment_method: Optional[str]
        """
        ID of the Stripe PaymentMethod used to make this payment.
        """
        paynow: Optional[Paynow]
        paypal: Optional[Paypal]
        paypay: Optional[Paypay]
        payto: Optional[Payto]
        pix: Optional[Pix]
        promptpay: Optional[Promptpay]
        qris: Optional[Qris]
        rakuten_pay: Optional[RakutenPay]
        rechnung: Optional[Rechnung]
        revolut_pay: Optional[RevolutPay]
        samsung_pay: Optional[SamsungPay]
        satispay: Optional[Satispay]
        scalapay: Optional[Scalapay]
        sepa_credit_transfer: Optional[SepaCreditTransfer]
        sepa_debit: Optional[SepaDebit]
        sequra: Optional[Sequra]
        sezzle: Optional[Sezzle]
        shopeepay: Optional[Shopeepay]
        sofort: Optional[Sofort]
        stripe_account: Optional[StripeAccount]
        stripe_balance: Optional[StripeBalance]
        sunbit: Optional[Sunbit]
        swish: Optional[Swish]
        tamara: Optional[Tamara]
        toss_pay: Optional[TossPay]
        twint: Optional[Twint]
        type: str
        """
        The type of transaction-specific details of the payment method used in the payment. See [PaymentMethod.type](https://docs.stripe.com/api/payment_methods/object#payment_method_object-type) for the full list of possible types.
        An additional hash is included on `payment_method_details` with a name matching this value.
        It contains information specific to the payment method.
        """
        upi: Optional[Upi]
        us_bank_account: Optional[UsBankAccount]
        vipps: Optional[Vipps]
        wechat: Optional[Wechat]
        wechat_pay: Optional[WechatPay]
        zip: Optional[Zip]
        _inner_class_types = {
            "ach_credit_transfer": AchCreditTransfer,
            "ach_debit": AchDebit,
            "acss_debit": AcssDebit,
            "aeon_pay": AeonPay,
            "affirm": Affirm,
            "afterpay_clearpay": AfterpayClearpay,
            "alipay": Alipay,
            "alma": Alma,
            "amazon_pay": AmazonPay,
            "au_becs_debit": AuBecsDebit,
            "au_pay": AuPay,
            "bacs_debit": BacsDebit,
            "bancontact": Bancontact,
            "billie": Billie,
            "billing_details": BillingDetails,
            "bizum": Bizum,
            "blik": Blik,
            "boleto": Boleto,
            "card": Card,
            "card_present": CardPresent,
            "carecredit": Carecredit,
            "cashapp": Cashapp,
            "crypto": Crypto,
            "custom": Custom,
            "customer_balance": CustomerBalance,
            "dbarai": Dbarai,
            "eps": Eps,
            "fpx": Fpx,
            "getflex": Getflex,
            "gift_card": GiftCard,
            "giropay": Giropay,
            "gopay": Gopay,
            "grabpay": Grabpay,
            "id_bank_transfer": IdBankTransfer,
            "ideal": Ideal,
            "interac_present": InteracPresent,
            "kakao_pay": KakaoPay,
            "klarna": Klarna,
            "konbini": Konbini,
            "kr_card": KrCard,
            "link": Link,
            "mb_way": MbWay,
            "merpay": Merpay,
            "mobilepay": Mobilepay,
            "momo": Momo,
            "multibanco": Multibanco,
            "naver_pay": NaverPay,
            "nz_bank_account": NzBankAccount,
            "oxxo": Oxxo,
            "p24": P24,
            "pay_by_bank": PayByBank,
            "payco": Payco,
            "paynow": Paynow,
            "paypal": Paypal,
            "paypay": Paypay,
            "payto": Payto,
            "pix": Pix,
            "promptpay": Promptpay,
            "qris": Qris,
            "rakuten_pay": RakutenPay,
            "rechnung": Rechnung,
            "revolut_pay": RevolutPay,
            "samsung_pay": SamsungPay,
            "satispay": Satispay,
            "scalapay": Scalapay,
            "sepa_credit_transfer": SepaCreditTransfer,
            "sepa_debit": SepaDebit,
            "sequra": Sequra,
            "sezzle": Sezzle,
            "shopeepay": Shopeepay,
            "sofort": Sofort,
            "stripe_account": StripeAccount,
            "stripe_balance": StripeBalance,
            "sunbit": Sunbit,
            "swish": Swish,
            "tamara": Tamara,
            "toss_pay": TossPay,
            "twint": Twint,
            "upi": Upi,
            "us_bank_account": UsBankAccount,
            "vipps": Vipps,
            "wechat": Wechat,
            "wechat_pay": WechatPay,
            "zip": Zip,
        }

    class ProcessorDetails(StripeObject):
        class Custom(StripeObject):
            payment_reference: Optional[str]
            """
            An opaque string for manual reconciliation of this payment, for example a check number or a payment processor ID.
            """

        class FiservValuelink(StripeObject):
            payment_reference: str
            """
            An opaque string for manual reconciliation of this payment, for example a check number or a payment processor ID.
            """

        class Givex(StripeObject):
            payment_reference: str
            """
            An opaque string for manual reconciliation of this payment, for example a check number or a payment processor ID.
            """

        class Stripe(StripeObject):
            derived_balance_transactions: Optional[List[str]]
            """
            Stripe balance transactions associated with this attempt, in no guaranteed order. References can appear at submission or after success. On a PaymentRecord, these references follow the latest attempt.
            """
            derived_transfers: Optional[List[str]]
            """
            Stripe transfers associated with this attempt, in no guaranteed order. On a PaymentRecord, these references follow the latest attempt.
            """

        class Svs(StripeObject):
            payment_reference: str
            """
            An opaque string for manual reconciliation of this payment, for example a check number or a payment processor ID.
            """

        custom: Optional[Custom]
        """
        Custom processors represent payment processors not modeled directly in
        the Stripe API. This resource consists of details about the custom processor
        used for this payment attempt.
        """
        fiserv_valuelink: Optional[FiservValuelink]
        """
        Represents the Fiserv ValueLink gift card processor.
        """
        givex: Optional[Givex]
        """
        Represents the Givex gift card processor.
        """
        stripe: Optional[Stripe]
        """
        Represents the Stripe processor. This resource consists of details specific to Stripe.
        """
        svs: Optional[Svs]
        """
        Represents the SVS gift card processor.
        """
        type: Union[
            Literal["custom", "fiserv_valuelink", "givex", "stripe", "svs"],
            str,
        ]
        """
        The processor used for this payment attempt.
        """
        _inner_class_types = {
            "custom": Custom,
            "fiserv_valuelink": FiservValuelink,
            "givex": Givex,
            "stripe": Stripe,
            "svs": Svs,
        }

    class ShippingDetails(StripeObject):
        class Address(StripeObject):
            city: Optional[str]
            """
            City, district, suburb, town, or village.
            """
            country: Optional[str]
            """
            Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
            """
            line1: Optional[str]
            """
            Address line 1, such as the street, PO Box, or company name.
            """
            line2: Optional[str]
            """
            Address line 2, such as the apartment, suite, unit, or building.
            """
            postal_code: Optional[str]
            """
            ZIP or postal code.
            """
            state: Optional[str]
            """
            State, county, province, or region ([ISO 3166-2](https://en.wikipedia.org/wiki/ISO_3166-2)).
            """

        address: Address
        """
        A representation of a physical address.
        """
        name: Optional[str]
        """
        The shipping recipient's name.
        """
        phone: Optional[str]
        """
        The shipping recipient's phone number.
        """
        _inner_class_types = {"address": Address}

    amount: Amount
    """
    A representation of an amount of money, consisting of an amount and a currency.
    """
    amount_authorized: AmountAuthorized
    """
    A representation of an amount of money, consisting of an amount and a currency.
    """
    amount_canceled: AmountCanceled
    """
    A representation of an amount of money, consisting of an amount and a currency.
    """
    amount_failed: AmountFailed
    """
    A representation of an amount of money, consisting of an amount and a currency.
    """
    amount_guaranteed: AmountGuaranteed
    """
    A representation of an amount of money, consisting of an amount and a currency.
    """
    amount_refunded: AmountRefunded
    """
    A representation of an amount of money, consisting of an amount and a currency.
    """
    amount_requested: AmountRequested
    """
    A representation of an amount of money, consisting of an amount and a currency.
    """
    application: Optional[str]
    """
    ID of the Connect application that created the PaymentAttemptRecord.
    """
    created: int
    """
    Time at which the object was created. Measured in seconds since the Unix epoch.
    """
    customer_details: Optional[CustomerDetails]
    """
    Customer information for this payment.
    """
    customer_presence: Optional[
        Union[Literal["off_session", "on_session"], str]
    ]
    """
    Indicates whether the customer was present in your checkout flow during this payment.
    """
    description: Optional[str]
    """
    An arbitrary string attached to the object. Often useful for displaying to users.
    """
    dispute_details: Optional[DisputeDetails]
    """
    Summary information about disputes associated with this Payment Attempt Record.
    """
    failure_details: Optional[FailureDetails]
    """
    Information about why this payment attempt failed.
    """
    id: str
    """
    Unique identifier for the object.
    """
    livemode: bool
    """
    If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.
    """
    metadata: UntypedStripeObject[str]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an object. This can be useful for storing additional information about the object in a structured format.
    """
    object: Literal["payment_attempt_record"]
    """
    String representing the object's type. Objects of the same type share the same value.
    """
    payment_method_details: Optional[PaymentMethodDetails]
    """
    Information about the Payment Method debited for this payment.
    """
    payment_record: Optional[str]
    """
    ID of the Payment Record this Payment Attempt Record belongs to.
    """
    processor_details: ProcessorDetails
    """
    Processor information associated with this payment.
    """
    reported_by: Union[Literal["self", "stripe"], str]
    """
    Indicates who reported the payment.
    """
    shipping_details: Optional[ShippingDetails]
    """
    Shipping information for this payment.
    """

    @classmethod
    def list(
        cls, **params: Unpack["PaymentAttemptRecordListParams"]
    ) -> ListObject["PaymentAttemptRecord"]:
        """
        List all the Payment Attempt Records attached to the specified Payment Record.
        """
        result = cls._static_request(
            "get",
            cls.class_url(),
            params=params,
        )
        if not isinstance(result, ListObject):
            raise TypeError(
                "Expected list object from API, got %s"
                % (type(result).__name__)
            )

        return result

    @classmethod
    async def list_async(
        cls, **params: Unpack["PaymentAttemptRecordListParams"]
    ) -> ListObject["PaymentAttemptRecord"]:
        """
        List all the Payment Attempt Records attached to the specified Payment Record.
        """
        result = await cls._static_request_async(
            "get",
            cls.class_url(),
            params=params,
        )
        if not isinstance(result, ListObject):
            raise TypeError(
                "Expected list object from API, got %s"
                % (type(result).__name__)
            )

        return result

    @classmethod
    def _cls_report_authenticated(
        cls,
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportAuthenticatedParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was authenticated.
        """
        return cast(
            "PaymentAttemptRecord",
            cls._static_request(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_authenticated".format(
                    payment_attempt_record=sanitize_id(payment_attempt_record)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def report_authenticated(
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportAuthenticatedParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was authenticated.
        """
        ...

    @overload
    def report_authenticated(
        self, **params: Unpack["PaymentAttemptRecordReportAuthenticatedParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was authenticated.
        """
        ...

    @class_method_variant("_cls_report_authenticated")
    def report_authenticated(
        self, **params: Unpack["PaymentAttemptRecordReportAuthenticatedParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was authenticated.
        """
        return cast(
            "PaymentAttemptRecord",
            self._request(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_authenticated".format(
                    payment_attempt_record=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_report_authenticated_async(
        cls,
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportAuthenticatedParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was authenticated.
        """
        return cast(
            "PaymentAttemptRecord",
            await cls._static_request_async(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_authenticated".format(
                    payment_attempt_record=sanitize_id(payment_attempt_record)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def report_authenticated_async(
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportAuthenticatedParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was authenticated.
        """
        ...

    @overload
    async def report_authenticated_async(
        self, **params: Unpack["PaymentAttemptRecordReportAuthenticatedParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was authenticated.
        """
        ...

    @class_method_variant("_cls_report_authenticated_async")
    async def report_authenticated_async(
        self, **params: Unpack["PaymentAttemptRecordReportAuthenticatedParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was authenticated.
        """
        return cast(
            "PaymentAttemptRecord",
            await self._request_async(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_authenticated".format(
                    payment_attempt_record=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def _cls_report_authorized(
        cls,
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportAuthorizedParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was authorized.
        """
        return cast(
            "PaymentAttemptRecord",
            cls._static_request(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_authorized".format(
                    payment_attempt_record=sanitize_id(payment_attempt_record)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def report_authorized(
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportAuthorizedParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was authorized.
        """
        ...

    @overload
    def report_authorized(
        self, **params: Unpack["PaymentAttemptRecordReportAuthorizedParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was authorized.
        """
        ...

    @class_method_variant("_cls_report_authorized")
    def report_authorized(
        self, **params: Unpack["PaymentAttemptRecordReportAuthorizedParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was authorized.
        """
        return cast(
            "PaymentAttemptRecord",
            self._request(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_authorized".format(
                    payment_attempt_record=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_report_authorized_async(
        cls,
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportAuthorizedParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was authorized.
        """
        return cast(
            "PaymentAttemptRecord",
            await cls._static_request_async(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_authorized".format(
                    payment_attempt_record=sanitize_id(payment_attempt_record)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def report_authorized_async(
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportAuthorizedParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was authorized.
        """
        ...

    @overload
    async def report_authorized_async(
        self, **params: Unpack["PaymentAttemptRecordReportAuthorizedParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was authorized.
        """
        ...

    @class_method_variant("_cls_report_authorized_async")
    async def report_authorized_async(
        self, **params: Unpack["PaymentAttemptRecordReportAuthorizedParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was authorized.
        """
        return cast(
            "PaymentAttemptRecord",
            await self._request_async(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_authorized".format(
                    payment_attempt_record=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def _cls_report_canceled(
        cls,
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportCanceledParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was canceled.
        """
        return cast(
            "PaymentAttemptRecord",
            cls._static_request(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_canceled".format(
                    payment_attempt_record=sanitize_id(payment_attempt_record)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def report_canceled(
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportCanceledParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was canceled.
        """
        ...

    @overload
    def report_canceled(
        self, **params: Unpack["PaymentAttemptRecordReportCanceledParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was canceled.
        """
        ...

    @class_method_variant("_cls_report_canceled")
    def report_canceled(
        self, **params: Unpack["PaymentAttemptRecordReportCanceledParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was canceled.
        """
        return cast(
            "PaymentAttemptRecord",
            self._request(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_canceled".format(
                    payment_attempt_record=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_report_canceled_async(
        cls,
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportCanceledParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was canceled.
        """
        return cast(
            "PaymentAttemptRecord",
            await cls._static_request_async(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_canceled".format(
                    payment_attempt_record=sanitize_id(payment_attempt_record)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def report_canceled_async(
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportCanceledParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was canceled.
        """
        ...

    @overload
    async def report_canceled_async(
        self, **params: Unpack["PaymentAttemptRecordReportCanceledParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was canceled.
        """
        ...

    @class_method_variant("_cls_report_canceled_async")
    async def report_canceled_async(
        self, **params: Unpack["PaymentAttemptRecordReportCanceledParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was canceled.
        """
        return cast(
            "PaymentAttemptRecord",
            await self._request_async(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_canceled".format(
                    payment_attempt_record=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def _cls_report_early_fraud_warning(
        cls,
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportEarlyFraudWarningParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record received an early fraud warning.
        """
        return cast(
            "PaymentAttemptRecord",
            cls._static_request(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_early_fraud_warning".format(
                    payment_attempt_record=sanitize_id(payment_attempt_record)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def report_early_fraud_warning(
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportEarlyFraudWarningParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record received an early fraud warning.
        """
        ...

    @overload
    def report_early_fraud_warning(
        self,
        **params: Unpack["PaymentAttemptRecordReportEarlyFraudWarningParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record received an early fraud warning.
        """
        ...

    @class_method_variant("_cls_report_early_fraud_warning")
    def report_early_fraud_warning(
        self,
        **params: Unpack["PaymentAttemptRecordReportEarlyFraudWarningParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record received an early fraud warning.
        """
        return cast(
            "PaymentAttemptRecord",
            self._request(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_early_fraud_warning".format(
                    payment_attempt_record=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_report_early_fraud_warning_async(
        cls,
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportEarlyFraudWarningParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record received an early fraud warning.
        """
        return cast(
            "PaymentAttemptRecord",
            await cls._static_request_async(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_early_fraud_warning".format(
                    payment_attempt_record=sanitize_id(payment_attempt_record)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def report_early_fraud_warning_async(
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportEarlyFraudWarningParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record received an early fraud warning.
        """
        ...

    @overload
    async def report_early_fraud_warning_async(
        self,
        **params: Unpack["PaymentAttemptRecordReportEarlyFraudWarningParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record received an early fraud warning.
        """
        ...

    @class_method_variant("_cls_report_early_fraud_warning_async")
    async def report_early_fraud_warning_async(
        self,
        **params: Unpack["PaymentAttemptRecordReportEarlyFraudWarningParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record received an early fraud warning.
        """
        return cast(
            "PaymentAttemptRecord",
            await self._request_async(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_early_fraud_warning".format(
                    payment_attempt_record=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def _cls_report_failed(
        cls,
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportFailedParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record failed.
        """
        return cast(
            "PaymentAttemptRecord",
            cls._static_request(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_failed".format(
                    payment_attempt_record=sanitize_id(payment_attempt_record)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def report_failed(
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportFailedParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record failed.
        """
        ...

    @overload
    def report_failed(
        self, **params: Unpack["PaymentAttemptRecordReportFailedParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record failed.
        """
        ...

    @class_method_variant("_cls_report_failed")
    def report_failed(
        self, **params: Unpack["PaymentAttemptRecordReportFailedParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record failed.
        """
        return cast(
            "PaymentAttemptRecord",
            self._request(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_failed".format(
                    payment_attempt_record=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_report_failed_async(
        cls,
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportFailedParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record failed.
        """
        return cast(
            "PaymentAttemptRecord",
            await cls._static_request_async(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_failed".format(
                    payment_attempt_record=sanitize_id(payment_attempt_record)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def report_failed_async(
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportFailedParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record failed.
        """
        ...

    @overload
    async def report_failed_async(
        self, **params: Unpack["PaymentAttemptRecordReportFailedParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record failed.
        """
        ...

    @class_method_variant("_cls_report_failed_async")
    async def report_failed_async(
        self, **params: Unpack["PaymentAttemptRecordReportFailedParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record failed.
        """
        return cast(
            "PaymentAttemptRecord",
            await self._request_async(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_failed".format(
                    payment_attempt_record=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def _cls_report_guaranteed(
        cls,
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportGuaranteedParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was guaranteed.
        """
        return cast(
            "PaymentAttemptRecord",
            cls._static_request(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_guaranteed".format(
                    payment_attempt_record=sanitize_id(payment_attempt_record)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def report_guaranteed(
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportGuaranteedParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was guaranteed.
        """
        ...

    @overload
    def report_guaranteed(
        self, **params: Unpack["PaymentAttemptRecordReportGuaranteedParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was guaranteed.
        """
        ...

    @class_method_variant("_cls_report_guaranteed")
    def report_guaranteed(
        self, **params: Unpack["PaymentAttemptRecordReportGuaranteedParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was guaranteed.
        """
        return cast(
            "PaymentAttemptRecord",
            self._request(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_guaranteed".format(
                    payment_attempt_record=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_report_guaranteed_async(
        cls,
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportGuaranteedParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was guaranteed.
        """
        return cast(
            "PaymentAttemptRecord",
            await cls._static_request_async(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_guaranteed".format(
                    payment_attempt_record=sanitize_id(payment_attempt_record)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def report_guaranteed_async(
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportGuaranteedParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was guaranteed.
        """
        ...

    @overload
    async def report_guaranteed_async(
        self, **params: Unpack["PaymentAttemptRecordReportGuaranteedParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was guaranteed.
        """
        ...

    @class_method_variant("_cls_report_guaranteed_async")
    async def report_guaranteed_async(
        self, **params: Unpack["PaymentAttemptRecordReportGuaranteedParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was guaranteed.
        """
        return cast(
            "PaymentAttemptRecord",
            await self._request_async(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_guaranteed".format(
                    payment_attempt_record=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def _cls_report_informational(
        cls,
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportInformationalParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report informational updates on the specified Payment Attempt Record.
        """
        return cast(
            "PaymentAttemptRecord",
            cls._static_request(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_informational".format(
                    payment_attempt_record=sanitize_id(payment_attempt_record)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def report_informational(
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportInformationalParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report informational updates on the specified Payment Attempt Record.
        """
        ...

    @overload
    def report_informational(
        self, **params: Unpack["PaymentAttemptRecordReportInformationalParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report informational updates on the specified Payment Attempt Record.
        """
        ...

    @class_method_variant("_cls_report_informational")
    def report_informational(
        self, **params: Unpack["PaymentAttemptRecordReportInformationalParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report informational updates on the specified Payment Attempt Record.
        """
        return cast(
            "PaymentAttemptRecord",
            self._request(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_informational".format(
                    payment_attempt_record=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_report_informational_async(
        cls,
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportInformationalParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report informational updates on the specified Payment Attempt Record.
        """
        return cast(
            "PaymentAttemptRecord",
            await cls._static_request_async(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_informational".format(
                    payment_attempt_record=sanitize_id(payment_attempt_record)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def report_informational_async(
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportInformationalParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report informational updates on the specified Payment Attempt Record.
        """
        ...

    @overload
    async def report_informational_async(
        self, **params: Unpack["PaymentAttemptRecordReportInformationalParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report informational updates on the specified Payment Attempt Record.
        """
        ...

    @class_method_variant("_cls_report_informational_async")
    async def report_informational_async(
        self, **params: Unpack["PaymentAttemptRecordReportInformationalParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report informational updates on the specified Payment Attempt Record.
        """
        return cast(
            "PaymentAttemptRecord",
            await self._request_async(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_informational".format(
                    payment_attempt_record=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def _cls_report_refund(
        cls,
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportRefundParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was refunded.
        """
        return cast(
            "PaymentAttemptRecord",
            cls._static_request(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_refund".format(
                    payment_attempt_record=sanitize_id(payment_attempt_record)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def report_refund(
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportRefundParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was refunded.
        """
        ...

    @overload
    def report_refund(
        self, **params: Unpack["PaymentAttemptRecordReportRefundParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was refunded.
        """
        ...

    @class_method_variant("_cls_report_refund")
    def report_refund(
        self, **params: Unpack["PaymentAttemptRecordReportRefundParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was refunded.
        """
        return cast(
            "PaymentAttemptRecord",
            self._request(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_refund".format(
                    payment_attempt_record=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_report_refund_async(
        cls,
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportRefundParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was refunded.
        """
        return cast(
            "PaymentAttemptRecord",
            await cls._static_request_async(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_refund".format(
                    payment_attempt_record=sanitize_id(payment_attempt_record)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def report_refund_async(
        payment_attempt_record: str,
        /,
        **params: Unpack["PaymentAttemptRecordReportRefundParams"],
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was refunded.
        """
        ...

    @overload
    async def report_refund_async(
        self, **params: Unpack["PaymentAttemptRecordReportRefundParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was refunded.
        """
        ...

    @class_method_variant("_cls_report_refund_async")
    async def report_refund_async(
        self, **params: Unpack["PaymentAttemptRecordReportRefundParams"]
    ) -> "PaymentAttemptRecord":
        """
        Report that the specified Payment Attempt Record was refunded.
        """
        return cast(
            "PaymentAttemptRecord",
            await self._request_async(
                "post",
                "/v1/payment_attempt_records/{payment_attempt_record}/report_refund".format(
                    payment_attempt_record=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def retrieve(
        cls, id: str, **params: Unpack["PaymentAttemptRecordRetrieveParams"]
    ) -> "PaymentAttemptRecord":
        """
        Retrieves a Payment Attempt Record with the given ID
        """
        instance = cls(id, **params)
        instance.refresh()
        return instance

    @classmethod
    async def retrieve_async(
        cls, id: str, **params: Unpack["PaymentAttemptRecordRetrieveParams"]
    ) -> "PaymentAttemptRecord":
        """
        Retrieves a Payment Attempt Record with the given ID
        """
        instance = cls(id, **params)
        await instance.refresh_async()
        return instance

    _inner_class_types = {
        "amount": Amount,
        "amount_authorized": AmountAuthorized,
        "amount_canceled": AmountCanceled,
        "amount_failed": AmountFailed,
        "amount_guaranteed": AmountGuaranteed,
        "amount_refunded": AmountRefunded,
        "amount_requested": AmountRequested,
        "customer_details": CustomerDetails,
        "dispute_details": DisputeDetails,
        "failure_details": FailureDetails,
        "payment_method_details": PaymentMethodDetails,
        "processor_details": ProcessorDetails,
        "shipping_details": ShippingDetails,
    }

# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._createable_api_resource import CreateableAPIResource
from stripe._expandable_field import ExpandableField
from stripe._stripe_object import StripeObject, UntypedStripeObject
from typing import ClassVar, List, Optional, Union, cast
from typing_extensions import Literal, Unpack, TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._payment_method import PaymentMethod
    from stripe.params.radar._payment_evaluation_create_params import (
        PaymentEvaluationCreateParams,
    )
    from stripe.radar._rule import Rule


class PaymentEvaluation(CreateableAPIResource["PaymentEvaluation"]):
    """
    Payment Evaluations represent the risk lifecycle of an externally processed payment. It includes the Radar risk score from Stripe, payment outcome taken by the merchant or processor, and any post transaction events, such as refunds or disputes. See the [Radar API guide](https://docs.stripe.com/radar/multiprocessor) for integration steps.
    """

    OBJECT_NAME: ClassVar[Literal["radar.payment_evaluation"]] = (
        "radar.payment_evaluation"
    )

    class AdditionalDetails(StripeObject):
        class NameVerification(StripeObject):
            outcome: Literal[
                "fail", "not_provided", "partial_match", "pass", "unavailable"
            ]
            """
            The name verification result.
            """

        name_verification: Optional[NameVerification]
        _inner_class_types = {"name_verification": NameVerification}

    class ClientDeviceMetadataDetails(StripeObject):
        class Data(StripeObject):
            ip: str
            """
            The IP address of the client device.
            """
            pasted_fields: Optional[
                List[
                    Union[Literal["cvc", "exp", "number", "other", "zip"], str]
                ]
            ]
            """
            Pasted fields from the checkout flow.
            """
            referrer: Optional[str]
            """
            The referrer of the client device.
            """
            time_on_page_ms: Optional[int]
            """
            The time on page in milliseconds.
            """
            user_agent: str
            """
            The user agent of the client device.
            """

        data: Optional[Data]
        """
        Direct client device attributes such as IP address and user agent. Use this as an alternative to radar_session when a Radar Session isn't available.
        """
        radar_session: Optional[str]
        """
        ID for the Radar Session associated with the payment evaluation. A [Radar Session](https://docs.stripe.com/radar/radar-session) is a snapshot of the browser metadata and device details that help Radar make more accurate predictions on your payments.
        """
        _inner_class_types = {"data": Data}

    class CustomerDetails(StripeObject):
        customer: Optional[str]
        """
        The ID of the customer associated with the payment evaluation.
        """
        customer_account: Optional[str]
        """
        The ID of the Account representing the customer associated with the payment evaluation.
        """
        email: Optional[str]
        """
        The customer's email address.
        """
        name: Optional[str]
        """
        The customer's full name or business name.
        """
        phone: Optional[str]
        """
        The customer's phone number.
        """

    class Event(StripeObject):
        class DisputeOpened(StripeObject):
            amount: int
            """
            Amount to dispute for this payment. A positive integer representing how much to charge in [the smallest currency unit](https://docs.stripe.com/currencies#zero-decimal) (for example, 100 cents to charge 1.00 USD or 100 to charge 100 Yen, a zero-decimal currency).
            """
            currency: str
            """
            Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
            """
            reason: Union[
                Literal[
                    "account_not_available",
                    "credit_not_processed",
                    "customer_initiated",
                    "duplicate",
                    "fraudulent",
                    "general",
                    "noncompliant",
                    "product_not_received",
                    "product_unacceptable",
                    "subscription_canceled",
                    "unrecognized",
                ],
                str,
            ]
            """
            Reason given by cardholder for dispute.
            """

        class EarlyFraudWarningReceived(StripeObject):
            fraud_type: Union[
                Literal[
                    "made_with_lost_card",
                    "made_with_stolen_card",
                    "other",
                    "unauthorized_use_of_card",
                ],
                str,
            ]
            """
            The type of fraud labeled by the issuer.
            """

        class Refunded(StripeObject):
            amount: int
            """
            Amount refunded for this payment. A positive integer representing how much to charge in [the smallest currency unit](https://docs.stripe.com/currencies#zero-decimal) (for example, 100 cents to charge 1.00 USD or 100 to charge 100 Yen, a zero-decimal currency).
            """
            currency: str
            """
            Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
            """
            reason: Union[
                Literal[
                    "duplicate", "fraudulent", "other", "requested_by_customer"
                ],
                str,
            ]
            """
            Indicates the reason for the refund.
            """

        class UserInterventionRaised(StripeObject):
            class Custom(StripeObject):
                type: str
                """
                Custom type of user intervention raised. The string must use a snake case description for the type of intervention performed.
                """

            custom: Optional[Custom]
            """
            User intervention raised custom event details attached to this payment evaluation
            """
            key: str
            """
            Unique identifier for the user intervention event.
            """
            type: Union[Literal["3ds", "captcha", "custom"], str]
            """
            Type of user intervention raised.
            """
            _inner_class_types = {"custom": Custom}

        class UserInterventionResolved(StripeObject):
            key: str
            """
            Unique ID of this intervention. Use this to provide the result.
            """
            outcome: Optional[
                Union[Literal["abandoned", "failed", "passed"], str]
            ]
            """
            Result of the intervention if it has been completed.
            """

        dispute_opened: Optional[DisputeOpened]
        """
        Dispute opened event details attached to this payment evaluation.
        """
        early_fraud_warning_received: Optional[EarlyFraudWarningReceived]
        """
        Early Fraud Warning Received event details attached to this payment evaluation.
        """
        occurred_at: int
        """
        Timestamp when the event occurred.
        """
        refunded: Optional[Refunded]
        """
        Refunded Event details attached to this payment evaluation.
        """
        type: Union[
            Literal[
                "dispute_opened",
                "early_fraud_warning_received",
                "refunded",
                "user_intervention_raised",
                "user_intervention_resolved",
            ],
            str,
        ]
        """
        Indicates the type of event attached to the payment evaluation.
        """
        user_intervention_raised: Optional[UserInterventionRaised]
        """
        User intervention raised event details attached to this payment evaluation
        """
        user_intervention_resolved: Optional[UserInterventionResolved]
        """
        User Intervention Resolved Event details attached to this payment evaluation
        """
        _inner_class_types = {
            "dispute_opened": DisputeOpened,
            "early_fraud_warning_received": EarlyFraudWarningReceived,
            "refunded": Refunded,
            "user_intervention_raised": UserInterventionRaised,
            "user_intervention_resolved": UserInterventionResolved,
        }

    class Outcome(StripeObject):
        class MerchantBlocked(StripeObject):
            reason: Union[
                Literal[
                    "authentication_required",
                    "blocked_for_fraud",
                    "invalid_payment",
                    "other",
                ],
                str,
            ]
            """
            The reason the payment was blocked by the merchant.
            """

        class Rejected(StripeObject):
            class Card(StripeObject):
                address_line1_check: Union[
                    Literal["fail", "pass", "unavailable", "unchecked"], str
                ]
                """
                Result of the address line 1 check.
                """
                address_postal_code_check: Union[
                    Literal["fail", "pass", "unavailable", "unchecked"], str
                ]
                """
                Indicates whether the cardholder provided a postal code and if it matched the cardholder's billing address.
                """
                cvc_check: Union[
                    Literal["fail", "pass", "unavailable", "unchecked"], str
                ]
                """
                Result of the CVC check.
                """
                reason: Union[
                    Literal[
                        "authentication_failed",
                        "do_not_honor",
                        "expired",
                        "incorrect_cvc",
                        "incorrect_number",
                        "incorrect_postal_code",
                        "insufficient_funds",
                        "invalid_account",
                        "lost_card",
                        "other",
                        "processing_error",
                        "reported_stolen",
                        "try_again_later",
                    ],
                    str,
                ]
                """
                Card issuer's reason for the network decline.
                """

            card: Optional[Card]
            """
            Details of an rejected card outcome attached to this payment evaluation.
            """
            _inner_class_types = {"card": Card}

        class Succeeded(StripeObject):
            class Card(StripeObject):
                address_line1_check: Union[
                    Literal["fail", "pass", "unavailable", "unchecked"], str
                ]
                """
                Result of the address line 1 check.
                """
                address_postal_code_check: Union[
                    Literal["fail", "pass", "unavailable", "unchecked"], str
                ]
                """
                Indicates whether the cardholder provided a postal code and if it matched the cardholder's billing address.
                """
                cvc_check: Union[
                    Literal["fail", "pass", "unavailable", "unchecked"], str
                ]
                """
                Result of the CVC check.
                """

            card: Optional[Card]
            """
            Details of an succeeded card outcome attached to this payment evaluation.
            """
            _inner_class_types = {"card": Card}

        merchant_blocked: Optional[MerchantBlocked]
        """
        Details of a merchant_blocked outcome attached to this payment evaluation.
        """
        payment_intent_id: Optional[str]
        """
        The PaymentIntent ID associated with the payment evaluation.
        """
        rejected: Optional[Rejected]
        """
        Details of an rejected outcome attached to this payment evaluation.
        """
        succeeded: Optional[Succeeded]
        """
        Details of a succeeded outcome attached to this payment evaluation.
        """
        type: Union[
            Literal[
                "failed",
                "merchant_blocked",
                "rejected",
                "rerouted",
                "succeeded",
            ],
            str,
        ]
        """
        Indicates the outcome of the payment evaluation.
        """
        _inner_class_types = {
            "merchant_blocked": MerchantBlocked,
            "rejected": Rejected,
            "succeeded": Succeeded,
        }

    class PaymentDetails(StripeObject):
        class MoneyMovementDetails(StripeObject):
            class Card(StripeObject):
                customer_presence: Optional[
                    Union[Literal["off_session", "on_session"], str]
                ]
                """
                Describes the presence of the customer during the payment.
                """
                payment_type: Optional[
                    Union[
                        Literal[
                            "one_off",
                            "recurring",
                            "setup_one_off",
                            "setup_recurring",
                        ],
                        str,
                    ]
                ]
                """
                Describes the type of payment.
                """

            class SepaDebit(StripeObject):
                creditor_id: Optional[str]
                """
                Creditor identifier used for the intended debit.
                """
                customer_presence: Optional[
                    Union[Literal["off_session", "on_session"], str]
                ]
                """
                Describes the presence of the customer during the payment.
                """
                payment_type: Optional[Literal["one_off", "recurring"]]
                """
                Describes whether this payment is one-off or recurring.
                """

            class UsBankAccount(StripeObject):
                customer_presence: Optional[
                    Union[Literal["off_session", "on_session"], str]
                ]
                """
                Describes the presence of the customer during the payment.
                """
                payment_type: Optional[Literal["one_off", "recurring"]]
                """
                Describes the type of US bank account payment.
                """

            card: Optional[Card]
            """
            Describes card money movement details.
            """
            money_movement_type: Union[
                Literal["card", "sepa_debit", "us_bank_account"], str
            ]
            """
            Describes the type of money movement.
            """
            sepa_debit: Optional[SepaDebit]
            """
            Describes SEPA debit money movement details.
            """
            us_bank_account: Optional[UsBankAccount]
            """
            Describes US bank account money movement details.
            """
            _inner_class_types = {
                "card": Card,
                "sepa_debit": SepaDebit,
                "us_bank_account": UsBankAccount,
            }

        class PaymentMethodDetails(StripeObject):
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
                Address data.
                """
                email: Optional[str]
                """
                Email address.
                """
                name: Optional[str]
                """
                Full name.
                """
                phone: Optional[str]
                """
                Billing phone number (including extension).
                """
                _inner_class_types = {"address": Address}

            class Card(StripeObject):
                exp_month: int
                """
                Two-digit number representing the card's expiration month.
                """
                exp_year: int
                """
                Four-digit number representing the card's expiration year.
                """
                first6: str
                """
                First six digits of the card number.
                """
                last4: str
                """
                Last four digits of the card number.
                """

            class Cashapp(StripeObject):
                buyer_id: str
                """
                A unique and immutable identifier assigned by Cash App to every buyer.
                """
                cashtag: Optional[str]
                """
                A public identifier for buyers using Cash App.
                """

            class Paypal(StripeObject):
                country: Optional[str]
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
                payer_name: Optional[str]
                """
                PayPal account owner's full name.
                """

            billing_details: Optional[BillingDetails]
            """
            Billing information associated with the payment evaluation.
            """
            card: Optional[Card]
            """
            Card details associated with the payment evaluation.
            """
            cashapp: Optional[Cashapp]
            """
            Cash App Pay details associated with the payment evaluation.
            """
            payment_method: ExpandableField["PaymentMethod"]
            """
            The payment method used in this payment evaluation.
            """
            paypal: Optional[Paypal]
            """
            PayPal details associated with the payment evaluation.
            """
            type: Optional[Union[Literal["card", "cashapp", "paypal"], str]]
            """
            Type of the inline payment method details.
            """
            _inner_class_types = {
                "billing_details": BillingDetails,
                "card": Card,
                "cashapp": Cashapp,
                "paypal": Paypal,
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
            Address data.
            """
            name: Optional[str]
            """
            Shipping name.
            """
            phone: Optional[str]
            """
            Shipping phone number.
            """
            _inner_class_types = {"address": Address}

        amount: int
        """
        Amount intended to be collected by this payment. A positive integer representing how much to charge in the [smallest currency unit](https://docs.stripe.com/currencies#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency). The minimum amount is $0.50 US or [equivalent in charge currency](https://docs.stripe.com/currencies#minimum-and-maximum-charge-amounts). The amount value supports up to eight digits (e.g., a value of 99999999 for a USD charge of $999,999.99).
        """
        currency: str
        """
        Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
        """
        description: Optional[str]
        """
        An arbitrary string attached to the object. Often useful for displaying to users.
        """
        money_movement_details: Optional[MoneyMovementDetails]
        """
        Details about the payment's customer presence and type.
        """
        payment_method_details: Optional[PaymentMethodDetails]
        """
        Details about the payment method used for the payment.
        """
        shipping_details: Optional[ShippingDetails]
        """
        Shipping details for the payment evaluation.
        """
        statement_descriptor: Optional[str]
        """
        Payment statement descriptor.
        """
        _inner_class_types = {
            "money_movement_details": MoneyMovementDetails,
            "payment_method_details": PaymentMethodDetails,
            "shipping_details": ShippingDetails,
        }

    class Rules(StripeObject):
        class Dependencies(StripeObject):
            card: Optional[
                List[Union[Literal["checks", "three_d_secure"], str]]
            ]
            """
            Card data to report on the Payment Record.
            """

        dependencies: Optional[Dependencies]
        """
        Data to report on the Payment Record before the rules in `pending` can be evaluated. Not present when there is nothing to report.
        """
        matched: Optional[List[ExpandableField["Rule"]]]
        """
        List of Radar rule tokens that matched during evaluation. Expandable to full rule objects.
        """
        pending: Optional[List[ExpandableField["Rule"]]]
        """
        List of Radar rule tokens that can't be evaluated until the data in `dependencies` is reported. Expandable to full rule objects.
        """
        selected: Optional[ExpandableField["Rule"]]
        """
        The Radar rule token selected as the decisive rule for this evaluation. Expandable to the full rule object.
        """
        status: Optional[
            Union[Literal["complete", "requires_dependencies"], str]
        ]
        """
        Whether rule evaluation is final. If `requires_dependencies`, report the data listed in `dependencies` on the Payment Record, then evaluate the Payment Record again.
        """
        _inner_class_types = {"dependencies": Dependencies}

    class Signals(StripeObject):
        class BankInitiatedReturn(StripeObject):
            evaluated_at: int
            """
            The time when this signal was evaluated.
            """
            risk_level: Union[
                Literal[
                    "elevated",
                    "highest",
                    "low",
                    "normal",
                    "not_assessed",
                    "unknown",
                ],
                str,
            ]
            """
            Risk level of this signal, based on the score.
            """
            score: Optional[float]
            """
            Numeric score for this signal, returned with two decimal places. Possible values for evaluated payments are between 0 and 100, where higher scores indicate a higher likelihood of the signal being true.
            """

        class Bot(StripeObject):
            evaluated_at: int
            """
            The time when this signal was evaluated.
            """
            risk_level: Union[
                Literal[
                    "elevated",
                    "highest",
                    "low",
                    "normal",
                    "not_assessed",
                    "unknown",
                ],
                str,
            ]
            """
            Risk level of this signal, based on the score.
            """
            score: Optional[float]
            """
            Numeric score for this signal, returned with two decimal places. Possible values for evaluated payments are between 0 and 100, where higher scores indicate a higher likelihood of the signal being true.
            """

        class CardTesting(StripeObject):
            evaluated_at: int
            """
            The time when this signal was evaluated.
            """
            risk_level: Union[
                Literal[
                    "elevated",
                    "highest",
                    "low",
                    "normal",
                    "not_assessed",
                    "unknown",
                ],
                str,
            ]
            """
            Risk level of this signal, based on the score.
            """
            score: Optional[float]
            """
            Numeric score for this signal, returned with two decimal places. Possible values for evaluated payments are between 0 and 100, where higher scores indicate a higher likelihood of the signal being true.
            """

        class EarlyFraudWarning(StripeObject):
            evaluated_at: int
            """
            The time when this signal was evaluated.
            """
            risk_level: Union[
                Literal[
                    "elevated",
                    "highest",
                    "low",
                    "normal",
                    "not_assessed",
                    "unknown",
                ],
                str,
            ]
            """
            Risk level of this signal, based on the score.
            """
            score: Optional[float]
            """
            Numeric score for this signal, returned with two decimal places. Possible values for evaluated payments are between 0 and 100, where higher scores indicate a higher likelihood of the signal being true.
            """

        class FraudulentDispute(StripeObject):
            evaluated_at: int
            """
            The time when this signal was evaluated.
            """
            risk_level: Union[
                Literal[
                    "elevated",
                    "highest",
                    "low",
                    "normal",
                    "not_assessed",
                    "unknown",
                ],
                str,
            ]
            """
            Risk level of this signal, based on the score.
            """
            score: Optional[float]
            """
            Numeric score for this signal, returned with two decimal places. Possible values for evaluated payments are between 0 and 100, where higher scores indicate a higher likelihood of the signal being true.
            """

        class FraudulentPayment(StripeObject):
            evaluated_at: int
            """
            The time when this signal was evaluated.
            """
            risk_level: Union[
                Literal[
                    "elevated",
                    "highest",
                    "low",
                    "normal",
                    "not_assessed",
                    "unknown",
                ],
                str,
            ]
            """
            Risk level of this signal, based on the score.
            """
            score: Optional[float]
            """
            Numeric score for this signal, returned with two decimal places. Possible values for evaluated payments are between 0 and 100, where higher scores indicate a higher likelihood of the signal being true.
            """

        bank_initiated_return: Optional[BankInitiatedReturn]
        """
        A payment evaluation signal with evaluated_at, risk_level, and score fields.
        """
        bot: Optional[Bot]
        """
        The likelihood that a bot, agent, or automated process is responsible for this `PaymentEvaluation`.
        """
        card_testing: Optional[CardTesting]
        """
        The likelihood that this `PaymentEvaluation` is part of a card testing attack.
        """
        early_fraud_warning: Optional[EarlyFraudWarning]
        """
        The likelihood that this `PaymentEvaluation` results in an early fraud warning.
        """
        fraudulent_dispute: Optional[FraudulentDispute]
        """
        The likelihood that this `PaymentEvaluation` results in a dispute with reason code `fraudulent`.
        """
        fraudulent_payment: FraudulentPayment
        """
        A payment evaluation signal with evaluated_at, risk_level, and score fields.
        """
        _inner_class_types = {
            "bank_initiated_return": BankInitiatedReturn,
            "bot": Bot,
            "card_testing": CardTesting,
            "early_fraud_warning": EarlyFraudWarning,
            "fraudulent_dispute": FraudulentDispute,
            "fraudulent_payment": FraudulentPayment,
        }

    additional_details: Optional[AdditionalDetails]
    client_device_metadata_details: Optional[ClientDeviceMetadataDetails]
    """
    Client device metadata attached to this payment evaluation.
    """
    created_at: int
    """
    Time at which the object was created. Measured in seconds since the Unix epoch.
    """
    customer_details: Optional[CustomerDetails]
    """
    Customer details attached to this payment evaluation.
    """
    events: Optional[List[Event]]
    """
    Event information associated with the payment evaluation, such as refunds, dispute, early fraud warnings, or user interventions.
    """
    id: str
    """
    Unique identifier for the object.
    """
    livemode: bool
    """
    If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.
    """
    metadata: Optional[UntypedStripeObject[str]]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an object. This can be useful for storing additional information about the object in a structured format.
    """
    object: Literal["radar.payment_evaluation"]
    """
    String representing the object's type. Objects of the same type share the same value.
    """
    outcome: Optional[Outcome]
    """
    Indicates the final outcome for the payment evaluation.
    """
    payment_details: Optional[PaymentDetails]
    """
    Payment details attached to this payment evaluation.
    """
    recommended_action: Union[
        Literal[
            "block",
            "continue",
            "continue_with_manual_review",
            "request_three_d_secure",
            "reroute",
        ],
        str,
    ]
    """
    Recommended action for this payment based on its evaluated signals and rules.
    """
    requested_signals: Optional[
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
    The signals requested for this payment evaluation. Only returned when creating a payment evaluation. Includes the default signal list when `requested_signals` is omitted from the request.
    """
    rules: Optional[Rules]
    """
    Details about Radar Rules associated with the payment evaluation.
    """
    signals: Signals
    """
    Collection of signals for this payment evaluation.
    """

    @classmethod
    def create(
        cls, **params: Unpack["PaymentEvaluationCreateParams"]
    ) -> "PaymentEvaluation":
        """
        Request a Radar API fraud risk score from Stripe for a payment before sending it for external processor authorization.
        """
        return cast(
            "PaymentEvaluation",
            cls._static_request(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    @classmethod
    async def create_async(
        cls, **params: Unpack["PaymentEvaluationCreateParams"]
    ) -> "PaymentEvaluation":
        """
        Request a Radar API fraud risk score from Stripe for a payment before sending it for external processor authorization.
        """
        return cast(
            "PaymentEvaluation",
            await cls._static_request_async(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    _inner_class_types = {
        "additional_details": AdditionalDetails,
        "client_device_metadata_details": ClientDeviceMetadataDetails,
        "customer_details": CustomerDetails,
        "events": Event,
        "outcome": Outcome,
        "payment_details": PaymentDetails,
        "rules": Rules,
        "signals": Signals,
    }

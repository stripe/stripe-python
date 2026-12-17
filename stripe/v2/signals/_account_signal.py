# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from decimal import Decimal
from stripe._stripe_object import StripeObject
from typing import ClassVar, List, Optional, Union
from typing_extensions import Literal


class AccountSignal(StripeObject):
    """
    An automatically evaluated signal on an account. Each Account Signal object corresponds to
    exactly one signal type, indicated by type. Only the type-specific field is populated; other
    type-specific payload fields are null. If an account has multiple signals, Stripe creates
    separate account signal objects. Account signals are available through the API for 180 days after creation.
    """

    OBJECT_NAME: ClassVar[Literal["v2.signals.account_signal"]] = (
        "v2.signals.account_signal"
    )

    class AccountDetails(StripeObject):
        account: Optional[str]
        """
        The v2 account ID of the account.
        """
        customer: Optional[str]
        """
        The v1 customer ID of the account, for users not yet migrated to v2/accounts.
        """

    class AccountTakeover(StripeObject):
        risk_level: Literal["elevated", "highest", "low", "normal", "unknown"]
        """
        Categorical assessment of the account takeover risk.
        """

    class CustomerRisk(StripeObject):
        class AdditionalDetails(StripeObject):
            class Indicator(StripeObject):
                indicator: Literal[
                    "card_testing_on_stripe",
                    "customer_recently_created",
                    "disposable_email_use_on_stripe",
                    "distributed_fraud_on_stripe",
                    "high_distinct_card_count_on_stripe",
                    "high_distinct_email_count_on_stripe",
                    "high_distinct_ip_count_on_stripe",
                    "high_distinct_phone_count_on_stripe",
                    "high_fraudulent_dispute_count_on_stripe",
                    "high_name_verification_failure_count_on_stripe",
                    "high_refund_count_on_stripe",
                    "low_auth_rate_on_stripe",
                    "new_identity_on_stripe",
                    "proxy_ip_usage_on_stripe",
                    "shared_browser_fingerprint_many_customers",
                    "shared_card_many_customers",
                ]
                """
                The name of the customer risk indicator.
                """

            indicators: List[Indicator]
            """
            Indicators providing risk context. Not all indicators directly contribute to the overall risk level.
            """
            _inner_class_types = {"indicators": Indicator}

        additional_details: Optional[AdditionalDetails]
        """
        Supplementary contextual data for the signal, including indicators. Absent when no indicators are available.
        """
        risk_level: Literal["elevated", "highest", "low", "normal", "unknown"]
        """
        Categorical assessment of the customer's risk of fraudulent or abusive activity.
        """
        _inner_class_types = {"additional_details": AdditionalDetails}

    class FraudulentMerchant(StripeObject):
        class AdditionalDetails(StripeObject):
            class Indicator(StripeObject):
                explanation: str
                """
                A brief explanation of how this indicator contributed to the fraudulent merchant probability.
                """
                impact: Literal[
                    "decrease", "neutral", "slight_increase", "strong_increase"
                ]
                """
                The effect this indicator had on the overall risk level.
                """
                indicator: Literal[
                    "bank_account",
                    "business_information_and_account_activity",
                    "disputes",
                    "failures",
                    "geolocation",
                    "other",
                    "other_related_accounts",
                    "other_transaction_activity",
                    "owner_email",
                ]
                """
                The name of the specific indicator used in the risk assessment.
                """

            indicators: List[Indicator]
            """
            Array of objects representing individual factors that contributed to the calculated probability. Absent when risk level is unknown,
            or when the user is not on a product tier that includes indicators.
            """
            _inner_class_types = {"indicators": Indicator}

        additional_details: Optional[AdditionalDetails]
        """
        Supplementary contextual data for the signal, including indicators.
        """
        probability: Optional[Decimal]
        """
        The probability of the merchant being fraudulent. Can be between 0.00 and 100.00. Absent when risk level is unknown,
        or when the user is not on a product tier that includes numeric scores.
        """
        risk_level: Literal["elevated", "highest", "low", "normal", "unknown"]
        """
        Categorical assessment of the fraudulent merchant risk based on probability.
        """
        _inner_class_types = {"additional_details": AdditionalDetails}
        _field_encodings = {"probability": "decimal_string"}

    class FraudulentWebsite(StripeObject):
        class AdditionalDetails(StripeObject):
            explanation: str
            """
            Human-readable explanation of the fraudulent website evaluation.
            """

        additional_details: Optional[AdditionalDetails]
        """
        Additional information about the fraudulent website evaluation, when available.
        """
        risk_level: Literal["elevated", "highest", "low", "normal", "unknown"]
        """
        Categorical assessment of the fraudulent website risk.
        """
        _inner_class_types = {"additional_details": AdditionalDetails}

    class MerchantDelinquency(StripeObject):
        class AdditionalDetails(StripeObject):
            class Indicator(StripeObject):
                explanation: str
                """
                A brief explanation of how this indicator contributed to the delinquency probability.
                """
                impact: Literal[
                    "decrease", "neutral", "slight_increase", "strong_increase"
                ]
                """
                The effect this indicator had on the overall risk level.
                """
                indicator: Literal[
                    "account_balance",
                    "aov",
                    "charge_concentration",
                    "disputes",
                    "dispute_window",
                    "exposure",
                    "firmographic",
                    "lifetime_metrics",
                    "other",
                    "payment_processing",
                    "payment_volume",
                    "payouts",
                    "refunds",
                    "related_accounts",
                    "tenure",
                    "transfers",
                ]
                """
                The name of the specific indicator used in the risk assessment.
                """

            indicators: List[Indicator]
            """
            Array of objects representing individual factors that contributed to the calculated probability of delinquency. Absent when risk level is unknown,
            or when the user is not on a product tier that includes indicators.
            """
            _inner_class_types = {"indicators": Indicator}

        additional_details: Optional[AdditionalDetails]
        """
        Supplementary contextual data for the signal, including indicators.
        """
        probability: Optional[Decimal]
        """
        The probability of delinquency. Can be between 0.00 and 100.00. Absent when risk level is unknown,
        or when the user is not on a product tier that includes numeric scores.
        """
        risk_level: Literal["elevated", "highest", "low", "normal", "unknown"]
        """
        Categorical assessment of the delinquency risk based on probability.
        """
        _inner_class_types = {"additional_details": AdditionalDetails}
        _field_encodings = {"probability": "decimal_string"}

    class PaymentDelinquencyExposure(StripeObject):
        class AdditionalDetails(StripeObject):
            class GrossExposureAmount(StripeObject):
                currency: str
                """
                ISO 4217 currency code.
                """
                value: int
                """
                Amount in minor units for the given currency.
                """
                _field_encodings = {"value": "int64_string"}

            gross_exposure_amount: Optional[GrossExposureAmount]
            """
            Total payments still exposed to dispute or refund risk in the event of delinquency.
            """
            loss_given_default_in_percentages: Optional[int]
            """
            Percentage of Gross Exposure expected to be disputed or refunded and materialize as a loss in the event of delinquency.
            """
            predicted_dispute_window_in_days: Optional[int]
            """
            Predicted window size in days until dispute is raised.
            """
            _inner_class_types = {"gross_exposure_amount": GrossExposureAmount}

        class ExposureAmount(StripeObject):
            currency: str
            """
            ISO 4217 currency code.
            """
            value: int
            """
            Amount in minor units for the given currency.
            """
            _field_encodings = {"value": "int64_string"}

        additional_details: AdditionalDetails
        """
        Additional details about the exposure assessment.
        """
        exposure_amount: ExposureAmount
        """
        The exposure amount if this account becomes delinquent.
        """
        _inner_class_types = {
            "additional_details": AdditionalDetails,
            "exposure_amount": ExposureAmount,
        }

    class UserAccountSharing(StripeObject):
        risk_level: Literal["elevated", "highest", "low", "normal", "unknown"]
        """
        Categorical assessment of the account-sharing risk.
        """
        score: Optional[Decimal]
        """
        The specific risk score for the account, between 0.00 and 100.00. Absent when risk level is
        not_assessed or unknown, or when the user is not on a product tier that includes numeric scores.
        """
        _field_encodings = {"score": "decimal_string"}

    class UserAffinity(StripeObject):
        level: Union[
            Literal["standard", "strong", "unknown", "very_strong"], str
        ]
        """
        Categorical assessment of the user affinity.
        """
        score: Optional[Decimal]
        """
        The specific affinity score for the user, between 0.00 and 100.00. Absent when level is unknown.
        """
        _field_encodings = {"score": "decimal_string"}

    class UserBuyerClassification(StripeObject):
        buyer_type: Union[Literal["business", "unknown"], str]
        """
        Predicted type of buyer behind the user.
        """
        buyer_type_score: Optional[Decimal]
        """
        The score for the predicted buyer type, between 0.00 and 100.00. Absent when buyer_type is unknown.
        """
        _field_encodings = {"buyer_type_score": "decimal_string"}

    class UserMultiAccounting(StripeObject):
        risk_level: Literal["elevated", "highest", "low", "normal", "unknown"]
        """
        Categorical assessment of the multi-accounting risk.
        """
        score: Optional[Decimal]
        """
        The specific risk score for the account, between 0.00 and 100.00. Absent when risk level is
        not_assessed or unknown, or when the user is not on a product tier that includes numeric scores.
        """
        _field_encodings = {"score": "decimal_string"}

    account_details: Optional[AccountDetails]
    """
    The account or customer this signal is associated with.
    """
    account_evaluation: Optional[str]
    """
    The account evaluation that produced this signal, if applicable.
    """
    account_takeover: Optional[AccountTakeover]
    """
    Data for the account takeover signal. Present only when type is account_takeover.
    """
    created: str
    """
    Timestamp at which the signal was created.
    """
    customer_risk: Optional[CustomerRisk]
    """
    Data for the customer risk signal. Present only when type is customer_risk.
    """
    fraudulent_merchant: Optional[FraudulentMerchant]
    """
    Data for the fraudulent merchant signal. Present only when type is fraudulent_merchant.
    """
    fraudulent_website: Optional[FraudulentWebsite]
    """
    Data for the fraudulent website signal. Present only when type is fraudulent_website.
    """
    id: str
    """
    Unique identifier for the account signal.
    """
    livemode: bool
    """
    Has the value `true` if the object exists in live mode or the value `false` if the object exists in test mode.
    """
    merchant_delinquency: Optional[MerchantDelinquency]
    """
    Data for the merchant delinquency signal. Present only when type is merchant_delinquency.
    """
    object: Literal["v2.signals.account_signal"]
    """
    String representing the object's type. Objects of the same type share the same value of the object field.
    """
    payment_delinquency_exposure: Optional[PaymentDelinquencyExposure]
    """
    Data for the payment delinquency exposure signal. Present only when type is payment_delinquency_exposure.
    """
    type: Union[
        Literal[
            "account_takeover",
            "customer_risk",
            "fraudulent_merchant",
            "fraudulent_website",
            "merchant_delinquency",
            "payment_delinquency_exposure",
            "user_account_sharing",
            "user_affinity",
            "user_buyer_classification",
            "user_multi_accounting",
        ],
        str,
    ]
    """
    The type of signal.
    """
    user_account_sharing: Optional[UserAccountSharing]
    """
    Data for the user account-sharing signal. Present only when type is user_account_sharing.
    """
    user_affinity: Optional[UserAffinity]
    """
    Data for the user affinity signal. Present only when type is user_affinity.
    """
    user_buyer_classification: Optional[UserBuyerClassification]
    """
    Data for the user buyer classification signal. Present only when type is user_buyer_classification.
    """
    user_multi_accounting: Optional[UserMultiAccounting]
    """
    Data for the user multi-accounting signal. Present only when type is user_multi_accounting.
    """
    _inner_class_types = {
        "account_details": AccountDetails,
        "account_takeover": AccountTakeover,
        "customer_risk": CustomerRisk,
        "fraudulent_merchant": FraudulentMerchant,
        "fraudulent_website": FraudulentWebsite,
        "merchant_delinquency": MerchantDelinquency,
        "payment_delinquency_exposure": PaymentDelinquencyExposure,
        "user_account_sharing": UserAccountSharing,
        "user_affinity": UserAffinity,
        "user_buyer_classification": UserBuyerClassification,
        "user_multi_accounting": UserMultiAccounting,
    }

# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from decimal import Decimal
from stripe._stripe_object import StripeObject, UntypedStripeObject
from stripe.v2._amount import Amount
from typing import ClassVar, List, Optional, Union
from typing_extensions import Literal


class FinancialAccount(StripeObject):
    """
    A FinancialAccount represents a balance and can be the source or destination of money movement.
    """

    OBJECT_NAME: ClassVar[Literal["v2.money_management.financial_account"]] = (
        "v2.money_management.financial_account"
    )

    class AccruedFees(StripeObject):
        currencies: List[str]
        """
        The currencies enabled for fee accrual on this FinancialAccount.
        """
        direction: Literal["payable", "receivable"]
        """
        Direction of fee accrual for this FinancialAccount.
        """

    class Balance(StripeObject):
        available: UntypedStripeObject[Amount]
        """
        Balance available for money movement.
        """
        inbound_pending: UntypedStripeObject[Amount]
        """
        Balance of inbound funds that aren't yet available for money movement and will later move to the `available` balance.
        """
        outbound_pending: UntypedStripeObject[Amount]
        """
        Balance of funds being used for pending outbound money movements.
        """

    class Credit(StripeObject):
        class FundedBy(StripeObject):
            class Platform(StripeObject):
                financial_account: str
                """
                The platform FinancialAccount used to fund this credit FinancialAccount.
                """

            platform: Platform
            """
            Details for platform-funded credit FinancialAccounts.
            """
            type: Union[Literal["platform", "stripe"], str]
            """
            The type of funding source for this credit FinancialAccount.
            """
            _inner_class_types = {"platform": Platform}

        funded_by: Optional[FundedBy]
        """
        Details about how this credit FinancialAccount is funded.
        """
        supported_currencies: List[str]
        """
        The currencies supported by this credit FinancialAccount.
        """
        _inner_class_types = {"funded_by": FundedBy}

    class FlowSettings(StripeObject):
        class ReceivedDebits(StripeObject):
            class Ach(StripeObject):
                enabled: bool
                """
                Whether ACH received debits are enabled. Defaults to true.
                """
                mandate_behavior: Literal["optional", "required"]
                """
                Whether ACH debits need a matching active SpendingMandate.
                If `required`, every non-micro deposit ACH debit without an active SpendingMandate is rejected.
                If `optional`, ACH debits are allowed with or without one. Defaults to `optional`.
                """
                transaction_limit: Optional[Amount]
                """
                Account-level per-debit limit. Set to null to clear the limit.
                """

            ach: Optional[Ach]
            """
            Settings for ACH received debits.
            """
            _inner_class_types = {"ach": Ach}

        received_debits: Optional[ReceivedDebits]
        """
        Settings for received debit flows.
        """
        _inner_class_types = {"received_debits": ReceivedDebits}

    class MultiprocessorSettlement(StripeObject):
        settlement_currencies: List[str]
        """
        Settlement currencies enabled for this FinancialAccount.
        """

    class Other(StripeObject):
        type: str
        """
        The FinancialAccount's actual type, represented as a string.
        Upgrade your API version to see this value in `financial_account.type`.
        """

    class Payments(StripeObject):
        class BalanceByFundsType(StripeObject):
            class PaymentProcessing(StripeObject):
                available: UntypedStripeObject[Amount]
                """
                Balance available for money movement.
                """
                inbound_pending: UntypedStripeObject[Amount]
                """
                Balance of inbound funds that aren't yet available for money movement and will later move to the `available` balance.
                """
                outbound_pending: UntypedStripeObject[Amount]
                """
                Balance of funds being used for pending outbound money movements.
                """

            class StoredValue(StripeObject):
                available: UntypedStripeObject[Amount]
                """
                Balance available for money movement.
                """
                inbound_pending: UntypedStripeObject[Amount]
                """
                Balance of inbound funds that aren't yet available for money movement and will later move to the `available` balance.
                """
                outbound_pending: UntypedStripeObject[Amount]
                """
                Balance of funds being used for pending outbound money movements.
                """

            payment_processing: PaymentProcessing
            """
            Payment processing funds are those that are received for goods or services and may only be used for payouts to self. These funds may be converted to stored value funds.
            """
            stored_value: StoredValue
            """
            Stored value funds may be used for either payouts to self or payments to others.
            """
            _inner_class_types = {
                "payment_processing": PaymentProcessing,
                "stored_value": StoredValue,
            }

        class StartingBalance(StripeObject):
            at: str
            """
            When the balance was projected.
            """
            available: UntypedStripeObject[Amount]
            """
            The available balance at the time when the balance was projected.
            """

        balance_by_funds_type: Optional[BalanceByFundsType]
        """
        The balance of the `payments` FinancialAccount is a mix of payment processing and stored value funds, and this field
        describes the breakdown between the two. The sum will match the balance of the FinancialAccount.
        """
        default_currency: str
        """
        The currency that non-settlement currency payments will be converted to.
        """
        settlement_currencies: List[str]
        """
        Settlement currencies enabled for this FinancialAccount. Payments in other currencies will be automatically converted to `default_currency`.
        """
        starting_balance: Optional[StartingBalance]
        """
        Describes the available balance when it was projected.
        """
        _inner_class_types = {
            "balance_by_funds_type": BalanceByFundsType,
            "starting_balance": StartingBalance,
        }

    class Savings(StripeObject):
        class Interest(StripeObject):
            class Rate(StripeObject):
                percentage: Decimal
                """
                Current variable rate, e.g. "3.00".
                """
                period: Union[Literal["annual"], str]
                """
                The period over which interest accrues.
                """
                _field_encodings = {"percentage": "decimal_string"}

            rate: Rate
            """
            The interest rate applied to this savings FinancialAccount.
            """
            _inner_class_types = {"rate": Rate}

        holds_currencies: List[str]
        """
        The currencies that this savings FinancialAccount can hold.
        """
        interest: Optional[Interest]
        """
        Interest details for this savings FinancialAccount. Populated by the server.
        """
        _inner_class_types = {"interest": Interest}

    class StatusDetails(StripeObject):
        class Closed(StripeObject):
            class ForwardingSettings(StripeObject):
                payment_method: Optional[str]
                """
                ID of the FinancialAccount that supplies funds to cover negative balances
                during or after this FinancialAccount's closure.
                """
                payout_method: Optional[str]
                """
                ID of the FinancialAccount that receives funds forwarded from this FinancialAccount when it closes.
                """
                skip_exportable_balances: Optional[bool]
                """
                Whether to skip forwarding exportable self-custodied wallet balances. Defaults to false. This does not skip non-exportable or fiat balances, inbound-pending checks, or negative-balance requirements.
                """

            forwarding_settings: Optional[ForwardingSettings]
            """
            When configured, the forwarding settings for the closed FinancialAccount.
            """
            reason: Literal["account_closed", "closed_by_platform", "other"]
            """
            Closed Enum. The reason the FinancialAccount was closed.
            """
            _inner_class_types = {"forwarding_settings": ForwardingSettings}

        closed: Optional[Closed]
        """
        Details about the FinancialAccount's closure. Only populated when `status` is `closed`.
        """
        _inner_class_types = {"closed": Closed}

    class Storage(StripeObject):
        class Crypto(StripeObject):
            currency_networks: UntypedStripeObject[
                Union[Literal["tempo"], str]
            ]
            """
            The blockchain network configured for each crypto currency. Keys are lowercase currency codes and must identify crypto currencies also present in `holds_currencies`.
            """
            custody_model: Literal["self", "stripe"]
            """
            Describes who controls the private keys for the crypto storage.
            """

        class DepositInsuranceEligibility(StripeObject):
            bank_name: Union[Literal["fifth_third"], str]
            """
            The bank where funds are stored.
            """
            currencies: List[str]
            """
            Currencies eligible for deposit insurance at this bank under this scheme.
            """
            type: Union[Literal["fdic", "fdic_passthrough"], str]
            """
            The deposit insurance scheme.
            """

        crypto: Optional[Crypto]
        """
        Crypto-specific storage configuration. Only populated when `storage.crypto` is passed in the `include` parameter and the FinancialAccount stores crypto assets. Fiat currencies remain configured only through `holds_currencies`.
        """
        deposit_insurance_eligibility: Optional[
            List[DepositInsuranceEligibility]
        ]
        """
        Array of eligibility objects, segmented by bank name and deposit insurance scheme.
        """
        funds_holding_structure: Optional[
            Union[Literal["demand_deposit_account", "for_benefit_of"], str]
        ]
        """
        How funds in this FinancialAccount are held. Defaults to `for_benefit_of` if not specified.
        """
        funds_usage_type: Optional[Union[Literal["business", "consumer"], str]]
        """
        The usage type for funds in this FinancialAccount. Can be used to specify that the funds are for Consumer activity.
        """
        holds_currencies: List[str]
        """
        The currencies that this FinancialAccount can hold.
        """
        _inner_class_types = {
            "crypto": Crypto,
            "deposit_insurance_eligibility": DepositInsuranceEligibility,
        }

    accrued_fees: Optional[AccruedFees]
    """
    If this is a `accrued_fees` FinancialAccount, this hash include details specific to `accrued_fees` FinancialAccount.
    """
    balance: Balance
    """
    The FinancialAccount's balance, split into `available`, `inbound_pending`, and `outbound_pending` balances.
    Each balance is a hash keyed by lowercase currency codes, with an amount for each currency.
    """
    country: str
    """
    Open Enum. The country where the LegalEntity associated with the FinancialAccount is based, represented as a two-letter country code.
    """
    created: str
    """
    Time at which the object was created. Represented as an RFC 3339 timestamp in UTC with millisecond precision, for example `2022-09-18T13:22:18.123Z`.
    """
    credit: Optional[Credit]
    """
    If this is a `credit` FinancialAccount, this hash includes details specific to `credit` FinancialAccounts.
    """
    display_name: Optional[str]
    """
    A descriptive name for the FinancialAccount, up to 50 characters long. This name appears in the Stripe Dashboard and embedded components.
    """
    flow_settings: Optional[FlowSettings]
    """
    Settings that control behavior for money movement flows.
    """
    id: str
    """
    Unique identifier for the object.
    """
    livemode: bool
    """
    Has the value `true` if the object exists in live mode or the value `false` if the object exists in test mode.
    """
    metadata: Optional[UntypedStripeObject[str]]
    """
    Set of key-value pairs that you can attach to an object. This can be useful for storing additional information
    about the object in a structured format.
    """
    multiprocessor_settlement: Optional[MultiprocessorSettlement]
    """
    If this is a `multiprocessor_settlement` FinancialAccount, this hash includes details specific to `multiprocessor_settlement` FinancialAccounts.
    """
    object: Literal["v2.money_management.financial_account"]
    """
    String representing the object's type. Objects of the same type share the same value of the object field.
    """
    other: Optional[Other]
    """
    If the FinancialAccount's `type` is `other`, this hash identifies its actual type.
    Upgrade your API version to see that type in `type`.
    """
    payments: Optional[Payments]
    """
    If this is a `payments` FinancialAccount, this hash include details specific to `payments` FinancialAccount.
    """
    savings: Optional[Savings]
    """
    If this is a `savings` FinancialAccount, this hash includes details specific to `savings` FinancialAccounts.
    """
    status: Literal["closed", "open", "pending"]
    """
    Closed Enum. An enum representing the status of the FinancialAccount. This indicates whether or not the FinancialAccount can be used for any money movement flows.
    """
    status_details: Optional[StatusDetails]
    """
    Additional details related to the status of the FinancialAccount.
    """
    storage: Optional[Storage]
    """
    If the FinancialAccount's `type` is `storage`, this hash contains details specific to that type.
    """
    type: Literal[
        "accrued_fees",
        "credit",
        "multiprocessor_settlement",
        "other",
        "payments",
        "savings",
        "storage",
    ]
    """
    Closed Enum. The type of the FinancialAccount. Details specific to the type appear in the matching hash.
    For example, a `storage` FinancialAccount includes a `storage` hash.
    """
    _inner_class_types = {
        "accrued_fees": AccruedFees,
        "balance": Balance,
        "credit": Credit,
        "flow_settings": FlowSettings,
        "multiprocessor_settlement": MultiprocessorSettlement,
        "other": Other,
        "payments": Payments,
        "savings": Savings,
        "status_details": StatusDetails,
        "storage": Storage,
    }

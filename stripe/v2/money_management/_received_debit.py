# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import StripeObject
from stripe.v2._amount import Amount
from typing import ClassVar, Optional, Union
from typing_extensions import Literal


class ReceivedDebit(StripeObject):
    """
    Use ReceivedDebits API to retrieve information on when, where, and how funds are debited from your FinancialAccount.
    """

    OBJECT_NAME: ClassVar[Literal["v2.money_management.received_debit"]] = (
        "v2.money_management.received_debit"
    )

    class BankTransfer(StripeObject):
        class OriginatingBankAccount(StripeObject):
            class Aba(StripeObject):
                account_holder_name: Optional[str]
                """
                The name of the account holder that originated the debit, as provided by the ACH network.
                """
                bank_name: Optional[str]
                """
                The name of the bank the debit originated from.
                """
                routing_number: Optional[str]
                """
                The routing number of the bank that originated the debit.
                """

            aba: Optional[Aba]
            """
            Details of the originating account. Present when type is `aba`.
            """
            type: Union[Literal["aba"], str]
            """
            The credential type identifying the originating bank account.
            """
            _inner_class_types = {"aba": Aba}

        class UsBankAccount(StripeObject):
            bank_name: Optional[str]
            """
            The name of the bank the debit originated from.
            """
            network: Union[Literal["ach"], str]
            """
            Open Enum. The bank network the debit was originated on.
            """
            routing_number: Optional[str]
            """
            The routing number of the bank that originated the debit.
            """

        financial_address: str
        """
        The Financial Address that was debited.
        """
        network: Union[Literal["ach"], str]
        """
        The bank network the debit was originated on.
        """
        originating_bank_account: OriginatingBankAccount
        """
        The originating bank account's credential details.
        """
        payment_method_type: Union[Literal["us_bank_account"], str]
        """
        Deprecated: Use `bank_transfer.originating_bank_account.type` instead.
        Open Enum. The type of the payment method used to originate the debit.
        """
        spending_mandate: Optional[str]
        """
        The ID of the SpendingMandate associated with this debit.
        """
        statement_descriptor: Optional[str]
        """
        The statement descriptor set by the originator of the debit.
        """
        us_bank_account: Optional[UsBankAccount]
        """
        Deprecated: Use `bank_transfer.originating_bank_account.aba` instead.
        Object containing details of the US Bank Account that originated the debit.
        Present when the debit was originated via ACH.
        """
        _inner_class_types = {
            "originating_bank_account": OriginatingBankAccount,
            "us_bank_account": UsBankAccount,
        }

    class StatusDetails(StripeObject):
        class Failed(StripeObject):
            reason: Union[
                Literal[
                    "capability_inactive",
                    "debits_disabled",
                    "financial_address_inactive",
                    "insufficient_funds",
                    "no_mandate",
                    "stripe_rejected",
                    "transaction_limit_exceeded",
                ],
                str,
            ]
            """
            Open Enum. The reason for the failure of the ReceivedDebit.
            """

        failed: Failed
        """
        Information that elaborates on the `failed` status of a ReceivedDebit.
        It is only present when the ReceivedDebit status is `failed`.
        """
        _inner_class_types = {"failed": Failed}

    class StatusTransitions(StripeObject):
        canceled_at: Optional[str]
        """
        The time when the ReceivedDebit was marked as `canceled`.
        Represented as a RFC 3339 date & time UTC value in millisecond precision, for example: `2022-09-18T13:22:18.123Z`.
        """
        failed_at: Optional[str]
        """
        The time when the ReceivedDebit was marked as `failed`.
        Represented as a RFC 3339 date & time UTC value in millisecond precision, for example: `2022-09-18T13:22:18.123Z`.
        """
        succeeded_at: Optional[str]
        """
        The time when the ReceivedDebit was marked as `succeeded`.
        Represented as a RFC 3339 date & time UTC value in millisecond precision, for example: `2022-09-18T13:22:18.123Z`.
        """

    amount: Amount
    """
    Amount and currency of the ReceivedDebit.
    """
    bank_transfer: Optional[BankTransfer]
    """
    This object stores details about the originating banking transaction that resulted in the ReceivedDebit. Present if `type` field value is `bank_transfer`.
    """
    created: str
    """
    The time at which the ReceivedDebit was created.
    Represented as a RFC 3339 date & time UTC value in millisecond precision, for example: `2022-09-18T13:22:18.123Z`.
    """
    description: Optional[str]
    """
    Freeform string sent by the originator of the ReceivedDebit.
    """
    financial_account: str
    """
    Financial Account on which funds for ReceivedDebit were debited.
    """
    id: str
    """
    Unique identifier for the ReceivedDebit.
    """
    livemode: bool
    """
    Has the value `true` if the object exists in live mode or the value `false` if the object exists in test mode.
    """
    object: Literal["v2.money_management.received_debit"]
    """
    String representing the object's type. Objects of the same type share the same value of the object field.
    """
    status: Union[
        Literal["canceled", "failed", "pending", "returned", "succeeded"], str
    ]
    """
    Open Enum. The status of the ReceivedDebit.
    """
    status_details: Optional[StatusDetails]
    """
    Detailed information about the status of the ReceivedDebit.
    """
    status_transitions: Optional[StatusTransitions]
    """
    The time at which the ReceivedDebit transitioned to a particular status.
    """
    type: Union[Literal["bank_transfer", "external_debit"], str]
    """
    Open Enum. The type of the ReceivedDebit.
    """
    _inner_class_types = {
        "bank_transfer": BankTransfer,
        "status_details": StatusDetails,
        "status_transitions": StatusTransitions,
    }

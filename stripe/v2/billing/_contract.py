# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import StripeObject, UntypedStripeObject
from stripe.v2._list_object import ListObject
from typing import ClassVar, Optional, Union
from typing_extensions import Literal, TYPE_CHECKING

if TYPE_CHECKING:
    from stripe.v2.billing._contract_term import ContractTerm


class Contract(StripeObject):
    """
    A contract is a sales agreement between you and a customer. It records what the customer buys, the price they agreed
    to pay, and how long the agreement lasts.
    You describe the agreement with terms. Each term is one part of the deal. For example, a recurring price term can
    bill 50 seats at $20 per seat each month, a scheduled fee term can bill a $5,000 setup fee in two payments, and a
    pricing override term can give 20% off the seats for the first three months.
    A contract starts in `draft` status, where you can review and change it without billing the customer. When you
    activate it, the status changes to `active` and billing starts. The contract becomes `ended` when nothing is left to
    bill, or `canceled` if you cancel it first.
    """

    OBJECT_NAME: ClassVar[Literal["v2.billing.contract"]] = (
        "v2.billing.contract"
    )

    class BillingCycleAnchor(StripeObject):
        timestamp: str
        """
        The anchor time. Recurring prices bill at this time of day, on the same day of each interval. For example, a monthly
        price with an anchor on the 15th bills on the 15th of each month.
        """

    class BillingSettings(StripeObject):
        class InvoiceTimeUntilDue(StripeObject):
            interval: Literal["day", "month", "week", "year"]
            """
            The unit of time: `day`, `week`, `month`, or `year`.
            """
            interval_count: int
            """
            The number of units. For example, `30` with an `interval` of `day` is 30 days.
            """

        class Tax(StripeObject):
            type: Literal["automatic", "off"]
            """
            How Stripe calculates tax. With `automatic`, Stripe Tax calculates tax automatically based on the customer's
            information.
            """

        collection_method: Literal["charge_automatically", "send_invoice"]
        """
        How Stripe collects payment. With `charge_automatically`, Stripe charges the customer's payment method. With
        `send_invoice`, Stripe emails the invoice and the customer pays it by the due date.
        """
        default_payment_method: Optional[str]
        """
        The ID of the payment method that Stripe charges for the contract's invoices, for example `pm_123`. This is the
        contract's own payment method, or the customer's default payment method if the contract doesn't set one. Empty if
        neither is set.
        """
        invoice_time_until_due: Optional[InvoiceTimeUntilDue]
        """
        How long the customer has to pay an invoice before it's past due. For example, `{interval: "day", interval_count:
        30}` gives the customer 30 days. Applies when `collection_method` is `send_invoice`.
        """
        payment_method_configuration: Optional[str]
        """
        The ID of the payment method configuration that controls which payment methods the customer can use to pay
        invoices, for example `pmc_123`. This is the contract's own configuration, or the one that the contract inherits
        from the customer or your account.
        """
        tax: Optional[Tax]
        """
        How Stripe calculates tax on the contract's invoices.
        """
        _inner_class_types = {
            "invoice_time_until_due": InvoiceTimeUntilDue,
            "tax": Tax,
        }

    class Cancellation(StripeObject):
        class EffectiveAt(StripeObject):
            timestamp: str
            """
            The effective timestamp.
            """

        class RequestedAt(StripeObject):
            timestamp: str
            """
            The requested timestamp.
            """

        comment: Optional[str]
        """
        Cancellation comment supplied by the user.
        """
        effective_at: Optional[EffectiveAt]
        """
        When cancellation takes effect.
        """
        feedback: Optional[
            Union[
                Literal[
                    "customer_service",
                    "low_quality",
                    "missing_features",
                    "other",
                    "switched_service",
                    "too_complex",
                    "too_expensive",
                    "unused",
                ],
                str,
            ]
        ]
        """
        Feedback supplied by the user.
        """
        reason: Optional[
            Union[
                Literal[
                    "canceled_by_retention_policy", "cancellation_requested"
                ],
                str,
            ]
        ]
        """
        Why the contract was canceled or scheduled for cancellation.
        """
        requested_at: Optional[RequestedAt]
        """
        When cancellation was requested.
        """
        _inner_class_types = {
            "effective_at": EffectiveAt,
            "requested_at": RequestedAt,
        }

    class CollectionStatusTransitions(StripeObject):
        blocked_at: Optional[str]
        """
        Time at which `collection_status` last changed to `blocked`, meaning that Stripe couldn't finalize an invoice, so
        payment collection required a manual action.
        """
        current_at: Optional[str]
        """
        Time at which `collection_status` last changed to `current`, meaning that the customer paid all invoices that were
        due.
        """
        past_due_at: Optional[str]
        """
        Time at which `collection_status` last changed to `past_due`, meaning that an invoice remained unpaid after a
        failed payment attempt or after its due date.
        """
        unpaid_at: Optional[str]
        """
        Time at which `collection_status` last changed to `unpaid`, meaning that all attempts to collect an invoice failed.
        """

    class StatusTransitions(StripeObject):
        activated_at: Optional[str]
        """
        Time at which the contract was activated and started billing. Empty while the contract is a `draft`.
        """
        canceled_at: Optional[str]
        """
        Time at which the contract was canceled. Empty if the contract isn't canceled.
        """
        ended_at: Optional[str]
        """
        Time at which the contract ended because nothing was left to bill. Empty if the contract hasn't ended.
        """

    billing_cycle_anchor: Optional[BillingCycleAnchor]
    """
    The reference time that sets the billing times of the contract's recurring prices. For example, a monthly price with
    an anchor on the 15th bills on the 15th of each month. If this is empty, each recurring price term anchors to its
    own start time.
    """
    billing_settings: Optional[BillingSettings]
    """
    How Stripe creates and collects the contract's invoices, such as the payment method and the tax settings.
    """
    cancellation: Cancellation
    """
    Details around the contract's cancellation, if applicable.
    """
    collection_status: Union[
        Literal["blocked", "current", "past_due", "unpaid"], str
    ]
    """
    Whether the customer is up to date with payments for the contract's invoices.
    """
    collection_status_transitions: CollectionStatusTransitions
    """
    The times at which `collection_status` last changed to each value.
    """
    contract_number: str
    """
    Your own reference number for the contract, for example `C-2026-0001`. It's unique among your `draft` and `active`
    contracts.
    """
    created: str
    """
    Time at which the contract was created.
    """
    currency: str
    """
    Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase, for example
    `usd`. All prices and amounts on the contract use this currency.
    """
    customer: str
    """
    The ID of the contract's customer, for example `cus_123`.
    """
    id: str
    """
    Unique identifier for the contract, for example `cntrct_123`.
    """
    livemode: bool
    """
    Has the value `true` if the object exists in live mode or the value `false` if the object exists in test mode.
    """
    metadata: Optional[UntypedStripeObject[str]]
    """
    Set of [key-value pairs](https://docs.stripe.com/docs/api/metadata) that you can attach to an object.
    """
    object: Literal["v2.billing.contract"]
    """
    String representing the object's type. Objects of the same type share the same value of the object field.
    """
    status: Union[Literal["active", "canceled", "draft", "ended"], str]
    """
    The lifecycle status of the contract: `draft`, `active`, `ended`, or `canceled`. Stripe bills the customer only
    while the contract is `active`.
    """
    status_transitions: Optional[StatusTransitions]
    """
    The times at which the contract changed status, for example when it was activated.
    """
    terms: Optional[ListObject["ContractTerm"]]
    """
    The terms of the contract. Each term is one part of the agreement, such as a recurring price or a pricing override.
    Present only when you include `terms` in the `include` parameter. If the contract has more terms than the response
    contains, use the List contract terms endpoint to get all terms.
    """
    test_clock: Optional[str]
    """
    The test clock this contract's customer is attached to, if any.
    """
    _inner_class_types = {
        "billing_cycle_anchor": BillingCycleAnchor,
        "billing_settings": BillingSettings,
        "cancellation": Cancellation,
        "collection_status_transitions": CollectionStatusTransitions,
        "status_transitions": StatusTransitions,
    }

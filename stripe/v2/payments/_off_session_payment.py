# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import StripeObject, UntypedStripeObject
from stripe.v2._amount import Amount
from typing import ClassVar, List, Optional, Union
from typing_extensions import Literal


class OffSessionPayment(StripeObject):
    """
    An OffSessionPayment allows you to create your own payment flow for recurring and unscheduled payments. In a single API request, you can
    initiate a payment and leverage Stripe's AI-powered [Smart Retries](https://docs.stripe.com/payments/off-session-payments/smart-retries)
    to choose the best times to retry failures to increase the chance of a successful payment.
    To properly interface with OffSessionPayments, we recommend setting up an event destination to listen to webhook notifications, as the
    OffSessionPayment will transition through its lifecycle asynchronously.
    Related guide: [Off-Session Payments API](https://docs.stripe.com/payments/off-session-payments).
    """

    OBJECT_NAME: ClassVar[Literal["v2.payments.off_session_payment"]] = (
        "v2.payments.off_session_payment"
    )

    class AmountDetails(StripeObject):
        class Error(StripeObject):
            code: Optional[
                Union[
                    Literal[
                        "amount_details_amount_mismatch",
                        "amount_details_amount_greater_than_tax_shipping_discount",
                    ],
                    str,
                ]
            ]
            """
            The code of the error that occurred when validating the current amount details.
            """
            message: Optional[str]
            """
            A message providing more details about the error.
            """

        class LineItem(StripeObject):
            class Tax(StripeObject):
                total_tax_amount: Optional[int]
                """
                Total portion of the amount that is for tax.
                """

            discount_amount: Optional[int]
            """
            The amount an item was discounted for. Positive integer.
            """
            product_code: Optional[str]
            """
            Unique identifier of the product. At most 12 characters long.
            """
            product_name: str
            """
            Name of the product. At most 100 characters long.
            """
            quantity: int
            """
            Number of items of the product. Positive integer.
            """
            tax: Optional[Tax]
            """
            Contains information about the tax on the item.
            """
            unit_cost: int
            """
            Cost of the product. Non-negative integer.
            """
            unit_of_measure: Optional[str]
            """
            Unit of measure for the product. At most 12 characters long.
            """
            _inner_class_types = {"tax": Tax}

        class Shipping(StripeObject):
            amount: Optional[int]
            """
            Portion of the amount that is for shipping.
            """
            from_postal_code: Optional[str]
            """
            The postal code that represents the shipping source.
            """
            to_postal_code: Optional[str]
            """
            The postal code that represents the shipping destination.
            """

        class Tax(StripeObject):
            total_tax_amount: Optional[int]
            """
            Total portion of the amount that is for tax.
            """

        discount_amount: Optional[int]
        """
        The amount the total transaction was discounted for.
        """
        error: Optional[Error]
        """
        Contains information about the error that occurred when validating the current amount details.
        This field populates when the amount details has a validation error that wasn't enforced because the [enforce_arithmetic_validation](https://docs.corp.stripe.com/api/payment_intents/create#create_payment_intent-amount_details-enforce_arithmetic_validation) parameter was set to `false`.
        """
        line_items: List[LineItem]
        """
        A list of line items, each containing information about a product in the PaymentIntent. There is a maximum of 100 line items.
        """
        shipping: Optional[Shipping]
        """
        Contains information about the shipping portion of the amount.
        """
        tax: Optional[Tax]
        """
        Contains information about the tax portion of the amount.
        """
        _inner_class_types = {
            "error": Error,
            "line_items": LineItem,
            "shipping": Shipping,
            "tax": Tax,
        }

    class AutomaticTax(StripeObject):
        class Liability(StripeObject):
            type: Union[Literal["self"], str]
            """
            The type of account liable for tax.
            """

        enabled: bool
        """
        Whether automatic tax calculation is enabled for this OffSessionPayment.
        """
        liability: Optional[Liability]
        """
        The account liable for tax. Null when automatic tax is disabled; otherwise,
        an object with type set to `self`, indicating the account making the API request.
        """
        _inner_class_types = {"liability": Liability}

    class Item(StripeObject):
        class OneTimePrice(StripeObject):
            class Item(StripeObject):
                key: str
                """
                An opaque key for this Price entry, unique within the Off-Session Payment.
                """
                price: str
                """
                The ID of the resolved one-time Price.
                """
                quantity: int
                """
                Quantity of this price in the item group.
                """

            description: Optional[str]
            """
            A description of this item group.
            """
            items: List[Item]
            """
            The resolved price IDs and quantities in their original order.
            """
            metadata: Optional[UntypedStripeObject[str]]
            """
            Additional information about this item group.
            """
            _inner_class_types = {"items": Item}

        one_time_price: OneTimePrice
        """
        The persisted one-time prices in this item group.
        """
        type: Union[Literal["one_time_price"], str]
        """
        The type of item. Currently, only `one_time_price` is supported.
        """
        _inner_class_types = {"one_time_price": OneTimePrice}

    class LatestPaymentAttemptRecordDetails(StripeObject):
        class FailureDetails(StripeObject):
            code: Optional[str]
            """
            Code for the failure.
            """
            message: Optional[str]
            """
            Message describing the failure.
            """

        class PaymentMethodDetails(StripeObject):
            class Card(StripeObject):
                authorization_code: Optional[str]
                """
                Authorization code returned by the card network.
                """
                decline_code: Optional[str]
                """
                Stripe decline code for the latest payment attempt.
                """
                network_advice_code: Optional[str]
                """
                Advice code returned by the card network.
                """
                network_decline_code: Optional[str]
                """
                Decline code returned by the card network.
                """

            card: Optional[Card]
            """
            Details about the card used for the latest payment attempt.
            """
            _inner_class_types = {"card": Card}

        class ProcessorDetails(StripeObject):
            class Stripe(StripeObject):
                charge: Optional[str]
                """
                ID of the Charge created for the latest payment attempt.
                """

            stripe: Optional[Stripe]
            """
            Details about Stripe as the processor.
            """
            _inner_class_types = {"stripe": Stripe}

        failure_details: Optional[FailureDetails]
        """
        Details about the failure for the latest payment attempt.
        """
        payment_method_details: Optional[PaymentMethodDetails]
        """
        Details about the payment method for the latest payment attempt.
        """
        processor_details: Optional[ProcessorDetails]
        """
        Details about the processor for the latest payment attempt.
        """
        _inner_class_types = {
            "failure_details": FailureDetails,
            "payment_method_details": PaymentMethodDetails,
            "processor_details": ProcessorDetails,
        }

    class PaymentDetails(StripeObject):
        customer_reference: Optional[str]
        """
        A unique value to identify the customer. This field is applicable only for card payments. For card payments, this field is truncated to 25 alphanumeric characters, excluding spaces, before being sent to card networks.
        """
        order_reference: Optional[str]
        """
        A unique value assigned by the business to identify the transaction. Required for L2 and L3 rates.
        For Cards, this field is truncated to 25 alphanumeric characters, excluding spaces, before being sent to card networks.
        """

    class PaymentsOrchestration(StripeObject):
        enabled: bool
        """
        True when you want to enable payments orchestration for this off-session payment. False otherwise.
        """

    class PresentmentDetails(StripeObject):
        presentment_currency: str
        """
        Three-letter ISO currency code configured on the associated FuturePaymentContext, in lowercase, for example, cad.
        """

    class Retries(StripeObject):
        attempts: int
        """
        Number of authorization attempts so far.
        """
        enabled: bool
        """
        Whether Stripe retries this payment if an attempt fails, following the retry settings in your Dashboard. If `false`, the payment fails after a single unsuccessful attempt.
        """
        retry_policy: Optional[str]
        """
        The pre-configured retry policy to use for the payment.
        """

    class TotalDetails(StripeObject):
        amount_subtotal: Amount
        """
        The subtotal of the items, including any inclusive tax and excluding exclusive tax.
        """
        amount_tax: Optional[Amount]
        """
        The calculated tax amount, including zero. Null when automatic tax was disabled.
        """

    class TransferData(StripeObject):
        amount: Optional[int]
        """
        The amount transferred to the destination account. This transfer will occur
        automatically after the payment succeeds. If no amount is specified, by default
        the entire payment amount is transferred to the destination account. The amount
        must be less than or equal to the
        [amount_requested](https://docs.stripe.com/api/v2/off-session-payments/object?api-version=2025-05-28.preview#v2_off_session_payment_object-amount_requested),
        and must be a positive integer representing how much to transfer in the smallest
        currency unit (e.g., 100 cents to charge $1.00).
        """
        destination: str
        """
        The account (if any) that the payment is attributed to for tax reporting, and
        where funds from the payment are transferred to after payment success.
        """

    amount_details: Optional[AmountDetails]
    """
    Provides industry-specific information about the amount.
    """
    amount_total: Amount
    """
    The total amount to collect, including tax when applicable.
    """
    application: Optional[str]
    """
    The application associated with this OffSessionPayment.
    """
    application_fee_amount_requested: Optional[Amount]
    """
    The amount of the application fee requested to be applied to the payment.
    """
    automatic_tax: Optional[AutomaticTax]
    """
    Details about automatic tax calculation.
    """
    created: str
    """
    Creation time of the OffSessionPayment. Represented as a RFC 3339 date & time UTC
    value in millisecond precision, for example: 2022-09-18T13:22:18.123Z.
    """
    currency: str
    """
    Three-letter ISO currency code, in lowercase.
    """
    customer: Optional[str]
    """
    ID of the Customer to which this OffSessionPayment belongs, if one exists.
    """
    customer_account: Optional[str]
    """
    ID of the Account representing the customer to which this OffSessionPayment belongs, if one exists.
    """
    description: Optional[str]
    """
    An arbitrary string attached to the object. Often useful for displaying to users.
    """
    failure_reason: Optional[
        Union[
            Literal[
                "customer_invalid",
                "exceeded_retry_window",
                "no_valid_payment_method",
                "payment_method_currency_invalid",
                "rejected_by_partner",
                "retries_exhausted",
            ],
            str,
        ]
    ]
    """
    The reason why the OffSessionPayment failed.
    """
    future_payment_context: Optional[str]
    """
    ID of the FuturePaymentContext associated with this OffSessionPayment, if one exists.
    """
    id: str
    """
    Unique identifier for the object.
    """
    items: Optional[List[Item]]
    """
    The persisted item groups for this OffSessionPayment, in their original order. Null for raw-amount payments.
    """
    latest_payment_attempt_record: Optional[str]
    """
    Payment attempt record for the latest attempt, if one exists.
    """
    latest_payment_attempt_record_details: Optional[
        LatestPaymentAttemptRecordDetails
    ]
    """
    Details from the latest Payment Attempt Record, if one exists.
    """
    livemode: bool
    """
    Has the value true if the object exists in live mode or the value false if the object exists in test mode.
    """
    metadata: UntypedStripeObject[str]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can
    attach to an object. This can be useful for storing additional information about
    the object in a structured format. Learn more about
    [storing information in metadata](https://docs.stripe.com/payments/payment-intents#storing-information-in-metadata).
    """
    object: Literal["v2.payments.off_session_payment"]
    """
    String representing the object's type. Objects of the same type share the same value of the object field.
    """
    on_behalf_of: Optional[str]
    """
    The account (if any) for which the funds of the OffSessionPayment are intended.
    """
    payment_details: Optional[PaymentDetails]
    """
    Provides industry-specific information about the payment.
    """
    payment_method: str
    """
    ID of the payment method used in this OffSessionPayment.
    """
    payment_record: Optional[str]
    """
    Payment record associated with the OffSessionPayment.
    """
    payments_orchestration: PaymentsOrchestration
    """
    Details about the payments orchestration configuration.
    """
    presentment_details: Optional[PresentmentDetails]
    """
    Presentment currency configured on the associated FuturePaymentContext, available regardless of payment progress. Null when the context has no Adaptive Pricing configuration.
    """
    retries: Retries
    """
    Retry configuration and attempts for this OffSessionPayment.
    """
    statement_descriptor: Optional[str]
    """
    Text that appears on the customer's statement as the statement descriptor for a
    non-card charge. This value overrides the account's default statement descriptor.
    For information about requirements, including the 22-character limit, see the
    [Statement Descriptor docs](https://docs.stripe.com/get-started/account/statement-descriptors).
    """
    statement_descriptor_suffix: Optional[str]
    """
    Provides information about a card charge. Concatenated to the account's
    [statement descriptor prefix](https://docs.stripe.com/get-started/account/statement-descriptors#static)
    to form the complete statement descriptor that appears on the customer's statement.
    """
    status: Union[
        Literal[
            "canceled",
            "failed",
            "paused",
            "pending_initial_attempt",
            "pending_retry",
            "processing",
            "succeeded",
        ],
        str,
    ]
    """
    Status of this OffSessionPayment, one of `pending_initial_attempt`, `pending_retry`,
    `processing`, `failed`, `canceled`, `succeeded`, or `paused`.
    """
    target_date: Optional[str]
    """
    Provides a way to schedule deferred payments for cards and debits, in YYYY-MM-DD format.
    """
    test_clock: Optional[str]
    """
    Test clock that can be used to advance the retry attempts in a sandbox.
    """
    total_details: Optional[TotalDetails]
    """
    Subtotal and tax for an itemized OffSessionPayment. Null for raw-amount payments.
    """
    transfer_data: Optional[TransferData]
    """
    The data that automatically creates a Transfer after the payment finalizes. Learn more about the use case for [connected accounts](https://docs.stripe.com/payments/connected-accounts).
    """
    _inner_class_types = {
        "amount_details": AmountDetails,
        "automatic_tax": AutomaticTax,
        "items": Item,
        "latest_payment_attempt_record_details": LatestPaymentAttemptRecordDetails,
        "payment_details": PaymentDetails,
        "payments_orchestration": PaymentsOrchestration,
        "presentment_details": PresentmentDetails,
        "retries": Retries,
        "total_details": TotalDetails,
        "transfer_data": TransferData,
    }

# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._createable_api_resource import CreateableAPIResource
from stripe._expandable_field import ExpandableField
from stripe._list_object import ListObject
from stripe._listable_api_resource import ListableAPIResource
from stripe._stripe_object import StripeObject, UntypedStripeObject
from stripe._updateable_api_resource import UpdateableAPIResource
from stripe._util import class_method_variant, sanitize_id
from typing import ClassVar, List, Optional, Union, cast, overload
from typing_extensions import Literal, Unpack, TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._account import Account
    from stripe._application import Application
    from stripe._coupon import Coupon
    from stripe._customer import Customer
    from stripe._discount import Discount as DiscountResource
    from stripe._invoice import Invoice
    from stripe._payment_method import PaymentMethod
    from stripe._plan import Plan
    from stripe._price import Price
    from stripe._promotion_code import PromotionCode
    from stripe._subscription import Subscription
    from stripe._tax_id import TaxId
    from stripe._tax_rate import TaxRate
    from stripe.params._subscription_schedule_amend_params import (
        SubscriptionScheduleAmendParams,
    )
    from stripe.params._subscription_schedule_cancel_params import (
        SubscriptionScheduleCancelParams,
    )
    from stripe.params._subscription_schedule_create_params import (
        SubscriptionScheduleCreateParams,
    )
    from stripe.params._subscription_schedule_list_params import (
        SubscriptionScheduleListParams,
    )
    from stripe.params._subscription_schedule_modify_params import (
        SubscriptionScheduleModifyParams,
    )
    from stripe.params._subscription_schedule_release_params import (
        SubscriptionScheduleReleaseParams,
    )
    from stripe.params._subscription_schedule_retrieve_params import (
        SubscriptionScheduleRetrieveParams,
    )
    from stripe.test_helpers._test_clock import TestClock


class SubscriptionSchedule(
    CreateableAPIResource["SubscriptionSchedule"],
    ListableAPIResource["SubscriptionSchedule"],
    UpdateableAPIResource["SubscriptionSchedule"],
):
    """
    A subscription schedule allows you to create and manage the lifecycle of a subscription by predefining expected changes.

    Related guide: [Subscription schedules](https://docs.stripe.com/billing/subscriptions/subscription-schedules)
    """

    OBJECT_NAME: ClassVar[Literal["subscription_schedule"]] = (
        "subscription_schedule"
    )

    class BillingMode(StripeObject):
        class Flexible(StripeObject):
            proration_discounts: Optional[
                Union[Literal["included", "itemized"], str]
            ]
            """
            Controls how invoices and invoice items display proration amounts and discount amounts.
            """

        flexible: Optional[Flexible]
        """
        Configure behavior for flexible billing mode
        """
        type: Union[Literal["classic", "flexible"], str]
        """
        Controls how prorations and invoices for subscriptions are calculated and orchestrated.
        """
        updated_at: Optional[int]
        """
        Details on when the current billing_mode was adopted.
        """
        _inner_class_types = {"flexible": Flexible}

    class BillingSchedule(StripeObject):
        class AppliesTo(StripeObject):
            price: Optional[ExpandableField["Price"]]
            """
            The billing schedule will apply to the subscription item with the given price ID.
            """
            type: Literal["price"]
            """
            Controls which subscription items the billing schedule applies to.
            """

        class BillUntil(StripeObject):
            class Duration(StripeObject):
                interval: Union[Literal["day", "month", "week", "year"], str]
                """
                Specifies billing duration. Either `day`, `week`, `month` or `year`.
                """
                interval_count: Optional[int]
                """
                The multiplier applied to the interval.
                """

            computed_timestamp: int
            """
            The timestamp the billing schedule will apply until.
            """
            duration: Optional[Duration]
            """
            Specifies the billing period.
            """
            timestamp: Optional[int]
            """
            If specified, the billing schedule will apply until the specified timestamp.
            """
            type: Union[Literal["duration", "timestamp"], str]
            """
            Describes how the billing schedule will determine the end date. Either `duration` or `timestamp`.
            """
            _inner_class_types = {"duration": Duration}

        applies_to: Optional[List[AppliesTo]]
        """
        Specifies which subscription items the billing schedule applies to.
        """
        bill_until: BillUntil
        """
        Specifies the end of billing period.
        """
        key: str
        """
        Unique identifier for the billing schedule.
        """
        _inner_class_types = {"applies_to": AppliesTo, "bill_until": BillUntil}

    class CurrentPhase(StripeObject):
        end_date: int
        """
        The end of this phase of the subscription schedule.
        """
        start_date: int
        """
        The start of this phase of the subscription schedule.
        """

    class DefaultSettings(StripeObject):
        class AutomaticTax(StripeObject):
            class EnablementDetails(StripeObject):
                class IntegrationConfigurationDisabledReason(StripeObject):
                    conflicting_field: str
                    """
                    The parameter that prevented `automatic_tax` from being enabled (for example `default_tax_rates`).
                    """

                integration_configuration_disabled_reason: Optional[
                    IntegrationConfigurationDisabledReason
                ]
                """
                Present when `source=tax_integration_configuration`, `automatic_tax[enabled]=false`, and a conflicting parameter is recorded.
                """
                source: Literal[
                    "explicit",
                    "managed_payments",
                    "tax_integration_configuration",
                ]
                """
                How `automatic_tax` was set: `explicit`, `managed_payments`, or `tax_integration_configuration`.
                """
                _inner_class_types = {
                    "integration_configuration_disabled_reason": IntegrationConfigurationDisabledReason,
                }

            class Liability(StripeObject):
                account: Optional[ExpandableField["Account"]]
                """
                The connected account being referenced when `type` is `account`.
                """
                type: Union[Literal["account", "application", "self"], str]
                """
                Type of the account referenced.
                """

            disabled_reason: Optional[Literal["requires_location_inputs"]]
            """
            If Stripe disabled automatic tax, this enum describes why.
            """
            enabled: bool
            """
            Whether Stripe automatically computes tax on invoices created during this phase.
            """
            enablement_details: Optional[EnablementDetails]
            """
            How `automatic_tax` was set (`explicit`, `managed_payments`, or `tax_integration_configuration`) and why it may have been disabled.
            """
            liability: Optional[Liability]
            """
            The account that's liable for tax. If set, the business address and tax registrations required to perform the tax calculation are loaded from this account. The tax transaction is returned in the report of the connected account.
            """
            _inner_class_types = {
                "enablement_details": EnablementDetails,
                "liability": Liability,
            }

        class BillingThresholds(StripeObject):
            amount_gte: Optional[int]
            """
            Monetary threshold that triggers the subscription to create an invoice
            """
            reset_billing_cycle_anchor: Optional[bool]
            """
            Indicates if the `billing_cycle_anchor` should be reset when a threshold is reached. If true, `billing_cycle_anchor` will be updated to the date/time the threshold was last reached; otherwise, the value will remain unchanged. This value may not be `true` if the subscription contains items with plans that have `aggregate_usage=last_ever`.
            """

        class InvoiceSettings(StripeObject):
            class CustomField(StripeObject):
                name: str
                """
                The name of the custom field.
                """
                value: str
                """
                The value of the custom field.
                """

            class Issuer(StripeObject):
                account: Optional[ExpandableField["Account"]]
                """
                The connected account being referenced when `type` is `account`.
                """
                type: Union[Literal["account", "application", "self"], str]
                """
                Type of the account referenced.
                """

            account_tax_ids: Optional[List[ExpandableField["TaxId"]]]
            """
            The account tax IDs associated with the subscription schedule. Will be set on invoices generated by the subscription schedule.
            """
            custom_fields: Optional[List[CustomField]]
            """
            A list of up to 4 custom fields to be displayed on the invoice.
            """
            days_until_due: Optional[int]
            """
            Number of days within which a customer must pay invoices generated by this subscription schedule. This value will be `null` for subscription schedules where `collection_method=charge_automatically`.
            """
            description: Optional[str]
            """
            An arbitrary string attached to the object. Often useful for displaying to users.
            """
            footer: Optional[str]
            """
            Footer to be displayed on the invoice.
            """
            issuer: Issuer
            _inner_class_types = {
                "custom_fields": CustomField,
                "issuer": Issuer,
            }

        class TransferData(StripeObject):
            amount_percent: Optional[float]
            """
            A non-negative decimal between 0 and 100, with at most two decimal places. This represents the percentage of the subscription invoice total that will be transferred to the destination account. By default, the entire amount is transferred to the destination.
            """
            destination: ExpandableField["Account"]
            """
            The account where funds from the payment will be transferred to upon payment success.
            """

        application_fee_percent: Optional[float]
        """
        A non-negative decimal between 0 and 100, with at most two decimal places. This represents the percentage of the subscription invoice total that will be transferred to the application owner's Stripe account during this phase of the schedule.
        """
        automatic_tax: Optional[AutomaticTax]
        billing_cycle_anchor: Union[Literal["automatic", "phase_start"], str]
        """
        Possible values are `phase_start` or `automatic`. If `phase_start` then billing cycle anchor of the subscription is set to the start of the phase when entering the phase. If `automatic` then the billing cycle anchor is automatically modified as needed when entering the phase. For more information, see the billing cycle [documentation](https://docs.stripe.com/billing/subscriptions/billing-cycle).
        """
        billing_thresholds: Optional[BillingThresholds]
        """
        Define thresholds at which an invoice will be sent, and the subscription advanced to a new billing period
        """
        collection_method: Optional[
            Union[Literal["charge_automatically", "send_invoice"], str]
        ]
        """
        Either `charge_automatically`, or `send_invoice`. When charging automatically, Stripe will attempt to pay the underlying subscription at the end of each billing cycle using the default source attached to the customer. When sending an invoice, Stripe will email your customer an invoice with payment instructions and mark the subscription as `active`.
        """
        default_payment_method: Optional[ExpandableField["PaymentMethod"]]
        """
        ID of the default payment method for the subscription schedule. If not set, invoices will use the default payment method in the customer's invoice settings.
        """
        description: Optional[str]
        """
        Subscription description, meant to be displayable to the customer. Use this field to optionally store an explanation of the subscription for rendering in Stripe surfaces and certain local payment methods UIs.
        """
        invoice_settings: InvoiceSettings
        on_behalf_of: Optional[ExpandableField["Account"]]
        """
        The account (if any) the charge was made on behalf of for charges associated with the schedule's subscription. See the Connect documentation for details.
        """
        phase_effective_at: Optional[
            Union[Literal["billing_period_start", "phase_start"], str]
        ]
        """
        Configures how the subscription schedule handles billing for phase transitions. Possible values are `phase_start` (default) or `billing_period_start`. `phase_start` bills based on the current state of the subscription, ignoring changes scheduled in future phases. `billing_period_start` bills predictively for upcoming phase transitions within the current billing cycle, including pricing changes and service period adjustments that will occur before the next invoice.
        """
        transfer_data: Optional[TransferData]
        """
        The account (if any) the associated subscription's payments will be attributed to for tax reporting, and where funds from each payment will be transferred to for each of the subscription's invoices.
        """
        _inner_class_types = {
            "automatic_tax": AutomaticTax,
            "billing_thresholds": BillingThresholds,
            "invoice_settings": InvoiceSettings,
            "transfer_data": TransferData,
        }

    class LastPriceMigrationError(StripeObject):
        class FailedTransition(StripeObject):
            source_price: str
            """
            The original price to be migrated.
            """
            target_price: str
            """
            The intended resulting price of the migration.
            """

        errored_at: int
        """
        The time at which the price migration encountered an error.
        """
        failed_transitions: List[FailedTransition]
        """
        The involved price pairs in each failed transition.
        """
        type: Literal["price_uniqueness_violation"]
        """
        The type of error encountered by the price migration.
        """
        _inner_class_types = {"failed_transitions": FailedTransition}

    class PauseSchedule(StripeObject):
        class Pause(StripeObject):
            class Settings(StripeObject):
                class BillFor(StripeObject):
                    class OutstandingUsageThrough(StripeObject):
                        type: Union[Literal["none", "pause_at"], str]
                        """
                        The type of outstanding usage billing behavior.
                        """

                    class UnusedTimeFrom(StripeObject):
                        type: Union[
                            Literal[
                                "item_current_period_start", "none", "pause_at"
                            ],
                            str,
                        ]
                        """
                        The type of unused time credit behavior.
                        """

                    outstanding_usage_through: OutstandingUsageThrough
                    unused_time_from: UnusedTimeFrom
                    _inner_class_types = {
                        "outstanding_usage_through": OutstandingUsageThrough,
                        "unused_time_from": UnusedTimeFrom,
                    }

                bill_for: BillFor
                invoicing_behavior: Union[
                    Literal["invoice", "pending_invoice_item"], str
                ]
                """
                Determines how to handle debits and credits when pausing.
                """
                type: Union[Literal["subscription"], str]
                """
                The type of pause settings.
                """
                _inner_class_types = {"bill_for": BillFor}

            class Status(StripeObject):
                class Error(StripeObject):
                    code: Optional[str]
                    """
                    A machine-readable error code.
                    """
                    message: str
                    """
                    A description of the error.
                    """

                error: Optional[Error]
                type: Union[Literal["error", "scheduled", "succeeded"], str]
                """
                The lifecycle state of the pause operation.
                """
                _inner_class_types = {"error": Error}

            pause_at: int
            """
            Time at which the subscription pauses.
            """
            settings: Optional[Settings]
            """
            Settings controlling billing behavior during the pause.
            """
            status: Status
            _inner_class_types = {"settings": Settings, "status": Status}

        class Resume(StripeObject):
            class Settings(StripeObject):
                billing_cycle_anchor: Union[
                    Literal["resume_at", "unchanged"], str
                ]
                """
                The billing cycle anchor that applies when the subscription is resumed.
                """
                payment_behavior: Union[
                    Literal[
                        "resume_on_payment_attempt",
                        "resume_on_payment_success",
                    ],
                    str,
                ]
                """
                Controls whether Stripe attempts payment on the resumption invoice and how that affects the subscription's status.
                """
                proration_behavior: Union[
                    Literal["always_invoice", "create_prorations", "none"], str
                ]
                """
                Determines how to handle prorations resulting from the billing_cycle_anchor change on resume.
                """

            class Status(StripeObject):
                class Error(StripeObject):
                    code: Optional[str]
                    """
                    A machine-readable error code.
                    """
                    message: str
                    """
                    A description of the error.
                    """

                error: Optional[Error]
                type: Union[
                    Literal[
                        "error",
                        "pending",
                        "requires_action",
                        "scheduled",
                        "succeeded",
                    ],
                    str,
                ]
                """
                The lifecycle state of the resume operation.
                """
                _inner_class_types = {"error": Error}

            resume_at: int
            """
            Time at which the subscription resumes.
            """
            settings: Settings
            status: Status
            _inner_class_types = {"settings": Settings, "status": Status}

        key: str
        """
        A unique identifier for this pause schedule.
        """
        pause: Pause
        resume: Optional[Resume]
        """
        Details about when and how the subscription resumes.
        """
        _inner_class_types = {"pause": Pause, "resume": Resume}

    class Phase(StripeObject):
        class AddInvoiceItem(StripeObject):
            class Discount(StripeObject):
                class DiscountEnd(StripeObject):
                    timestamp: Optional[int]
                    """
                    The discount end timestamp.
                    """
                    type: Literal["timestamp"]
                    """
                    The discount end type.
                    """

                coupon: Optional[ExpandableField["Coupon"]]
                """
                ID of the coupon to create a new discount for.
                """
                discount: Optional[ExpandableField["DiscountResource"]]
                """
                ID of an existing discount on the object (or one of its ancestors) to reuse.
                """
                discount_end: Optional[DiscountEnd]
                """
                Details to determine how long the discount should be applied for.
                """
                promotion_code: Optional[ExpandableField["PromotionCode"]]
                """
                ID of the promotion code to create a new discount for.
                """
                _inner_class_types = {"discount_end": DiscountEnd}

            class Period(StripeObject):
                class End(StripeObject):
                    timestamp: Optional[int]
                    """
                    A precise Unix timestamp for the end of the invoice item period. Must be greater than or equal to `period.start`.
                    """
                    type: Union[
                        Literal[
                            "min_item_period_end", "phase_end", "timestamp"
                        ],
                        str,
                    ]
                    """
                    Select how to calculate the end of the invoice item period.
                    """

                class Start(StripeObject):
                    timestamp: Optional[int]
                    """
                    A precise Unix timestamp for the start of the invoice item period. Must be less than or equal to `period.end`.
                    """
                    type: Union[
                        Literal[
                            "max_item_period_start", "phase_start", "timestamp"
                        ],
                        str,
                    ]
                    """
                    Select how to calculate the start of the invoice item period.
                    """

                end: End
                start: Start
                _inner_class_types = {"end": End, "start": Start}

            discountable: Optional[bool]
            """
            Controls whether discounts apply to this invoice item. Defaults to true if no value is provided.
            """
            discounts: List[Discount]
            """
            The stackable discounts that will be applied to the item.
            """
            metadata: Optional[UntypedStripeObject[str]]
            """
            Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an object. This can be useful for storing additional information about the object in a structured format.
            """
            period: Period
            price: ExpandableField["Price"]
            """
            ID of the price used to generate the invoice item.
            """
            quantity: Optional[int]
            """
            The quantity of the invoice item.
            """
            tax_rates: Optional[List["TaxRate"]]
            """
            The tax rates which apply to the item. When set, the `default_tax_rates` do not apply to this item.
            """
            _inner_class_types = {"discounts": Discount, "period": Period}

        class AutomaticTax(StripeObject):
            class EnablementDetails(StripeObject):
                class IntegrationConfigurationDisabledReason(StripeObject):
                    conflicting_field: str
                    """
                    The parameter that prevented `automatic_tax` from being enabled (for example `default_tax_rates`).
                    """

                integration_configuration_disabled_reason: Optional[
                    IntegrationConfigurationDisabledReason
                ]
                """
                Present when `source=tax_integration_configuration`, `automatic_tax[enabled]=false`, and a conflicting parameter is recorded.
                """
                source: Literal[
                    "explicit",
                    "managed_payments",
                    "tax_integration_configuration",
                ]
                """
                How `automatic_tax` was set: `explicit`, `managed_payments`, or `tax_integration_configuration`.
                """
                _inner_class_types = {
                    "integration_configuration_disabled_reason": IntegrationConfigurationDisabledReason,
                }

            class Liability(StripeObject):
                account: Optional[ExpandableField["Account"]]
                """
                The connected account being referenced when `type` is `account`.
                """
                type: Union[Literal["account", "application", "self"], str]
                """
                Type of the account referenced.
                """

            disabled_reason: Optional[Literal["requires_location_inputs"]]
            """
            If Stripe disabled automatic tax, this enum describes why.
            """
            enabled: bool
            """
            Whether Stripe automatically computes tax on invoices created during this phase.
            """
            enablement_details: Optional[EnablementDetails]
            """
            How `automatic_tax` was set (`explicit`, `managed_payments`, or `tax_integration_configuration`) and why it may have been disabled.
            """
            liability: Optional[Liability]
            """
            The account that's liable for tax. If set, the business address and tax registrations required to perform the tax calculation are loaded from this account. The tax transaction is returned in the report of the connected account.
            """
            _inner_class_types = {
                "enablement_details": EnablementDetails,
                "liability": Liability,
            }

        class BillingThresholds(StripeObject):
            amount_gte: Optional[int]
            """
            Monetary threshold that triggers the subscription to create an invoice
            """
            reset_billing_cycle_anchor: Optional[bool]
            """
            Indicates if the `billing_cycle_anchor` should be reset when a threshold is reached. If true, `billing_cycle_anchor` will be updated to the date/time the threshold was last reached; otherwise, the value will remain unchanged. This value may not be `true` if the subscription contains items with plans that have `aggregate_usage=last_ever`.
            """

        class Discount(StripeObject):
            class DiscountEnd(StripeObject):
                timestamp: Optional[int]
                """
                The discount end timestamp.
                """
                type: Literal["timestamp"]
                """
                The discount end type.
                """

            class Settings(StripeObject):
                class ServicePeriodAnchorConfig(StripeObject):
                    class Custom(StripeObject):
                        day_of_month: int
                        """
                        The day of the month the anchor should be. Ranges from 1 to 31.
                        """
                        hour: Optional[int]
                        """
                        The hour of the day the anchor should be. Ranges from 0 to 23.
                        """
                        minute: Optional[int]
                        """
                        The minute of the hour the anchor should be. Ranges from 0 to 59.
                        """
                        month: Optional[int]
                        """
                        The month to start full cycle periods. Ranges from 1 to 12.
                        """
                        second: Optional[int]
                        """
                        The second of the minute the anchor should be. Ranges from 0 to 59.
                        """

                    custom: Optional[Custom]
                    type: Union[Literal["custom", "inherit"], str]
                    """
                    The type of service period anchor config.
                    """
                    _inner_class_types = {"custom": Custom}

                service_period_anchor_config: ServicePeriodAnchorConfig
                start_date: Union[
                    Literal[
                        "current_period_end",
                        "current_period_start",
                        "phase_start",
                    ],
                    str,
                ]
                """
                The start date of the discount's service period when applying a coupon or promotion code with a service period duration.
                """
                _inner_class_types = {
                    "service_period_anchor_config": ServicePeriodAnchorConfig,
                }

            coupon: Optional[ExpandableField["Coupon"]]
            """
            ID of the coupon to create a new discount for.
            """
            discount: Optional[ExpandableField["DiscountResource"]]
            """
            ID of an existing discount on the object (or one of its ancestors) to reuse.
            """
            discount_end: Optional[DiscountEnd]
            """
            Details to determine how long the discount should be applied for.
            """
            promotion_code: Optional[ExpandableField["PromotionCode"]]
            """
            ID of the promotion code to create a new discount for.
            """
            settings: Optional[Settings]
            _inner_class_types = {
                "discount_end": DiscountEnd,
                "settings": Settings,
            }

        class InvoiceSettings(StripeObject):
            class CustomField(StripeObject):
                name: str
                """
                The name of the custom field.
                """
                value: str
                """
                The value of the custom field.
                """

            class Issuer(StripeObject):
                account: Optional[ExpandableField["Account"]]
                """
                The connected account being referenced when `type` is `account`.
                """
                type: Union[Literal["account", "application", "self"], str]
                """
                Type of the account referenced.
                """

            account_tax_ids: Optional[List[ExpandableField["TaxId"]]]
            """
            The account tax IDs associated with this phase of the subscription schedule. Will be set on invoices generated by this phase of the subscription schedule.
            """
            custom_fields: Optional[List[CustomField]]
            """
            A list of up to 4 custom fields to be displayed on the invoice.
            """
            days_until_due: Optional[int]
            """
            Number of days within which a customer must pay invoices generated by this subscription schedule. This value will be `null` for subscription schedules where `collection_method=charge_automatically`.
            """
            description: Optional[str]
            """
            An arbitrary string attached to the object. Often useful for displaying to users.
            """
            footer: Optional[str]
            """
            Footer to be displayed on the invoice.
            """
            issuer: Optional[Issuer]
            """
            The connected account that issues the invoice. The invoice is presented with the branding and support information of the specified account.
            """
            _inner_class_types = {
                "custom_fields": CustomField,
                "issuer": Issuer,
            }

        class Item(StripeObject):
            class BillingThresholds(StripeObject):
                usage_gte: Optional[int]
                """
                Usage threshold that triggers the subscription to create an invoice
                """

            class Discount(StripeObject):
                class DiscountEnd(StripeObject):
                    timestamp: Optional[int]
                    """
                    The discount end timestamp.
                    """
                    type: Literal["timestamp"]
                    """
                    The discount end type.
                    """

                class Settings(StripeObject):
                    class ServicePeriodAnchorConfig(StripeObject):
                        class Custom(StripeObject):
                            day_of_month: int
                            """
                            The day of the month the anchor should be. Ranges from 1 to 31.
                            """
                            hour: Optional[int]
                            """
                            The hour of the day the anchor should be. Ranges from 0 to 23.
                            """
                            minute: Optional[int]
                            """
                            The minute of the hour the anchor should be. Ranges from 0 to 59.
                            """
                            month: Optional[int]
                            """
                            The month to start full cycle periods. Ranges from 1 to 12.
                            """
                            second: Optional[int]
                            """
                            The second of the minute the anchor should be. Ranges from 0 to 59.
                            """

                        custom: Optional[Custom]
                        type: Union[Literal["custom", "inherit"], str]
                        """
                        The type of service period anchor config.
                        """
                        _inner_class_types = {"custom": Custom}

                    service_period_anchor_config: ServicePeriodAnchorConfig
                    start_date: Union[
                        Literal[
                            "current_period_end",
                            "current_period_start",
                            "phase_start",
                        ],
                        str,
                    ]
                    """
                    The start date of the discount's service period when applying a coupon or promotion code with a service period duration.
                    """
                    _inner_class_types = {
                        "service_period_anchor_config": ServicePeriodAnchorConfig,
                    }

                coupon: Optional[ExpandableField["Coupon"]]
                """
                ID of the coupon to create a new discount for.
                """
                discount: Optional[ExpandableField["DiscountResource"]]
                """
                ID of an existing discount on the object (or one of its ancestors) to reuse.
                """
                discount_end: Optional[DiscountEnd]
                """
                Details to determine how long the discount should be applied for.
                """
                promotion_code: Optional[ExpandableField["PromotionCode"]]
                """
                ID of the promotion code to create a new discount for.
                """
                settings: Optional[Settings]
                _inner_class_types = {
                    "discount_end": DiscountEnd,
                    "settings": Settings,
                }

            class Trial(StripeObject):
                converts_to: Optional[List[str]]
                """
                List of price IDs which, if present on the subscription following a paid trial, constitute opting-in to the paid trial.
                """
                type: Union[Literal["free", "paid"], str]
                """
                Determines the type of trial for this item.
                """

            billing_thresholds: Optional[BillingThresholds]
            """
            Define thresholds at which an invoice will be sent, and the related subscription advanced to a new billing period
            """
            discounts: List[Discount]
            """
            The discounts applied to the subscription item. Subscription item discounts are applied before subscription discounts. Use `expand[]=discounts` to expand each discount.
            """
            metadata: Optional[UntypedStripeObject[str]]
            """
            Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an item. Metadata on this item will update the underlying subscription item's `metadata` when the phase is entered.
            """
            plan: ExpandableField["Plan"]
            """
            ID of the plan to which the customer should be subscribed.
            """
            price: ExpandableField["Price"]
            """
            ID of the price to which the customer should be subscribed.
            """
            quantity: Optional[int]
            """
            Quantity of the plan to which the customer should be subscribed.
            """
            tax_rates: Optional[List["TaxRate"]]
            """
            The tax rates which apply to this `phase_item`. When set, the `default_tax_rates` on the phase do not apply to this `phase_item`.
            """
            trial: Optional[Trial]
            """
            Options that configure the trial on the subscription item.
            """
            trial_offer: Optional[str]
            """
            The ID of the trial offer to apply to the configuration item.
            """
            _inner_class_types = {
                "billing_thresholds": BillingThresholds,
                "discounts": Discount,
                "trial": Trial,
            }

        class PauseCollection(StripeObject):
            behavior: Union[
                Literal["keep_as_draft", "mark_uncollectible", "void"], str
            ]
            """
            The payment collection behavior for this subscription while paused.
            """

        class TransferData(StripeObject):
            amount_percent: Optional[float]
            """
            A non-negative decimal between 0 and 100, with at most two decimal places. This represents the percentage of the subscription invoice total that will be transferred to the destination account. By default, the entire amount is transferred to the destination.
            """
            destination: ExpandableField["Account"]
            """
            The account where funds from the payment will be transferred to upon payment success.
            """

        class TrialSettings(StripeObject):
            class EndBehavior(StripeObject):
                prorate_up_front: Optional[
                    Union[Literal["defer", "include"], str]
                ]
                """
                Configure how an opt-in following a paid trial is billed when using `billing_behavior: prorate_up_front`.
                """

            end_behavior: Optional[EndBehavior]
            """
            Defines how the subscription should behave when a trial ends.
            """
            _inner_class_types = {"end_behavior": EndBehavior}

        add_invoice_items: List[AddInvoiceItem]
        """
        A list of prices and quantities that will generate invoice items appended to the next invoice for this phase.
        """
        application_fee_percent: Optional[float]
        """
        A non-negative decimal between 0 and 100, with at most two decimal places. This represents the percentage of the subscription invoice total that will be transferred to the application owner's Stripe account during this phase of the schedule.
        """
        automatic_tax: Optional[AutomaticTax]
        billing_cycle_anchor: Optional[
            Union[Literal["automatic", "phase_start"], str]
        ]
        """
        Possible values are `phase_start` or `automatic`. If `phase_start` then billing cycle anchor of the subscription is set to the start of the phase when entering the phase. If `automatic` then the billing cycle anchor is automatically modified as needed when entering the phase. For more information, see the billing cycle [documentation](https://docs.stripe.com/billing/subscriptions/billing-cycle).
        """
        billing_thresholds: Optional[BillingThresholds]
        """
        Define thresholds at which an invoice will be sent, and the subscription advanced to a new billing period
        """
        collection_method: Optional[
            Union[Literal["charge_automatically", "send_invoice"], str]
        ]
        """
        Either `charge_automatically`, or `send_invoice`. When charging automatically, Stripe will attempt to pay the underlying subscription at the end of each billing cycle using the default source attached to the customer. When sending an invoice, Stripe will email your customer an invoice with payment instructions and mark the subscription as `active`.
        """
        currency: str
        """
        Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
        """
        default_payment_method: Optional[ExpandableField["PaymentMethod"]]
        """
        ID of the default payment method for the subscription schedule. It must belong to the customer associated with the subscription schedule. If not set, invoices will use the default payment method in the customer's invoice settings.
        """
        default_tax_rates: Optional[List["TaxRate"]]
        """
        The default tax rates to apply to the subscription during this phase of the subscription schedule.
        """
        description: Optional[str]
        """
        Subscription description, meant to be displayable to the customer. Use this field to optionally store an explanation of the subscription for rendering in Stripe surfaces and certain local payment methods UIs.
        """
        discounts: List[Discount]
        """
        The stackable discounts that will be applied to the subscription on this phase. Subscription item discounts are applied before subscription discounts.
        """
        effective_at: Optional[
            Union[Literal["billing_period_start", "phase_start"], str]
        ]
        """
        Configures how the subscription schedule handles billing for phase transitions. Possible values are `phase_start` (default) or `billing_period_start`. `phase_start` bills based on the current state of the subscription, ignoring changes scheduled in future phases. `billing_period_start` bills predictively for upcoming phase transitions within the current billing cycle, including pricing changes and service period adjustments that will occur before the next invoice.
        """
        end_date: int
        """
        The end of this phase of the subscription schedule.
        """
        invoice_settings: Optional[InvoiceSettings]
        """
        The invoice settings applicable during this phase.
        """
        items: List[Item]
        """
        Subscription items to configure the subscription to during this phase of the subscription schedule.
        """
        metadata: Optional[UntypedStripeObject[str]]
        """
        Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to a phase. Metadata on a schedule's phase will update the underlying subscription's `metadata` when the phase is entered. Updating the underlying subscription's `metadata` directly will not affect the current phase's `metadata`.
        """
        on_behalf_of: Optional[ExpandableField["Account"]]
        """
        The account (if any) the charge was made on behalf of for charges associated with the schedule's subscription. See the Connect documentation for details.
        """
        pause_collection: Optional[PauseCollection]
        """
        If specified, payment collection for this subscription will be paused. Note that the subscription status will be unchanged and will not be updated to `paused`. Learn more about [pausing collection](https://docs.stripe.com/billing/subscriptions/pause-payment).
        """
        proration_behavior: Union[
            Literal["always_invoice", "create_prorations", "none"], str
        ]
        """
        When transitioning phases, controls how prorations are handled (if any). Possible values are `create_prorations`, `none`, and `always_invoice`.
        """
        start_date: int
        """
        The start of this phase of the subscription schedule.
        """
        transfer_data: Optional[TransferData]
        """
        The account (if any) the associated subscription's payments will be attributed to for tax reporting, and where funds from each payment will be transferred to for each of the subscription's invoices.
        """
        trial: Optional[bool]
        """
        If set to true the entire phase is counted as a trial and the customer will not be charged for any fees.
        """
        trial_continuation: Optional[Union[Literal["continue", "none"], str]]
        """
        Specify behavior of the trial when crossing schedule phase boundaries
        """
        trial_end: Optional[int]
        """
        When the trial ends within the phase.
        """
        trial_settings: Optional[TrialSettings]
        """
        Settings related to any trials on the subscription during this phase.
        """
        _inner_class_types = {
            "add_invoice_items": AddInvoiceItem,
            "automatic_tax": AutomaticTax,
            "billing_thresholds": BillingThresholds,
            "discounts": Discount,
            "invoice_settings": InvoiceSettings,
            "items": Item,
            "pause_collection": PauseCollection,
            "transfer_data": TransferData,
            "trial_settings": TrialSettings,
        }

    class Prebilling(StripeObject):
        invoice: ExpandableField["Invoice"]
        """
        ID of the prebilling invoice.
        """
        period_end: int
        """
        The end of the last period for which the invoice pre-bills.
        """
        period_start: int
        """
        The start of the first period for which the invoice pre-bills.
        """
        update_behavior: Optional[Union[Literal["prebill", "reset"], str]]
        """
        Whether to cancel or preserve `prebilling` if the subscription is updated during the prebilled period.
        """

    application: Optional[ExpandableField["Application"]]
    """
    ID of the Connect Application that created the schedule.
    """
    billing_behavior: Optional[
        Union[Literal["prorate_on_next_phase", "prorate_up_front"], str]
    ]
    """
    Configures when the subscription schedule generates prorations for phase transitions. Possible values are `prorate_on_next_phase` or `prorate_up_front` with the default being `prorate_on_next_phase`. `prorate_on_next_phase` will apply phase changes and generate prorations at transition time. `prorate_up_front` will bill for all phases within the current billing cycle up front.
    """
    billing_mode: BillingMode
    """
    The billing mode of the subscription.
    """
    billing_schedules: Optional[List[BillingSchedule]]
    """
    Billing schedules for this subscription schedule.
    """
    canceled_at: Optional[int]
    """
    Time at which the subscription schedule was canceled. Measured in seconds since the Unix epoch.
    """
    completed_at: Optional[int]
    """
    Time at which the subscription schedule was completed. Measured in seconds since the Unix epoch.
    """
    created: int
    """
    Time at which the object was created. Measured in seconds since the Unix epoch.
    """
    current_phase: Optional[CurrentPhase]
    """
    Object representing the start and end dates for the current phase of the subscription schedule, if it is `active`.
    """
    customer: ExpandableField["Customer"]
    """
    ID of the customer who owns the subscription schedule.
    """
    customer_account: Optional[str]
    """
    ID of the account who owns the subscription schedule.
    """
    default_settings: DefaultSettings
    end_behavior: Union[Literal["cancel", "none", "release", "renew"], str]
    """
    Behavior of the subscription schedule and underlying subscription when it ends. Possible values are `release` or `cancel` with the default being `release`. `release` will end the subscription schedule and keep the underlying subscription running. `cancel` will end the subscription schedule and cancel the underlying subscription.
    """
    id: str
    """
    Unique identifier for the object.
    """
    last_price_migration_error: Optional[LastPriceMigrationError]
    """
    Details of the most recent price migration that failed for the subscription schedule.
    """
    latest_invoice: Optional[ExpandableField["Invoice"]]
    """
    The most recent invoice this subscription schedule has generated.
    """
    livemode: bool
    """
    If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.
    """
    metadata: Optional[UntypedStripeObject[str]]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an object. This can be useful for storing additional information about the object in a structured format.
    """
    object: Literal["subscription_schedule"]
    """
    String representing the object's type. Objects of the same type share the same value.
    """
    pause_schedules: List[PauseSchedule]
    """
    The pause schedules for this subscription schedule.
    """
    phases: List[Phase]
    """
    Configuration for the subscription schedule's phases.
    """
    prebilling: Optional[Prebilling]
    """
    Time period and invoice for a Subscription billed in advance.
    """
    released_at: Optional[int]
    """
    Time at which the subscription schedule was released. Measured in seconds since the Unix epoch.
    """
    released_subscription: Optional[str]
    """
    ID of the subscription once managed by the subscription schedule (if it is released).
    """
    status: Union[
        Literal["active", "canceled", "completed", "not_started", "released"],
        str,
    ]
    """
    The present status of the subscription schedule. Possible values are `not_started`, `active`, `completed`, `released`, and `canceled`. You can read more about the different states in our [behavior guide](https://docs.stripe.com/billing/subscriptions/subscription-schedules).
    """
    subscription: Optional[ExpandableField["Subscription"]]
    """
    ID of the subscription managed by the subscription schedule.
    """
    test_clock: Optional[ExpandableField["TestClock"]]
    """
    ID of the test clock this subscription schedule belongs to.
    """

    @classmethod
    def _cls_amend(
        cls,
        schedule: str,
        /,
        **params: Unpack["SubscriptionScheduleAmendParams"],
    ) -> "SubscriptionSchedule":
        """
        Amends an existing subscription schedule.
        """
        return cast(
            "SubscriptionSchedule",
            cls._static_request(
                "post",
                "/v1/subscription_schedules/{schedule}/amend".format(
                    schedule=sanitize_id(schedule)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def amend(
        schedule: str, /, **params: Unpack["SubscriptionScheduleAmendParams"]
    ) -> "SubscriptionSchedule":
        """
        Amends an existing subscription schedule.
        """
        ...

    @overload
    def amend(
        self, **params: Unpack["SubscriptionScheduleAmendParams"]
    ) -> "SubscriptionSchedule":
        """
        Amends an existing subscription schedule.
        """
        ...

    @class_method_variant("_cls_amend")
    def amend(
        self, **params: Unpack["SubscriptionScheduleAmendParams"]
    ) -> "SubscriptionSchedule":
        """
        Amends an existing subscription schedule.
        """
        return cast(
            "SubscriptionSchedule",
            self._request(
                "post",
                "/v1/subscription_schedules/{schedule}/amend".format(
                    schedule=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_amend_async(
        cls,
        schedule: str,
        /,
        **params: Unpack["SubscriptionScheduleAmendParams"],
    ) -> "SubscriptionSchedule":
        """
        Amends an existing subscription schedule.
        """
        return cast(
            "SubscriptionSchedule",
            await cls._static_request_async(
                "post",
                "/v1/subscription_schedules/{schedule}/amend".format(
                    schedule=sanitize_id(schedule)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def amend_async(
        schedule: str, /, **params: Unpack["SubscriptionScheduleAmendParams"]
    ) -> "SubscriptionSchedule":
        """
        Amends an existing subscription schedule.
        """
        ...

    @overload
    async def amend_async(
        self, **params: Unpack["SubscriptionScheduleAmendParams"]
    ) -> "SubscriptionSchedule":
        """
        Amends an existing subscription schedule.
        """
        ...

    @class_method_variant("_cls_amend_async")
    async def amend_async(
        self, **params: Unpack["SubscriptionScheduleAmendParams"]
    ) -> "SubscriptionSchedule":
        """
        Amends an existing subscription schedule.
        """
        return cast(
            "SubscriptionSchedule",
            await self._request_async(
                "post",
                "/v1/subscription_schedules/{schedule}/amend".format(
                    schedule=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def _cls_cancel(
        cls,
        schedule: str,
        /,
        **params: Unpack["SubscriptionScheduleCancelParams"],
    ) -> "SubscriptionSchedule":
        """
        Cancels a subscription schedule and its associated subscription immediately (if the subscription schedule has an active subscription). A subscription schedule can only be canceled if its status is not_started or active.
        """
        return cast(
            "SubscriptionSchedule",
            cls._static_request(
                "post",
                "/v1/subscription_schedules/{schedule}/cancel".format(
                    schedule=sanitize_id(schedule)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def cancel(
        schedule: str, /, **params: Unpack["SubscriptionScheduleCancelParams"]
    ) -> "SubscriptionSchedule":
        """
        Cancels a subscription schedule and its associated subscription immediately (if the subscription schedule has an active subscription). A subscription schedule can only be canceled if its status is not_started or active.
        """
        ...

    @overload
    def cancel(
        self, **params: Unpack["SubscriptionScheduleCancelParams"]
    ) -> "SubscriptionSchedule":
        """
        Cancels a subscription schedule and its associated subscription immediately (if the subscription schedule has an active subscription). A subscription schedule can only be canceled if its status is not_started or active.
        """
        ...

    @class_method_variant("_cls_cancel")
    def cancel(
        self, **params: Unpack["SubscriptionScheduleCancelParams"]
    ) -> "SubscriptionSchedule":
        """
        Cancels a subscription schedule and its associated subscription immediately (if the subscription schedule has an active subscription). A subscription schedule can only be canceled if its status is not_started or active.
        """
        return cast(
            "SubscriptionSchedule",
            self._request(
                "post",
                "/v1/subscription_schedules/{schedule}/cancel".format(
                    schedule=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_cancel_async(
        cls,
        schedule: str,
        /,
        **params: Unpack["SubscriptionScheduleCancelParams"],
    ) -> "SubscriptionSchedule":
        """
        Cancels a subscription schedule and its associated subscription immediately (if the subscription schedule has an active subscription). A subscription schedule can only be canceled if its status is not_started or active.
        """
        return cast(
            "SubscriptionSchedule",
            await cls._static_request_async(
                "post",
                "/v1/subscription_schedules/{schedule}/cancel".format(
                    schedule=sanitize_id(schedule)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def cancel_async(
        schedule: str, /, **params: Unpack["SubscriptionScheduleCancelParams"]
    ) -> "SubscriptionSchedule":
        """
        Cancels a subscription schedule and its associated subscription immediately (if the subscription schedule has an active subscription). A subscription schedule can only be canceled if its status is not_started or active.
        """
        ...

    @overload
    async def cancel_async(
        self, **params: Unpack["SubscriptionScheduleCancelParams"]
    ) -> "SubscriptionSchedule":
        """
        Cancels a subscription schedule and its associated subscription immediately (if the subscription schedule has an active subscription). A subscription schedule can only be canceled if its status is not_started or active.
        """
        ...

    @class_method_variant("_cls_cancel_async")
    async def cancel_async(
        self, **params: Unpack["SubscriptionScheduleCancelParams"]
    ) -> "SubscriptionSchedule":
        """
        Cancels a subscription schedule and its associated subscription immediately (if the subscription schedule has an active subscription). A subscription schedule can only be canceled if its status is not_started or active.
        """
        return cast(
            "SubscriptionSchedule",
            await self._request_async(
                "post",
                "/v1/subscription_schedules/{schedule}/cancel".format(
                    schedule=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def create(
        cls, **params: Unpack["SubscriptionScheduleCreateParams"]
    ) -> "SubscriptionSchedule":
        """
        Creates a new subscription schedule object. Each customer can have up to 500 active or scheduled subscriptions.
        """
        return cast(
            "SubscriptionSchedule",
            cls._static_request(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    @classmethod
    async def create_async(
        cls, **params: Unpack["SubscriptionScheduleCreateParams"]
    ) -> "SubscriptionSchedule":
        """
        Creates a new subscription schedule object. Each customer can have up to 500 active or scheduled subscriptions.
        """
        return cast(
            "SubscriptionSchedule",
            await cls._static_request_async(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    @classmethod
    def list(
        cls, **params: Unpack["SubscriptionScheduleListParams"]
    ) -> ListObject["SubscriptionSchedule"]:
        """
        Retrieves the list of your subscription schedules.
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
        cls, **params: Unpack["SubscriptionScheduleListParams"]
    ) -> ListObject["SubscriptionSchedule"]:
        """
        Retrieves the list of your subscription schedules.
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
    def modify(
        cls, id: str, /, **params: Unpack["SubscriptionScheduleModifyParams"]
    ) -> "SubscriptionSchedule":
        """
        Updates an existing subscription schedule.
        """
        url = "%s/%s" % (cls.class_url(), sanitize_id(id))
        return cast(
            "SubscriptionSchedule",
            cls._static_request(
                "post",
                url,
                params=params,
            ),
        )

    @classmethod
    async def modify_async(
        cls, id: str, /, **params: Unpack["SubscriptionScheduleModifyParams"]
    ) -> "SubscriptionSchedule":
        """
        Updates an existing subscription schedule.
        """
        url = "%s/%s" % (cls.class_url(), sanitize_id(id))
        return cast(
            "SubscriptionSchedule",
            await cls._static_request_async(
                "post",
                url,
                params=params,
            ),
        )

    @classmethod
    def _cls_release(
        cls,
        schedule: str,
        /,
        **params: Unpack["SubscriptionScheduleReleaseParams"],
    ) -> "SubscriptionSchedule":
        """
        Releases the subscription schedule immediately, which will stop scheduling of its phases, but leave any existing subscription in place. A schedule can only be released if its status is not_started or active. If the subscription schedule is currently associated with a subscription, releasing it will remove its subscription property and set the subscription's ID to the released_subscription property.
        """
        return cast(
            "SubscriptionSchedule",
            cls._static_request(
                "post",
                "/v1/subscription_schedules/{schedule}/release".format(
                    schedule=sanitize_id(schedule)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def release(
        schedule: str, /, **params: Unpack["SubscriptionScheduleReleaseParams"]
    ) -> "SubscriptionSchedule":
        """
        Releases the subscription schedule immediately, which will stop scheduling of its phases, but leave any existing subscription in place. A schedule can only be released if its status is not_started or active. If the subscription schedule is currently associated with a subscription, releasing it will remove its subscription property and set the subscription's ID to the released_subscription property.
        """
        ...

    @overload
    def release(
        self, **params: Unpack["SubscriptionScheduleReleaseParams"]
    ) -> "SubscriptionSchedule":
        """
        Releases the subscription schedule immediately, which will stop scheduling of its phases, but leave any existing subscription in place. A schedule can only be released if its status is not_started or active. If the subscription schedule is currently associated with a subscription, releasing it will remove its subscription property and set the subscription's ID to the released_subscription property.
        """
        ...

    @class_method_variant("_cls_release")
    def release(
        self, **params: Unpack["SubscriptionScheduleReleaseParams"]
    ) -> "SubscriptionSchedule":
        """
        Releases the subscription schedule immediately, which will stop scheduling of its phases, but leave any existing subscription in place. A schedule can only be released if its status is not_started or active. If the subscription schedule is currently associated with a subscription, releasing it will remove its subscription property and set the subscription's ID to the released_subscription property.
        """
        return cast(
            "SubscriptionSchedule",
            self._request(
                "post",
                "/v1/subscription_schedules/{schedule}/release".format(
                    schedule=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_release_async(
        cls,
        schedule: str,
        /,
        **params: Unpack["SubscriptionScheduleReleaseParams"],
    ) -> "SubscriptionSchedule":
        """
        Releases the subscription schedule immediately, which will stop scheduling of its phases, but leave any existing subscription in place. A schedule can only be released if its status is not_started or active. If the subscription schedule is currently associated with a subscription, releasing it will remove its subscription property and set the subscription's ID to the released_subscription property.
        """
        return cast(
            "SubscriptionSchedule",
            await cls._static_request_async(
                "post",
                "/v1/subscription_schedules/{schedule}/release".format(
                    schedule=sanitize_id(schedule)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def release_async(
        schedule: str, /, **params: Unpack["SubscriptionScheduleReleaseParams"]
    ) -> "SubscriptionSchedule":
        """
        Releases the subscription schedule immediately, which will stop scheduling of its phases, but leave any existing subscription in place. A schedule can only be released if its status is not_started or active. If the subscription schedule is currently associated with a subscription, releasing it will remove its subscription property and set the subscription's ID to the released_subscription property.
        """
        ...

    @overload
    async def release_async(
        self, **params: Unpack["SubscriptionScheduleReleaseParams"]
    ) -> "SubscriptionSchedule":
        """
        Releases the subscription schedule immediately, which will stop scheduling of its phases, but leave any existing subscription in place. A schedule can only be released if its status is not_started or active. If the subscription schedule is currently associated with a subscription, releasing it will remove its subscription property and set the subscription's ID to the released_subscription property.
        """
        ...

    @class_method_variant("_cls_release_async")
    async def release_async(
        self, **params: Unpack["SubscriptionScheduleReleaseParams"]
    ) -> "SubscriptionSchedule":
        """
        Releases the subscription schedule immediately, which will stop scheduling of its phases, but leave any existing subscription in place. A schedule can only be released if its status is not_started or active. If the subscription schedule is currently associated with a subscription, releasing it will remove its subscription property and set the subscription's ID to the released_subscription property.
        """
        return cast(
            "SubscriptionSchedule",
            await self._request_async(
                "post",
                "/v1/subscription_schedules/{schedule}/release".format(
                    schedule=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def retrieve(
        cls, id: str, **params: Unpack["SubscriptionScheduleRetrieveParams"]
    ) -> "SubscriptionSchedule":
        """
        Retrieves the details of an existing subscription schedule. You only need to supply the unique subscription schedule identifier that was returned upon subscription schedule creation.
        """
        instance = cls(id, **params)
        instance.refresh()
        return instance

    @classmethod
    async def retrieve_async(
        cls, id: str, **params: Unpack["SubscriptionScheduleRetrieveParams"]
    ) -> "SubscriptionSchedule":
        """
        Retrieves the details of an existing subscription schedule. You only need to supply the unique subscription schedule identifier that was returned upon subscription schedule creation.
        """
        instance = cls(id, **params)
        await instance.refresh_async()
        return instance

    _inner_class_types = {
        "billing_mode": BillingMode,
        "billing_schedules": BillingSchedule,
        "current_phase": CurrentPhase,
        "default_settings": DefaultSettings,
        "last_price_migration_error": LastPriceMigrationError,
        "pause_schedules": PauseSchedule,
        "phases": Phase,
        "prebilling": Prebilling,
    }

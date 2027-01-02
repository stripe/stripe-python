# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from decimal import Decimal
from stripe._stripe_object import UntypedStripeObject
from typing import Dict, List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class ContractCreateParams(TypedDict):
    billing_cycle_anchor: NotRequired["ContractCreateParamsBillingCycleAnchor"]
    """
    The reference time that sets the billing times of the contract's recurring prices. For example, use `{type:
    "config", config: {day_of_month: 1}}` to bill on the first day of each month. If you omit it, each recurring price
    term bills from its own start time. The anchor applies to all `recurring_price` terms of the contract.
    """
    billing_settings: NotRequired["ContractCreateParamsBillingSettings"]
    """
    Customize how Stripe calculates and collects the contract's invoices. All settings are optional. If you omit
    `collection_method`, Stripe charges the customer's payment method automatically (`charge_automatically`). Settings
    that you omit fall back to the defaults of the customer and your account, where they apply. If you omit `tax`,
    Stripe doesn't calculate tax (`off`).
    """
    contract_number: str
    """
    Your own reference number for the contract, for example `C-2026-0001`. It must be unique among your `draft` and
    `active` contracts. When a contract ends or is canceled, you can use its number again. Maximum length of 200
    characters.
    """
    currency: str
    """
    Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase, for example
    `usd`. All prices on the contract must support this currency. You can't change it later.
    """
    customer: str
    """
    The contract's customer ID, for example `cus_123`.
    """
    include: NotRequired[
        List[Union[Literal["billing_settings", "terms"], str]]
    ]
    """
    Extra data to add to the response. The response doesn't contain the contract's terms or billing settings unless you
    include them. For example, pass `include: ["terms"]` to get the terms.
    """
    metadata: NotRequired["Dict[str, str]|UntypedStripeObject[str]"]
    """
    Set of [key-value pairs](https://docs.stripe.com/docs/api/metadata) that you can attach to an object.
    """
    terms: NotRequired[List["ContractCreateParamsTerm"]]
    """
    The terms of the agreement. Each term is one part of the deal. For example, to bill 50 seats at a monthly price for
    one year with 20% off the first three months, send two terms: a `recurring_price` term with a `quantity` of `"50"`
    that ends one year after it starts, and a `pricing_override` term of type `multiply` with a `factor` of `"0.8"`
    that ends three months after it starts. You can add, change, and remove terms later with the Update contract
    endpoint.
    """


class ContractCreateParamsBillingCycleAnchor(TypedDict):
    config: NotRequired["ContractCreateParamsBillingCycleAnchorConfig"]
    """
    Calendar values for the anchor, for example `{day_of_month: 1}` to bill on the first day of each month. Required
    when `type` is `config`.
    """
    timestamp: NotRequired[str]
    """
    The exact anchor time. It must be within one billing interval of the contract's start. Required when `type` is
    `timestamp`.
    """
    type: Literal["config", "timestamp"]
    """
    How you set the anchor: `timestamp` for an exact time, or `config` for calendar values.
    """


class ContractCreateParamsBillingCycleAnchorConfig(TypedDict):
    day_of_month: int
    """
    The day of the month to bill on, from 1 to 31. In months with fewer days, Stripe bills on the last day of the
    month. For example, `31` bills on February 28 in a non-leap year.
    """
    hour: NotRequired[int]
    """
    The hour of the day to bill at, from 0 to 23, in UTC.
    """
    minute: NotRequired[int]
    """
    The minute of the hour to bill at, from 0 to 59.
    """
    month_of_year: NotRequired[int]
    """
    The month of the year to bill on, from 1 (January) to 12 (December). Use this for yearly prices.
    """
    second: NotRequired[int]
    """
    The second of the minute to bill at, from 0 to 59.
    """


class ContractCreateParamsBillingSettings(TypedDict):
    collection_method: NotRequired[
        Literal["charge_automatically", "send_invoice"]
    ]
    """
    How Stripe collects payment. With `charge_automatically`, Stripe charges the customer's payment method, so the
    contract or the customer must have a default payment method. With `send_invoice`, Stripe emails the invoice and the
    customer pays it by the due date. Defaults to `charge_automatically`.
    """
    default_payment_method: NotRequired[str]
    """
    The ID of the payment method to charge for the contract's invoices, for example `pm_123`. It must belong to the
    contract's customer. If you omit it, Stripe uses the customer's default payment method.
    """
    invoice_time_until_due: NotRequired[
        "ContractCreateParamsBillingSettingsInvoiceTimeUntilDue"
    ]
    """
    How long the customer has to pay an invoice before it's past due. For example, `{interval: "day", interval_count:
    30}` gives the customer 30 days. You can set this only when `collection_method` is `send_invoice`.
    """
    payment_method_configuration: NotRequired[str]
    """
    The ID of a payment method configuration, for example `pmc_123`. It controls which payment methods the customer can
    use to pay invoices.
    """
    tax: NotRequired["ContractCreateParamsBillingSettingsTax"]
    """
    How Stripe calculates tax on the contract's invoices. For example, use `{type: "automatic"}` to let Stripe Tax
    calculate tax. Defaults to `off` when omitted.
    """


class ContractCreateParamsBillingSettingsInvoiceTimeUntilDue(TypedDict):
    interval: Literal["day", "month", "week", "year"]
    """
    The unit of time: `day`, `week`, `month`, or `year`.
    """
    interval_count: int
    """
    The number of units. For example, `30` with an `interval` of `day` is 30 days.
    """


class ContractCreateParamsBillingSettingsTax(TypedDict):
    type: Literal["automatic", "off"]
    """
    How Stripe calculates tax. Use `automatic` to let Stripe Tax calculate tax based on the customer's information.
    """


class ContractCreateParamsTerm(TypedDict):
    lookup_key: NotRequired[str]
    """
    Your own unique name for the term, for example `platform_fee`. It must be unique among all terms on the contract.
    You can use it instead of the term ID to refer to the term in later requests, such as in an `update_term` action or
    in pricing override `criteria`. You can't change it after you create the term.
    """
    metadata: NotRequired["Dict[str, str]|UntypedStripeObject[str]"]
    """
    Set of [key-value pairs](https://docs.stripe.com/docs/api/metadata) that you can attach to an object.
    """
    pricing_override: NotRequired["ContractCreateParamsTermPricingOverride"]
    """
    Details of the pricing override. Required when `type` is `pricing_override`.
    """
    recurring_price: NotRequired["ContractCreateParamsTermRecurringPrice"]
    """
    Details of the recurring price. Required when `type` is `recurring_price`.
    """
    scheduled_fee: NotRequired["ContractCreateParamsTermScheduledFee"]
    """
    Details of the scheduled fee. Required when `type` is `scheduled_fee`.
    """
    time_commitment: NotRequired["ContractCreateParamsTermTimeCommitment"]
    """
    Required when `type` is `time_commitment`.
    """
    type: Union[
        Literal[
            "pricing_override",
            "recurring_price",
            "scheduled_fee",
            "time_commitment",
        ],
        str,
    ]
    """
    The kind of term. You must also send the attribute with the same name. For example, if `type` is `scheduled_fee`,
    send `scheduled_fee`. You can't change it after you create the term.
    """


class ContractCreateParamsTermPricingOverride(TypedDict):
    criteria: NotRequired[
        List["ContractCreateParamsTermPricingOverrideCriterion"]
    ]
    """
    Rules that choose which terms the override applies to. For example, `[{type: "include", terms: [{type:
    "lookup_key", lookup_key: "seats"}]}]` applies the override to the term with the lookup key `seats` only. If you
    omit it, the override applies to all `recurring_price` and `scheduled_fee` terms on the contract. You can't change
    it after you create the term.
    """
    ends_at: NotRequired["ContractCreateParamsTermPricingOverrideEndsAt"]
    """
    When the override stops changing prices. For example, to give a discount for the first three months, set a
    timestamp three months after `starts_at`. If you omit it, the override is open-ended.
    """
    multiply: NotRequired["ContractCreateParamsTermPricingOverrideMultiply"]
    """
    How much to multiply the price by. Required when `type` is `multiply`. You can't change it after you create the
    term.
    """
    overwrite: NotRequired["ContractCreateParamsTermPricingOverrideOverwrite"]
    """
    The new price. Required when `type` is `overwrite`. You can't change it after you create the term.
    """
    priority: NotRequired[int]
    """
    Decides which override wins when more than one override applies to the same term at the same time. Lower numbers
    win, so `1` wins over `50`. Must be from 0 to 100. If you omit it, Stripe treats the override as having the lowest
    priority: it loses to any override that has a priority. Overrides don't combine: only the winning override changes
    the price. You can't change it after you create the term.
    """
    starts_at: "ContractCreateParamsTermPricingOverrideStartsAt"
    """
    When the override starts to change prices. Use `now` or `timestamp`.
    """
    type: Union[Literal["multiply", "overwrite"], str]
    """
    How the override changes the price: `multiply` or `overwrite`. You must also send the attribute with the same name.
    You can't change it after you create the term.
    """


class ContractCreateParamsTermPricingOverrideCriterion(TypedDict):
    terms: NotRequired[
        List["ContractCreateParamsTermPricingOverrideCriterionTerm"]
    ]
    """
    The terms that the rule names, by ID or `lookup_key`. For example, `[{type: "lookup_key", lookup_key: "seats"}]`.
    Each entry must name a `recurring_price` or `scheduled_fee` term. A pricing override can't apply to another pricing
    override. If you omit it, the rule selects all `recurring_price` and `scheduled_fee` terms.
    """
    type: Union[Literal["exclude", "include"], str]
    """
    Whether the rule selects terms (`include`) or removes them from the selection (`exclude`).
    """


class ContractCreateParamsTermPricingOverrideCriterionTerm(TypedDict):
    id: NotRequired[str]
    """
    The ID of the term, for example `ctrm_123`. Required when `type` is `id`.
    """
    lookup_key: NotRequired[str]
    """
    The `lookup_key` of the term, for example `seats`. Required when `type` is `lookup_key`.
    """
    type: Literal["id", "lookup_key"]
    """
    How you identify the term: `id` or `lookup_key`.
    """


class ContractCreateParamsTermPricingOverrideEndsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The end time. The term stops immediately before this time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["never", "now", "timestamp"], str]
    """
    How to set the end time. Use `timestamp` to end at a specific time, `now` to end at the current time, or `never`
    for no end date.
    """


class ContractCreateParamsTermPricingOverrideMultiply(TypedDict):
    factor: Decimal
    """
    The number to multiply the original price by, as a decimal string. For example, `"0.85"` gives 15% off, `"1.1"`
    adds 10%, and `"0"` makes the item free. Must not be negative.
    """


class ContractCreateParamsTermPricingOverrideOverwrite(TypedDict):
    billing_scheme: NotRequired[Literal["per_unit", "tiered"]]
    """
    How the new price calculates the amount. With `per_unit`, each unit costs `unit_amount_decimal`. With `tiered`, the
    price depends on the quantity, as set in `tiers`.
    """
    tiers: NotRequired[
        List["ContractCreateParamsTermPricingOverrideOverwriteTier"]
    ]
    """
    The price tiers, from the lowest quantity to the highest. Leave out `up_to` on the last tier.
    """
    tiers_mode: NotRequired[Literal["graduated", "volume"]]
    """
    How Stripe uses `tiers`: `graduated` or `volume`. Required when `billing_scheme` is `tiered`. For more information,
    see [tiered pricing](https://docs.stripe.com/docs/subscriptions/pricing-models/tiered-pricing).
    """
    unit_amount_decimal: NotRequired[Decimal]
    """
    The new price of one unit in the smallest currency unit, as a decimal string. For example, `"1500"` in `usd` is
    $15.00 per unit. Must not be negative.
    """


class ContractCreateParamsTermPricingOverrideOverwriteTier(TypedDict):
    flat_amount_decimal: NotRequired[Decimal]
    """
    A fixed amount for the tier in the smallest currency unit, as a decimal string. With `graduated`, Stripe adds the
    flat amount of each tier that the quantity reaches. With `volume`, Stripe adds only the flat amount of the selected
    tier. Must not be negative.
    """
    unit_amount_decimal: NotRequired[Decimal]
    """
    The price of each unit in this tier in the smallest currency unit, as a decimal string. Must not be negative.
    """
    up_to: NotRequired[int]
    """
    The largest quantity in this tier, as a positive whole number. The tier includes this quantity. Leave it out on the
    last tier, which has no upper limit.
    """


class ContractCreateParamsTermPricingOverrideStartsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The start time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["now", "timestamp"], str]
    """
    How to set the start time. Use `now` to start at the current time, or `timestamp` to start at a specific time.
    """


class ContractCreateParamsTermRecurringPrice(TypedDict):
    ends_at: NotRequired["ContractCreateParamsTermRecurringPriceEndsAt"]
    """
    When the term ends. If you omit it, the term is open-ended and continues until you manually end it or cancel the
    contract.
    """
    price: str
    """
    The ID of a recurring price, for example `price_123`. The price sets the amount and the billing interval, such as
    $20 per seat each month. The price must support the contract's currency. You can't change the price after you
    create the term. To bill a different price, add a new term and end this one.
    """
    quantity: NotRequired[Decimal]
    """
    The number of units, for example `"50"` for 50 seats. Defaults to `"1"`.
    """
    starts_at: "ContractCreateParamsTermRecurringPriceStartsAt"
    """
    When the term starts. Use `now` to start at the current time, or `timestamp` to start at a specific time.
    """


class ContractCreateParamsTermRecurringPriceEndsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The end time. The term stops immediately before this time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["never", "now", "timestamp"], str]
    """
    How to set the end time. Use `timestamp` to end at a specific time, `now` to end at the current time, or `never`
    for no end date.
    """


class ContractCreateParamsTermRecurringPriceStartsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The start time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["now", "timestamp"], str]
    """
    How to set the start time. Use `now` to start at the current time, or `timestamp` to start at a specific time.
    """


class ContractCreateParamsTermScheduledFee(TypedDict):
    bill_schedule: "ContractCreateParamsTermScheduledFeeBillSchedule"
    """
    The payments of the fee, with the amount and bill time of each.
    """
    product: str
    """
    The ID of the product to bill, for example `prod_123`. You can't change the product after you create the term.
    """
    service_period: NotRequired[
        "ContractCreateParamsTermScheduledFeeServicePeriod"
    ]
    """
    The period that the fee pays for, for example the year of onboarding support that a setup fee covers. Stripe shows
    this period on the invoice and uses it for revenue recognition.
    """


class ContractCreateParamsTermScheduledFeeBillSchedule(TypedDict):
    custom: NotRequired[
        List["ContractCreateParamsTermScheduledFeeBillScheduleCustom"]
    ]
    """
    The payments, from 1 to 10. Each payment has an amount and a bill time.
    """
    type: Union[Literal["custom"], str]
    """
    The kind of schedule. Use `custom` and list each payment in `custom`.
    """


class ContractCreateParamsTermScheduledFeeBillScheduleCustom(TypedDict):
    bill_at: "ContractCreateParamsTermScheduledFeeBillScheduleCustomBillAt"
    """
    When Stripe bills this payment. Use type `now` to bill at the current time, or provide a specific timestamp.
    Stripe sets the time once per request, so a retry with the same idempotency key keeps the same time.
    """
    quantity: NotRequired[Decimal]
    """
    The number of units, as a decimal string. Must be greater than zero. Defaults to `"1"`.
    """
    unit_amount_decimal: Decimal
    """
    The price of one unit in the smallest currency unit, as a decimal string. For example, `"250000"` in `usd` is
    $2,500.00. Must be greater than zero.
    """


class ContractCreateParamsTermScheduledFeeBillScheduleCustomBillAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The timestamp at which the entry should be billed. Required if `type` is `timestamp`.
    """
    type: Union[Literal["now", "timestamp"], str]
    """
    How to set the bill time. Use `now` to bill at the current time, or `timestamp` to bill at a specific time.
    """


class ContractCreateParamsTermScheduledFeeServicePeriod(TypedDict):
    ends_at: "ContractCreateParamsTermScheduledFeeServicePeriodEndsAt"
    """
    The exclusive end of the service period. Must be after `starts_at`.
    """
    starts_at: "ContractCreateParamsTermScheduledFeeServicePeriodStartsAt"
    """
    The inclusive start of the service period.
    """


class ContractCreateParamsTermScheduledFeeServicePeriodEndsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The start time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["now", "timestamp"], str]
    """
    How to set the start time. Use `now` to start at the current time, or `timestamp` to start at a specific time.
    """


class ContractCreateParamsTermScheduledFeeServicePeriodStartsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The start time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["now", "timestamp"], str]
    """
    How to set the start time. Use `now` to start at the current time, or `timestamp` to start at a specific time.
    """


class ContractCreateParamsTermTimeCommitment(TypedDict):
    ends_at: NotRequired["ContractCreateParamsTermTimeCommitmentEndsAt"]
    """
    When the commitment ends. Omission means no end.
    """
    notice_period: NotRequired[
        "ContractCreateParamsTermTimeCommitmentNoticePeriod"
    ]
    """
    Required when `type` is `notice_period`.
    """
    recurring_interval: NotRequired[
        "ContractCreateParamsTermTimeCommitmentRecurringInterval"
    ]
    """
    Required when `type` is `recurring_interval`.
    """
    starts_at: "ContractCreateParamsTermTimeCommitmentStartsAt"
    """
    When the commitment starts.
    """
    type: Union[
        Literal[
            "billing_period",
            "full_term",
            "notice_period",
            "recurring_interval",
        ],
        str,
    ]
    """
    The type of cancellation restriction to impose.
    """


class ContractCreateParamsTermTimeCommitmentEndsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The end timestamp. Required only when `type` is `timestamp`.
    """
    type: Union[Literal["never", "timestamp"], str]
    """
    The type of `ends_at`.
    """


class ContractCreateParamsTermTimeCommitmentNoticePeriod(TypedDict):
    interval: Literal["day", "month", "week", "year"]
    """
    The interval type of notice period commitment.
    """
    interval_count: NotRequired[int]
    """
    The number of intervals in the notice period. Defaults to 1 when omitted.
    """


class ContractCreateParamsTermTimeCommitmentRecurringInterval(TypedDict):
    interval: Literal["day", "month", "week", "year"]
    """
    The interval type of recurring interval commitment.
    """
    interval_count: NotRequired[int]
    """
    The number of intervals in the recurring interval. Defaults to 1 when omitted.
    """


class ContractCreateParamsTermTimeCommitmentStartsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The start timestamp. Required only when `type` is `timestamp`.
    """
    type: Union[Literal["activation", "now", "timestamp"], str]
    """
    The type of `starts_at`.
    """

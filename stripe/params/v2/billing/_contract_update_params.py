# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from decimal import Decimal
from stripe._stripe_object import UntypedStripeObject
from typing import Dict, List, Optional, Union
from typing_extensions import Literal, NotRequired, TypedDict


class ContractUpdateParams(TypedDict):
    actions: NotRequired[List["ContractUpdateParamsAction"]]
    """
    Changes to the contract's terms. Stripe applies all actions together: if one action fails, Stripe applies none of
    them. For example, to add 10 seats and end a pricing override term early in one request, send two `update_term`
    actions: one that sets the seat term's `recurring_price.quantity` to the new total, and one that sets the pricing
    override term's `pricing_override.ends_at` to `{type: "now"}`.
    """
    billing_settings: NotRequired["ContractUpdateParamsBillingSettings"]
    """
    Changes to how Stripe calculates and collects the contract's invoices. Omitted settings stay unchanged.
    """
    cancellation: NotRequired["ContractUpdateParamsCancellation"]
    """
    Update scheduled cancellation. Applies before term actions.
    """
    contract_number: NotRequired[str]
    """
    Your own reference number for the contract, for example `C-2026-0001`. You can change it only while the contract is
    a `draft`. It must be unique among your `draft` and `active` contracts. Maximum length of 200 characters.
    """
    include: NotRequired[
        List[Union[Literal["billing_settings", "terms"], str]]
    ]
    """
    Extra data to add to the response. The response doesn't contain the contract's terms or billing settings unless you
    include them. For example, pass `include: ["terms"]` to get the terms.
    """
    metadata: NotRequired[
        "Dict[str, Optional[str]]|UntypedStripeObject[Optional[str]]"
    ]
    """
    Set of [key-value pairs](https://docs.stripe.com/docs/api/metadata) that you can attach to an object. To remove a key, set its value to `null`. Omitted keys stay unchanged.
    """


class ContractUpdateParamsAction(TypedDict):
    add_term: NotRequired["ContractUpdateParamsActionAddTerm"]
    """
    A new term to add.
    """
    remove_term: NotRequired["ContractUpdateParamsActionRemoveTerm"]
    """
    A term to remove. On a `draft` contract, you can remove any `recurring_price`, `pricing_override`, or
    `scheduled_fee` term. On an `active` contract, you can remove a `recurring_price` or `pricing_override` term only
    before it starts, and a `scheduled_fee` term only before its first bill time.
    """
    type: Union[Literal["add_term", "remove_term", "update_term"], str]
    """
    The kind of change: `add_term`, `update_term`, or `remove_term`. You must also send the attribute with the same
    name.
    """
    update_term: NotRequired["ContractUpdateParamsActionUpdateTerm"]
    """
    Changes to an existing term.
    """


class ContractUpdateParamsActionAddTerm(TypedDict):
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
    pricing_override: NotRequired[
        "ContractUpdateParamsActionAddTermPricingOverride"
    ]
    """
    Details of the pricing override. Required when `type` is `pricing_override`.
    """
    recurring_price: NotRequired[
        "ContractUpdateParamsActionAddTermRecurringPrice"
    ]
    """
    Details of the recurring price. Required when `type` is `recurring_price`.
    """
    scheduled_fee: NotRequired["ContractUpdateParamsActionAddTermScheduledFee"]
    """
    Details of the scheduled fee. Required when `type` is `scheduled_fee`.
    """
    time_commitment: NotRequired[
        "ContractUpdateParamsActionAddTermTimeCommitment"
    ]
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


class ContractUpdateParamsActionAddTermPricingOverride(TypedDict):
    criteria: NotRequired[
        List["ContractUpdateParamsActionAddTermPricingOverrideCriterion"]
    ]
    """
    Rules that choose which terms the override applies to. For example, `[{type: "include", terms: [{type:
    "lookup_key", lookup_key: "seats"}]}]` applies the override to the term with the lookup key `seats` only. If you
    omit it, the override applies to all `recurring_price` and `scheduled_fee` terms on the contract. You can't change
    it after you create the term.
    """
    ends_at: NotRequired[
        "ContractUpdateParamsActionAddTermPricingOverrideEndsAt"
    ]
    """
    When the override stops changing prices. For example, to give a discount for the first three months, set a
    timestamp three months after `starts_at`. If you omit it, the override has no end date.
    """
    multiply: NotRequired[
        "ContractUpdateParamsActionAddTermPricingOverrideMultiply"
    ]
    """
    How much to multiply the price by. Required when `type` is `multiply`. You can't change it after you create the
    term.
    """
    overwrite: NotRequired[
        "ContractUpdateParamsActionAddTermPricingOverrideOverwrite"
    ]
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
    starts_at: "ContractUpdateParamsActionAddTermPricingOverrideStartsAt"
    """
    When the override starts to change prices. Use `now` or `timestamp`.
    """
    type: Union[Literal["multiply", "overwrite"], str]
    """
    How the override changes the price: `multiply` or `overwrite`. You must also send the attribute with the same name.
    You can't change it after you create the term.
    """


class ContractUpdateParamsActionAddTermPricingOverrideCriterion(TypedDict):
    terms: NotRequired[
        List["ContractUpdateParamsActionAddTermPricingOverrideCriterionTerm"]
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


class ContractUpdateParamsActionAddTermPricingOverrideCriterionTerm(TypedDict):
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


class ContractUpdateParamsActionAddTermPricingOverrideEndsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The end time. The term stops immediately before this time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["never", "now", "timestamp"], str]
    """
    How to set the end time. Use `timestamp` to end at a specific time, `now` to end at the current time, or `never`
    for no end date.
    """


class ContractUpdateParamsActionAddTermPricingOverrideMultiply(TypedDict):
    factor: Decimal
    """
    The number to multiply the original price by, as a decimal string. For example, `"0.85"` gives 15% off, `"1.1"`
    adds 10%, and `"0"` makes the item free. Must not be negative.
    """


class ContractUpdateParamsActionAddTermPricingOverrideOverwrite(TypedDict):
    billing_scheme: NotRequired[Literal["per_unit", "tiered"]]
    """
    How the new price calculates the amount. With `per_unit`, each unit costs `unit_amount_decimal`. With `tiered`, the
    price depends on the quantity, as set in `tiers`.
    """
    tiers: NotRequired[
        List["ContractUpdateParamsActionAddTermPricingOverrideOverwriteTier"]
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


class ContractUpdateParamsActionAddTermPricingOverrideOverwriteTier(TypedDict):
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


class ContractUpdateParamsActionAddTermPricingOverrideStartsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The start time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["now", "timestamp"], str]
    """
    How to set the start time. Use `now` to start at the current time, or `timestamp` to start at a specific time.
    """


class ContractUpdateParamsActionAddTermRecurringPrice(TypedDict):
    ends_at: NotRequired[
        "ContractUpdateParamsActionAddTermRecurringPriceEndsAt"
    ]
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
    starts_at: "ContractUpdateParamsActionAddTermRecurringPriceStartsAt"
    """
    When the term starts. Use `now` to start at the current time, or `timestamp` to start at a specific time.
    """


class ContractUpdateParamsActionAddTermRecurringPriceEndsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The end time. The term stops immediately before this time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["never", "now", "timestamp"], str]
    """
    How to set the end time. Use `timestamp` to end at a specific time, `now` to end at the current time, or `never`
    for no end date.
    """


class ContractUpdateParamsActionAddTermRecurringPriceStartsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The start time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["now", "timestamp"], str]
    """
    How to set the start time. Use `now` to start at the current time, or `timestamp` to start at a specific time.
    """


class ContractUpdateParamsActionAddTermScheduledFee(TypedDict):
    bill_schedule: "ContractUpdateParamsActionAddTermScheduledFeeBillSchedule"
    """
    The payments of the fee, with the amount and bill time of each.
    """
    product: str
    """
    The ID of the product to bill, for example `prod_123`. You can't change the product after you create the term.
    """
    service_period: NotRequired[
        "ContractUpdateParamsActionAddTermScheduledFeeServicePeriod"
    ]
    """
    The period that the fee pays for, for example the year of onboarding support that a setup fee covers. Stripe shows
    this period on the invoice and uses it for revenue recognition.
    """


class ContractUpdateParamsActionAddTermScheduledFeeBillSchedule(TypedDict):
    custom: NotRequired[
        List["ContractUpdateParamsActionAddTermScheduledFeeBillScheduleCustom"]
    ]
    """
    The payments, from 1 to 10. Each payment has an amount and a bill time.
    """
    type: Union[Literal["custom"], str]
    """
    The kind of schedule. Use `custom` and list each payment in `custom`.
    """


class ContractUpdateParamsActionAddTermScheduledFeeBillScheduleCustom(
    TypedDict,
):
    bill_at: (
        "ContractUpdateParamsActionAddTermScheduledFeeBillScheduleCustomBillAt"
    )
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


class ContractUpdateParamsActionAddTermScheduledFeeBillScheduleCustomBillAt(
    TypedDict,
):
    timestamp: NotRequired[str]
    """
    The timestamp at which the entry should be billed. Required if `type` is `timestamp`.
    """
    type: Union[Literal["now", "timestamp"], str]
    """
    How to set the bill time. Use `now` to bill at the current time, or `timestamp` to bill at a specific time.
    """


class ContractUpdateParamsActionAddTermScheduledFeeServicePeriod(TypedDict):
    ends_at: "ContractUpdateParamsActionAddTermScheduledFeeServicePeriodEndsAt"
    """
    The exclusive end of the service period. Must be after `starts_at`.
    """
    starts_at: (
        "ContractUpdateParamsActionAddTermScheduledFeeServicePeriodStartsAt"
    )
    """
    The inclusive start of the service period.
    """


class ContractUpdateParamsActionAddTermScheduledFeeServicePeriodEndsAt(
    TypedDict,
):
    timestamp: NotRequired[str]
    """
    The start time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["now", "timestamp"], str]
    """
    How to set the start time. Use `now` to start at the current time, or `timestamp` to start at a specific time.
    """


class ContractUpdateParamsActionAddTermScheduledFeeServicePeriodStartsAt(
    TypedDict,
):
    timestamp: NotRequired[str]
    """
    The start time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["now", "timestamp"], str]
    """
    How to set the start time. Use `now` to start at the current time, or `timestamp` to start at a specific time.
    """


class ContractUpdateParamsActionAddTermTimeCommitment(TypedDict):
    ends_at: NotRequired[
        "ContractUpdateParamsActionAddTermTimeCommitmentEndsAt"
    ]
    """
    When the commitment ends. Omission means no end.
    """
    notice_period: NotRequired[
        "ContractUpdateParamsActionAddTermTimeCommitmentNoticePeriod"
    ]
    """
    Required when `type` is `notice_period`.
    """
    recurring_interval: NotRequired[
        "ContractUpdateParamsActionAddTermTimeCommitmentRecurringInterval"
    ]
    """
    Required when `type` is `recurring_interval`.
    """
    starts_at: "ContractUpdateParamsActionAddTermTimeCommitmentStartsAt"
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


class ContractUpdateParamsActionAddTermTimeCommitmentEndsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The end timestamp. Required only when `type` is `timestamp`.
    """
    type: Union[Literal["never", "timestamp"], str]
    """
    The type of `ends_at`.
    """


class ContractUpdateParamsActionAddTermTimeCommitmentNoticePeriod(TypedDict):
    interval: Literal["day", "month", "week", "year"]
    """
    The interval type of notice period commitment.
    """
    interval_count: NotRequired[int]
    """
    The number of intervals in the notice period. Defaults to 1 when omitted.
    """


class ContractUpdateParamsActionAddTermTimeCommitmentRecurringInterval(
    TypedDict,
):
    interval: Literal["day", "month", "week", "year"]
    """
    The interval type of recurring interval commitment.
    """
    interval_count: NotRequired[int]
    """
    The number of intervals in the recurring interval. Defaults to 1 when omitted.
    """


class ContractUpdateParamsActionAddTermTimeCommitmentStartsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The start timestamp. Required only when `type` is `timestamp`.
    """
    type: Union[Literal["activation", "now", "timestamp"], str]
    """
    The type of `starts_at`.
    """


class ContractUpdateParamsActionRemoveTerm(TypedDict):
    term: "ContractUpdateParamsActionRemoveTermTerm"
    """
    The term to remove, by ID or `lookup_key`. On a `draft` contract, you can remove any `recurring_price`,
    `pricing_override`, or `scheduled_fee` term. On an `active` contract, you can remove a `recurring_price` or
    `pricing_override` term only before it starts, and a `scheduled_fee` term only before its first bill time.
    """


class ContractUpdateParamsActionRemoveTermTerm(TypedDict):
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


class ContractUpdateParamsActionUpdateTerm(TypedDict):
    metadata: NotRequired[
        "Dict[str, Optional[str]]|UntypedStripeObject[Optional[str]]"
    ]
    """
    Set of [key-value pairs](https://docs.stripe.com/docs/api/metadata) that you can attach to an object. To remove a key, set its value to `null`. Omitted keys stay unchanged.
    """
    pricing_override: NotRequired[
        "ContractUpdateParamsActionUpdateTermPricingOverride"
    ]
    """
    Changes to a `pricing_override` term. You can change only its dates. To change the price, criteria, or priority
    of an override that hasn't started, remove it and add a new one. For an override that has started, set its
    `ends_at` to `{type: "now"}` and add a new override.
    """
    recurring_price: NotRequired[
        "ContractUpdateParamsActionUpdateTermRecurringPrice"
    ]
    """
    Changes to a `recurring_price` term.
    """
    scheduled_fee: NotRequired[
        "ContractUpdateParamsActionUpdateTermScheduledFee"
    ]
    """
    Changes to a `scheduled_fee` term.
    """
    term: "ContractUpdateParamsActionUpdateTermTerm"
    """
    The term to update, by ID or `lookup_key`.
    """
    time_commitment: NotRequired[
        "ContractUpdateParamsActionUpdateTermTimeCommitment"
    ]
    """
    Must match the existing term's type. The time commitment type is immutable.
    """


class ContractUpdateParamsActionUpdateTermPricingOverride(TypedDict):
    ends_at: NotRequired[
        "ContractUpdateParamsActionUpdateTermPricingOverrideEndsAt"
    ]
    """
    A new end time. For example, use `{type: "now"}` to end a pricing override term early, or `{type: "never"}` to
    remove its end date.
    """
    starts_at: NotRequired[
        "ContractUpdateParamsActionUpdateTermPricingOverrideStartsAt"
    ]
    """
    A new start time: `now` or `timestamp`. You can change it only before the override starts.
    """


class ContractUpdateParamsActionUpdateTermPricingOverrideEndsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The end time. The term stops immediately before this time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["never", "now", "timestamp"], str]
    """
    How to set the end time. Use `timestamp` to end at a specific time, `now` to end at the current time, or `never`
    for no end date.
    """


class ContractUpdateParamsActionUpdateTermPricingOverrideStartsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The start time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["now", "timestamp"], str]
    """
    How to set the start time. Use `now` to start at the current time, or `timestamp` to start at a specific time.
    """


class ContractUpdateParamsActionUpdateTermRecurringPrice(TypedDict):
    ends_at: NotRequired[
        "ContractUpdateParamsActionUpdateTermRecurringPriceEndsAt"
    ]
    """
    A new end time. For example, use `{type: "now"}` to end the term at the current time, or `{type: "never"}` to
    remove its end date.
    """
    quantity: NotRequired[Decimal]
    """
    The new number of units, for example `"60"` for 60 seats. For a term that has started, the new quantity takes
    effect at the current time, and Stripe prorates the change. For a term that hasn't started, this changes its
    starting quantity. You can't change the quantity of a term that has ended.
    """
    starts_at: NotRequired[
        "ContractUpdateParamsActionUpdateTermRecurringPriceStartsAt"
    ]
    """
    A new start time. You can change it only before the term starts.
    """


class ContractUpdateParamsActionUpdateTermRecurringPriceEndsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The end time. The term stops immediately before this time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["never", "now", "timestamp"], str]
    """
    How to set the end time. Use `timestamp` to end at a specific time, `now` to end at the current time, or `never`
    for no end date.
    """


class ContractUpdateParamsActionUpdateTermRecurringPriceStartsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The start time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["now", "timestamp"], str]
    """
    How to set the start time. Use `now` to start at the current time, or `timestamp` to start at a specific time.
    """


class ContractUpdateParamsActionUpdateTermScheduledFee(TypedDict):
    bill_schedule: NotRequired[
        "ContractUpdateParamsActionUpdateTermScheduledFeeBillSchedule"
    ]
    """
    A new list of the payments that Stripe hasn't billed yet. It replaces all unbilled payments. Payments that Stripe
    already billed can't change.
    """
    service_period: NotRequired[
        "ContractUpdateParamsActionUpdateTermScheduledFeeServicePeriod"
    ]
    """
    A new service period.
    """


class ContractUpdateParamsActionUpdateTermScheduledFeeBillSchedule(TypedDict):
    custom: NotRequired[
        List[
            "ContractUpdateParamsActionUpdateTermScheduledFeeBillScheduleCustom"
        ]
    ]
    """
    Up to 10 payments that replace all unbilled payments. Payments that Stripe already billed stay unchanged. To cancel
    all unbilled payments, send an empty list.
    """
    type: Union[Literal["custom"], str]
    """
    The kind of schedule. Use `custom` and list each payment in `custom`.
    """


class ContractUpdateParamsActionUpdateTermScheduledFeeBillScheduleCustom(
    TypedDict,
):
    bill_at: "ContractUpdateParamsActionUpdateTermScheduledFeeBillScheduleCustomBillAt"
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


class ContractUpdateParamsActionUpdateTermScheduledFeeBillScheduleCustomBillAt(
    TypedDict,
):
    timestamp: NotRequired[str]
    """
    The timestamp at which the entry should be billed. Required if `type` is `timestamp`.
    """
    type: Union[Literal["now", "timestamp"], str]
    """
    How to set the bill time. Use `now` to bill at the current time, or `timestamp` to bill at a specific time.
    """


class ContractUpdateParamsActionUpdateTermScheduledFeeServicePeriod(TypedDict):
    ends_at: (
        "ContractUpdateParamsActionUpdateTermScheduledFeeServicePeriodEndsAt"
    )
    """
    The exclusive end of the service period. Must be after `starts_at`.
    """
    starts_at: (
        "ContractUpdateParamsActionUpdateTermScheduledFeeServicePeriodStartsAt"
    )
    """
    The inclusive start of the service period.
    """


class ContractUpdateParamsActionUpdateTermScheduledFeeServicePeriodEndsAt(
    TypedDict,
):
    timestamp: NotRequired[str]
    """
    The start time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["now", "timestamp"], str]
    """
    How to set the start time. Use `now` to start at the current time, or `timestamp` to start at a specific time.
    """


class ContractUpdateParamsActionUpdateTermScheduledFeeServicePeriodStartsAt(
    TypedDict,
):
    timestamp: NotRequired[str]
    """
    The start time. Required when `type` is `timestamp`.
    """
    type: Union[Literal["now", "timestamp"], str]
    """
    How to set the start time. Use `now` to start at the current time, or `timestamp` to start at a specific time.
    """


class ContractUpdateParamsActionUpdateTermTerm(TypedDict):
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


class ContractUpdateParamsActionUpdateTermTimeCommitment(TypedDict):
    ends_at: NotRequired[
        "ContractUpdateParamsActionUpdateTermTimeCommitmentEndsAt"
    ]
    """
    When the commitment ends. `null` means the commitment has no end.
    """
    notice_period: NotRequired[
        "ContractUpdateParamsActionUpdateTermTimeCommitmentNoticePeriod"
    ]
    """
    Update the `notice_period` commitment.
    """
    recurring_interval: NotRequired[
        "ContractUpdateParamsActionUpdateTermTimeCommitmentRecurringInterval"
    ]
    """
    Update the `recurring_interval` commitment.
    """
    starts_at: NotRequired[
        "ContractUpdateParamsActionUpdateTermTimeCommitmentStartsAt"
    ]
    """
    When the commitment starts.
    """


class ContractUpdateParamsActionUpdateTermTimeCommitmentEndsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The end timestamp. Required only when `type` is `timestamp`.
    """
    type: Union[Literal["never", "now", "timestamp"], str]
    """
    The type of `ends_at`.
    """


class ContractUpdateParamsActionUpdateTermTimeCommitmentNoticePeriod(
    TypedDict
):
    interval: Literal["day", "month", "week", "year"]
    """
    The interval type of notice period commitment.
    """
    interval_count: NotRequired[int]
    """
    The number of intervals in the notice period. Defaults to 1 when omitted.
    """


class ContractUpdateParamsActionUpdateTermTimeCommitmentRecurringInterval(
    TypedDict,
):
    interval: Literal["day", "month", "week", "year"]
    """
    The interval type of recurring interval commitment.
    """
    interval_count: NotRequired[int]
    """
    The number of intervals in the recurring interval. Defaults to 1 when omitted.
    """


class ContractUpdateParamsActionUpdateTermTimeCommitmentStartsAt(TypedDict):
    timestamp: NotRequired[str]
    """
    The start timestamp. Required only when `type` is `timestamp`.
    """
    type: Union[Literal["activation", "now", "timestamp"], str]
    """
    The type of `starts_at`.
    """


class ContractUpdateParamsBillingSettings(TypedDict):
    collection_method: NotRequired[
        Literal["charge_automatically", "send_invoice"]
    ]
    """
    How Stripe collects payment. With `charge_automatically`, Stripe charges the customer's payment method. With
    `send_invoice`, Stripe emails the invoice and the customer pays it by the due date.
    """
    default_payment_method: NotRequired[str]
    """
    The ID of the payment method to charge for the contract's invoices, for example `pm_123`. To fall back to the
    customer's default payment method, set this to `null` or an empty string. Omitted values stay unchanged.
    """
    invoice_time_until_due: NotRequired[
        "ContractUpdateParamsBillingSettingsInvoiceTimeUntilDue"
    ]
    """
    How long the customer has to pay an invoice before it's past due. For example, `{interval: "day", interval_count:
    30}` gives the customer 30 days. You can set this only when `collection_method` is `send_invoice`.
    """
    payment_method_configuration: NotRequired[str]
    """
    The ID of a payment method configuration, for example `pmc_123`. It controls which payment methods the customer can
    use to pay invoices. To fall back to the customer's setting or your account's default, set this to `null` or an
    empty string.
    """
    tax: NotRequired["ContractUpdateParamsBillingSettingsTax"]
    """
    How Stripe calculates tax on the contract's invoices. For example, use `{type: "automatic"}` to let Stripe Tax
    calculate tax.
    """


class ContractUpdateParamsBillingSettingsInvoiceTimeUntilDue(TypedDict):
    interval: Literal["day", "month", "week", "year"]
    """
    The unit of time: `day`, `week`, `month`, or `year`.
    """
    interval_count: int
    """
    The number of units. For example, `30` with an `interval` of `day` is 30 days.
    """


class ContractUpdateParamsBillingSettingsTax(TypedDict):
    type: Literal["automatic", "off"]
    """
    How Stripe calculates tax. Use `automatic` to let Stripe Tax calculate tax based on the customer's information.
    """


class ContractUpdateParamsCancellation(TypedDict):
    effective_at: NotRequired["ContractUpdateParamsCancellationEffectiveAt"]
    """
    Set `type` to `none` to remove a pending cancellation. Omission leaves it unchanged.
    """


class ContractUpdateParamsCancellationEffectiveAt(TypedDict):
    type: Union[Literal["none"], str]
    """
    The cancellation update to apply.
    """

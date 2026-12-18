# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from decimal import Decimal
from stripe._stripe_object import StripeObject, UntypedStripeObject
from typing import ClassVar, List, Optional, Union
from typing_extensions import Literal


class ContractTerm(StripeObject):
    """
    A term is one part of a contract's agreement. Each term has a `type`, and the attribute with the same name holds its
    details. For example, a term with `type: "recurring_price"` has its details in `recurring_price`. A `recurring_price`
    term bills a recurring price on a regular interval, such as 50 seats at $20 per seat each month. A `scheduled_fee`
    term bills a product for amounts at times that you choose, such as a $5,000 setup fee. A `pricing_override` term
    changes the price of other terms for a period of time, such as 20% off for the first three months. Terms keep a
    display order, and new terms show first. Give a term a `lookup_key` so that you can refer to it by your own name
    instead of its ID.
    """

    OBJECT_NAME: ClassVar[Literal["v2.billing.contract_term"]] = (
        "v2.billing.contract_term"
    )

    class PricingOverride(StripeObject):
        class Criterion(StripeObject):
            terms: Optional[List[str]]
            """
            The IDs of the `recurring_price` and `scheduled_fee` terms that the rule names.
            """
            type: Union[Literal["exclude", "include"], str]
            """
            Whether the rule selects terms (`include`) or removes them from the selection (`exclude`).
            """

        class EndsAt(StripeObject):
            timestamp: str
            """
            The exclusive end time.
            """

        class Multiply(StripeObject):
            factor: Decimal
            """
            The number to multiply the original price by, as a decimal string. For example, `"0.85"` gives 15% off, and `"1.1"`
            adds 10%.
            """
            _field_encodings = {"factor": "decimal_string"}

        class Overwrite(StripeObject):
            class Tier(StripeObject):
                flat_amount_decimal: Optional[Decimal]
                """
                A fixed amount for the tier in the smallest currency unit, as a decimal string. With `graduated`, Stripe adds the
                flat amount of each tier that the quantity reaches. With `volume`, Stripe adds only the flat amount of the selected
                tier.
                """
                unit_amount_decimal: Optional[Decimal]
                """
                The price of each unit in this tier in the smallest currency unit, as a decimal string.
                """
                up_to: Optional[int]
                """
                The largest quantity in this tier. The tier includes this quantity. Empty for the last tier, which has no upper
                limit.
                """
                _field_encodings = {
                    "flat_amount_decimal": "decimal_string",
                    "unit_amount_decimal": "decimal_string",
                    "up_to": "int64_string",
                }

            billing_scheme: Optional[Literal["per_unit", "tiered"]]
            """
            How the new price calculates the amount. With `per_unit`, each unit costs `unit_amount_decimal`. With `tiered`, the
            price depends on the quantity, as set in `tiers`.
            """
            tiers: Optional[List[Tier]]
            """
            The price tiers, from the lowest quantity to the highest.
            """
            tiers_mode: Optional[Literal["graduated", "volume"]]
            """
            How Stripe uses `tiers`: `graduated` or `volume`. For more information, see [tiered
            pricing](https://docs.stripe.com/docs/subscriptions/pricing-models/tiered-pricing).
            """
            unit_amount_decimal: Optional[Decimal]
            """
            The new price of one unit in the smallest currency unit, as a decimal string. For example, `"1500"` in `usd` is
            $15.00 per unit.
            """
            _inner_class_types = {"tiers": Tier}
            _field_encodings = {"unit_amount_decimal": "decimal_string"}

        class StartsAt(StripeObject):
            timestamp: str
            """
            The start time. The period includes this exact time.
            """

        criteria: List[Criterion]
        """
        Rules that choose which terms the override applies to. If this is empty, the override applies to all
        `recurring_price` and `scheduled_fee` terms on the contract.
        """
        ends_at: Optional[EndsAt]
        """
        When the override stops changing prices. Empty if the override is open-ended.
        """
        multiply: Optional[Multiply]
        """
        How much to multiply the price by. Present when `type` is `multiply`.
        """
        overwrite: Optional[Overwrite]
        """
        The new price. Present when `type` is `overwrite`.
        """
        priority: Optional[int]
        """
        Decides which override wins when more than one override applies to the same term at the same time. Lower numbers
        win. An override without a priority loses to any override that has one. If two overrides have the same priority, or
        neither has one, an `overwrite` override wins over a `multiply` override. If they're also the same type, the
        override that comes first in the contract's list of terms wins. Overrides don't combine: only the winning override
        changes the price.
        """
        starts_at: StartsAt
        """
        When the override starts to change prices.
        """
        type: Union[Literal["multiply", "overwrite"], str]
        """
        How the override changes the price. With `multiply`, Stripe multiplies the original price by a factor, for example
        `0.8` for 20% off. With `overwrite`, Stripe replaces the original price with a new price.
        """
        _inner_class_types = {
            "criteria": Criterion,
            "ends_at": EndsAt,
            "multiply": Multiply,
            "overwrite": Overwrite,
            "starts_at": StartsAt,
        }

    class RecurringPrice(StripeObject):
        class EndsAt(StripeObject):
            timestamp: str
            """
            The exclusive end time.
            """

        class StartsAt(StripeObject):
            timestamp: str
            """
            The start time. The period includes this exact time.
            """

        ends_at: Optional[EndsAt]
        """
        The exclusive end of the term. Empty if the term is open-ended.
        """
        price: str
        """
        The ID of the recurring price to bill, for example `price_123`. The price sets the amount and the billing interval,
        such as $20 per seat each month.
        """
        quantity: Optional[Decimal]
        """
        The current number of units, as a decimal string. For example, `"50"` for 50 seats. To see how the quantity changed
        over time, use the List contract term quantity changes endpoint.
        """
        starts_at: StartsAt
        """
        When the term starts.
        """
        _inner_class_types = {"ends_at": EndsAt, "starts_at": StartsAt}
        _field_encodings = {"quantity": "decimal_string"}

    class ScheduledFee(StripeObject):
        class BillSchedule(StripeObject):
            class Custom(StripeObject):
                class BillAt(StripeObject):
                    timestamp: str
                    """
                    The time at which Stripe bills the amount.
                    """

                bill_at: BillAt
                """
                When Stripe bills this payment.
                """
                quantity: Decimal
                """
                The number of units, as a decimal string. For example, a `unit_amount_decimal` of `"10000"` and a `quantity` of
                `"3"` bills $300.00 in `usd`.
                """
                unit_amount_decimal: Decimal
                """
                The price of one unit in the smallest currency unit, as a decimal string. For example, `"250000"` in `usd` is
                $2,500.00.
                """
                _inner_class_types = {"bill_at": BillAt}
                _field_encodings = {
                    "quantity": "decimal_string",
                    "unit_amount_decimal": "decimal_string",
                }

            custom: List[Custom]
            """
            The payments, with the amount and bill time of each. Payments that Stripe already billed stay in the list.
            """
            type: Union[Literal["custom"], str]
            """
            The kind of schedule. With `custom`, each payment is listed in `custom`.
            """
            _inner_class_types = {"custom": Custom}

        class ServicePeriod(StripeObject):
            class EndsAt(StripeObject):
                timestamp: str
                """
                The exclusive end time.
                """

            class StartsAt(StripeObject):
                timestamp: str
                """
                The start time. The period includes this exact time.
                """

            ends_at: EndsAt
            """
            The exclusive end of the service period.
            """
            starts_at: StartsAt
            """
            The inclusive start of the service period.
            """
            _inner_class_types = {"ends_at": EndsAt, "starts_at": StartsAt}

        bill_schedule: BillSchedule
        """
        The payments of the fee, with the amount and bill time of each. Payments that Stripe already billed stay in the
        list.
        """
        product: str
        """
        The ID of the product that the fee bills, for example `prod_123`.
        """
        service_period: Optional[ServicePeriod]
        """
        The period that the fee pays for, for example the year of onboarding support that a setup fee covers. Stripe shows
        this period on the invoice and uses it for revenue recognition.
        """
        _inner_class_types = {
            "bill_schedule": BillSchedule,
            "service_period": ServicePeriod,
        }

    class TimeCommitment(StripeObject):
        class EndsAt(StripeObject):
            timestamp: str
            """
            The exclusive end time.
            """

        class NoticePeriod(StripeObject):
            interval: Literal["day", "month", "week", "year"]
            """
            The interval type of notice period commitment.
            """
            interval_count: int
            """
            The number of intervals in the notice period.
            """

        class RecurringInterval(StripeObject):
            interval: Literal["day", "month", "week", "year"]
            """
            The interval type of recurring interval commitment.
            """
            interval_count: int
            """
            The number of intervals in the recurring interval.
            """

        class StartsAt(StripeObject):
            timestamp: Optional[str]
            """
            The start timestamp.
            """
            type: Union[Literal["activation", "timestamp"], str]
            """
            The type of `starts_at`.
            """

        ends_at: Optional[EndsAt]
        """
        When the commitment ends. `null` means the commitment has no end.
        """
        notice_period: Optional[NoticePeriod]
        """
        Present when `type` is `notice_period`.
        """
        recurring_interval: Optional[RecurringInterval]
        """
        Present when `type` is `recurring_interval`.
        """
        starts_at: StartsAt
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
        The type of cancellation restriction imposed by this commitment.
        """
        _inner_class_types = {
            "ends_at": EndsAt,
            "notice_period": NoticePeriod,
            "recurring_interval": RecurringInterval,
            "starts_at": StartsAt,
        }

    id: str
    """
    Unique identifier for the term, for example `ctrm_123`. The ID stays the same when you update the term.
    """
    livemode: bool
    """
    Has the value `true` if the object exists in live mode or the value `false` if the object exists in test mode.
    """
    lookup_key: Optional[str]
    """
    Your own unique name for the term, for example `platform_fee`. You can use it instead of the term ID to refer to
    the term in requests. It's unique among all terms on the contract.
    """
    metadata: Optional[UntypedStripeObject[str]]
    """
    Set of [key-value pairs](https://docs.stripe.com/docs/api/metadata) that you can attach to an object.
    """
    object: Literal["v2.billing.contract_term"]
    """
    String representing the object's type. Objects of the same type share the same value of the object field.
    """
    pricing_override: Optional[PricingOverride]
    """
    Details of the pricing override. Present when `type` is `pricing_override`.
    """
    recurring_price: Optional[RecurringPrice]
    """
    Details of the recurring price. Present when `type` is `recurring_price`.
    """
    scheduled_fee: Optional[ScheduledFee]
    """
    Details of the scheduled fee. Present when `type` is `scheduled_fee`.
    """
    time_commitment: Optional[TimeCommitment]
    """
    Present when `type` is `time_commitment`.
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
    The kind of term. The attribute with the same name as the type holds the term's details. For example, if `type` is
    `recurring_price`, then `recurring_price` holds the details of the term.
    """
    _inner_class_types = {
        "pricing_override": PricingOverride,
        "recurring_price": RecurringPrice,
        "scheduled_fee": ScheduledFee,
        "time_commitment": TimeCommitment,
    }

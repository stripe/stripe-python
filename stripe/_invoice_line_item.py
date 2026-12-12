# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from decimal import Decimal
from stripe._expandable_field import ExpandableField
from stripe._stripe_object import StripeObject, UntypedStripeObject
from stripe._updateable_api_resource import UpdateableAPIResource
from stripe._util import sanitize_id
from typing import ClassVar, List, Optional, Union, cast
from typing_extensions import Literal, TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._discount import Discount
    from stripe._margin import Margin
    from stripe._price import Price
    from stripe._subscription import Subscription
    from stripe._tax_rate import TaxRate
    from stripe.billing._credit_balance_transaction import (
        CreditBalanceTransaction,
    )


class InvoiceLineItem(UpdateableAPIResource["InvoiceLineItem"]):
    """
    Invoice Line Items represent the individual lines within an [invoice](https://docs.stripe.com/api/invoices) and only exist within the context of an invoice.

    Each line item is backed by either an [invoice item](https://docs.stripe.com/api/invoiceitems) or a [subscription item](https://docs.stripe.com/api/subscription_items).
    """

    OBJECT_NAME: ClassVar[Literal["line_item"]] = "line_item"

    class DiscountAmount(StripeObject):
        amount: int
        """
        The amount, in cents (or local equivalent), of the discount.
        """
        discount: ExpandableField["Discount"]
        """
        The discount that was applied to get this discount amount.
        """

    class MarginAmount(StripeObject):
        amount: int
        """
        The amount, in cents (or local equivalent), of the reduction in line item amount.
        """
        margin: ExpandableField["Margin"]
        """
        The margin that was applied to get this margin amount.
        """

    class Parent(StripeObject):
        class ContractDetails(StripeObject):
            class Term(StripeObject):
                role: Union[Literal["override", "source"], str]
                """
                Whether the term supplies the source price or an applied override.
                """
                term: str
                """
                The contract term applied to this item.
                """

            contract: str
            """
            The contract that generated this line item
            """
            invoice_item: str
            """
            The invoice item that generated this line item
            """
            terms: Optional[List[Term]]
            """
            The saved source term followed by applied override terms, or null when references were not recorded.
            """
            _inner_class_types = {"terms": Term}

        class InvoiceItemDetails(StripeObject):
            class ProrationDetails(StripeObject):
                class CreditedItems(StripeObject):
                    invoice: str
                    """
                    Invoice containing the credited invoice line items
                    """
                    invoice_line_items: List[str]
                    """
                    Credited invoice line items
                    """

                credited_items: Optional[CreditedItems]
                """
                For a credit proration `line_item`, the original debit line_items to which the credit proration applies.
                """
                _inner_class_types = {"credited_items": CreditedItems}

            invoice_item: str
            """
            The invoice item that generated this line item
            """
            proration: bool
            """
            Whether this is a proration
            """
            proration_details: Optional[ProrationDetails]
            """
            Additional details for proration line items
            """
            subscription: Optional[str]
            """
            The subscription that the invoice item belongs to
            """
            _inner_class_types = {"proration_details": ProrationDetails}

        class PricingPlanSubscriptionDetails(StripeObject):
            invoice_item: str
            """
            The invoice item that generated this line item
            """
            pricing_plan_subscription: str
            """
            The pricing plan subscription that manages this charge
            """
            pricing_plan_version: str
            """
            The pricing plan version at the time this charge was generated
            """

        class RateCardSubscriptionDetails(StripeObject):
            invoice_item: str
            """
            The invoice item that generated this line item
            """
            rate_card_subscription: str
            """
            The rate card subscription that generated this line item
            """
            rate_card_version: str
            """
            The rate card version at the time this line item was generated
            """

        class ScheduleDetails(StripeObject):
            class ProrationDetails(StripeObject):
                class CreditedItems(StripeObject):
                    invoice: str
                    """
                    Invoice containing the credited invoice line items
                    """
                    invoice_line_items: List[str]
                    """
                    Credited invoice line items
                    """

                credited_items: Optional[CreditedItems]
                """
                For a credit proration `line_item`, the original debit line_items to which the credit proration applies.
                """
                _inner_class_types = {"credited_items": CreditedItems}

            invoice_item: Optional[str]
            """
            The invoice item that generated this line item.
            """
            proration: bool
            """
            Whether this is a proration.
            """
            proration_details: Optional[ProrationDetails]
            """
            Additional details for proration line items.
            """
            schedule: str
            """
            The subscription schedule that generated this line item.
            """
            subscription: Optional[str]
            """
            The subscription that the schedule belongs to.
            """
            _inner_class_types = {"proration_details": ProrationDetails}

        class SubscriptionItemDetails(StripeObject):
            class ProrationDetails(StripeObject):
                class CreditedItems(StripeObject):
                    invoice: str
                    """
                    Invoice containing the credited invoice line items
                    """
                    invoice_line_items: List[str]
                    """
                    Credited invoice line items
                    """

                credited_items: Optional[CreditedItems]
                """
                For a credit proration `line_item`, the original debit line_items to which the credit proration applies.
                """
                _inner_class_types = {"credited_items": CreditedItems}

            invoice_item: Optional[str]
            """
            The invoice item that generated this line item
            """
            proration: bool
            """
            Whether this is a proration
            """
            proration_details: Optional[ProrationDetails]
            """
            Additional details for proration line items
            """
            subscription: Optional[str]
            """
            The subscription that the subscription item belongs to
            """
            subscription_item: str
            """
            The subscription item that generated this line item
            """
            _inner_class_types = {"proration_details": ProrationDetails}

        contract_details: Optional[ContractDetails]
        """
        Details about the contract that generated this line item
        """
        invoice_item_details: Optional[InvoiceItemDetails]
        """
        Details about the invoice item that generated this line item
        """
        pricing_plan_subscription_details: Optional[
            PricingPlanSubscriptionDetails
        ]
        """
        Details about the pricing plan subscription that generated this line item
        """
        rate_card_subscription_details: Optional[RateCardSubscriptionDetails]
        """
        Details about the rate card subscription that generated this line item
        """
        schedule_details: Optional[ScheduleDetails]
        """
        Details about the subscription schedule that generated this line item
        """
        subscription_item_details: Optional[SubscriptionItemDetails]
        """
        Details about the subscription item that generated this line item
        """
        type: Union[
            Literal[
                "contract_details",
                "invoice_item_details",
                "pricing_plan_subscription_details",
                "rate_card_subscription_details",
                "schedule_details",
                "subscription_item_details",
            ],
            str,
        ]
        """
        The type of parent that generated this line item
        """
        _inner_class_types = {
            "contract_details": ContractDetails,
            "invoice_item_details": InvoiceItemDetails,
            "pricing_plan_subscription_details": PricingPlanSubscriptionDetails,
            "rate_card_subscription_details": RateCardSubscriptionDetails,
            "schedule_details": ScheduleDetails,
            "subscription_item_details": SubscriptionItemDetails,
        }

    class Period(StripeObject):
        end: int
        """
        The end of the period, which must be greater than or equal to the start. This value is inclusive.
        """
        start: int
        """
        The start of the period. This value is inclusive.
        """

    class PretaxCreditAmount(StripeObject):
        amount: int
        """
        The amount, in cents (or local equivalent), of the pretax credit amount.
        """
        credit_balance_transaction: Optional[
            ExpandableField["CreditBalanceTransaction"]
        ]
        """
        The credit balance transaction that was applied to get this pretax credit amount.
        """
        discount: Optional[ExpandableField["Discount"]]
        """
        The discount that was applied to get this pretax credit amount.
        """
        margin: Optional[ExpandableField["Margin"]]
        """
        The margin that was applied to get this pretax credit amount.
        """
        type: Union[
            Literal["credit_balance_transaction", "discount", "margin"], str
        ]
        """
        Type of the pretax credit amount referenced.
        """

    class Pricing(StripeObject):
        class LicenseFeeDetails(StripeObject):
            license_fee: str
            """
            The ID of the license fee this item is associated with
            """
            license_fee_version: str
            """
            The version of the license fee this item is associated with
            """
            licensed_item: str
            """
            The ID of the licensed item this item is associated with
            """

        class PriceDetails(StripeObject):
            price: ExpandableField["Price"]
            """
            The ID of the price this item is associated with.
            """
            product: str
            """
            The ID of the product this item is associated with.
            """

        class RateCardCustomPricingUnitOverageRateDetails(StripeObject):
            custom_pricing_unit: str
            """
            The ID of the custom pricing unit this item is associated with
            """
            custom_pricing_unit_overage_rate: str
            """
            The ID of the custom pricing unit overage rate this item is associated with
            """
            one_time_item: str
            """
            The ID of the one-time item this custom pricing unit overage rate is associated with
            """
            rate_card: str
            """
            The ID of the rate card this item is associated with
            """

        class RateCardRateDetails(StripeObject):
            metered_item: str
            """
            The ID of billable item this item is associated with
            """
            rate_card: str
            """
            The ID of the rate card this item is associated with
            """
            rate_card_rate: str
            """
            The ID of the rate card rate this item is associated with
            """

        license_fee_details: Optional[LicenseFeeDetails]
        price_details: Optional[PriceDetails]
        rate_card_custom_pricing_unit_overage_rate_details: Optional[
            RateCardCustomPricingUnitOverageRateDetails
        ]
        rate_card_rate_details: Optional[RateCardRateDetails]
        type: Union[
            Literal[
                "license_fee_details",
                "price_details",
                "rate_card_custom_pricing_unit_overage_rate_details",
                "rate_card_rate_details",
            ],
            str,
        ]
        """
        The type of the pricing details.
        """
        unit_amount_decimal: Optional[Decimal]
        """
        The unit amount (in the `currency` specified) of the item which contains a decimal value with at most 12 decimal places.
        """
        _inner_class_types = {
            "license_fee_details": LicenseFeeDetails,
            "price_details": PriceDetails,
            "rate_card_custom_pricing_unit_overage_rate_details": RateCardCustomPricingUnitOverageRateDetails,
            "rate_card_rate_details": RateCardRateDetails,
        }
        _field_encodings = {"unit_amount_decimal": "decimal_string"}

    class TaxCalculationReference(StripeObject):
        calculation_id: Optional[str]
        """
        The calculation identifier for tax calculation response.
        """
        calculation_item_id: Optional[str]
        """
        The calculation identifier for tax calculation response line item.
        """

    class Tax(StripeObject):
        class TaxRateDetails(StripeObject):
            tax_rate: ExpandableField["TaxRate"]
            """
            ID of the tax rate
            """

        amount: int
        """
        The amount of the tax, in cents (or local equivalent).
        """
        tax_behavior: Union[Literal["exclusive", "inclusive"], str]
        """
        Whether this tax is inclusive or exclusive.
        """
        tax_rate_details: Optional[TaxRateDetails]
        """
        Additional details about the tax rate. Only present when `type` is `tax_rate_details`.
        """
        taxability_reason: Union[
            Literal[
                "customer_exempt",
                "not_available",
                "not_collecting",
                "not_subject_to_tax",
                "not_supported",
                "portion_product_exempt",
                "portion_reduced_rated",
                "portion_standard_rated",
                "product_exempt",
                "product_exempt_holiday",
                "proportionally_rated",
                "reduced_rated",
                "reverse_charge",
                "standard_rated",
                "taxable_basis_reduced",
                "zero_rated",
            ],
            str,
        ]
        """
        The reasoning behind this tax, for example, if the product is tax exempt. The possible values for this field may be extended as new tax rules are supported.
        """
        taxable_amount: Optional[int]
        """
        The amount on which tax is calculated, in cents (or local equivalent).
        """
        type: Literal["tax_rate_details"]
        """
        The type of tax information.
        """
        _inner_class_types = {"tax_rate_details": TaxRateDetails}

    amount: int
    """
    The amount, in cents (or local equivalent).
    """
    currency: str
    """
    Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
    """
    description: Optional[str]
    """
    An arbitrary string attached to the object. Often useful for displaying to users.
    """
    discount_amounts: Optional[List[DiscountAmount]]
    """
    The amount of discount calculated per discount for this line item.
    """
    discountable: bool
    """
    If true, discounts will apply to this line item. Always false for prorations.
    """
    discounts: List[ExpandableField["Discount"]]
    """
    The discounts applied to the invoice line item. Line item discounts are applied before invoice discounts. Use `expand[]=discounts` to expand each discount.
    """
    id: str
    """
    Unique identifier for the object.
    """
    invoice: Optional[str]
    """
    The ID of the invoice that contains this line item.
    """
    livemode: bool
    """
    If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.
    """
    margin_amounts: Optional[List[MarginAmount]]
    """
    The amount of margin calculated per margin for this line item.
    """
    margins: Optional[List[ExpandableField["Margin"]]]
    """
    The margins applied to the line item. When set, the `default_margins` on the invoice do not apply to the line item. Use `expand[]=margins` to expand each margin.
    """
    metadata: UntypedStripeObject[str]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Note that for line items whose `parent.type` is `subscription_item_details` and that weren't generated from an invoice item (`parent.subscription_item_details.invoice_item` is null), `metadata` reflects the current metadata from the subscription associated with the line item, unless the invoice line was directly updated with different metadata after creation.
    """
    object: Literal["line_item"]
    """
    String representing the object's type. Objects of the same type share the same value.
    """
    parent: Optional[Parent]
    """
    The parent that generated this line item.
    """
    period: Period
    pretax_credit_amounts: Optional[List[PretaxCreditAmount]]
    """
    Contains pretax credit amounts (ex: discount, credit grants, etc) that apply to this line item.
    """
    pricing: Optional[Pricing]
    """
    The pricing information of the line item.
    """
    quantity: Optional[int]
    """
    Quantity of units for the invoice line item in integer format, with any decimal precision truncated. For the line item's full-precision decimal quantity, use `quantity_decimal`. This field will be deprecated in favor of `quantity_decimal` in a future version. If the line item is a proration or subscription, the quantity of the subscription that the proration was computed for.
    """
    quantity_decimal: Optional[Decimal]
    """
    Non-negative decimal with at most 12 decimal places. The quantity of units for the line item.
    """
    subscription: Optional[ExpandableField["Subscription"]]
    subtotal: int
    """
    The subtotal of the line item, in cents (or local equivalent), before any discounts or taxes.
    """
    tax_calculation_reference: Optional[TaxCalculationReference]
    """
    The tax calculation identifiers of the line item.
    """
    taxes: Optional[List[Tax]]
    """
    The tax information of the line item.
    """

    @classmethod
    def modify(
        cls, invoice: str, line_item_id: str, **params
    ) -> "InvoiceLineItem":
        """
        Updates an invoice's line item. Some fields, such as tax_amounts, only live on the invoice line item,
        so they can only be updated through this endpoint. Other fields, such as amount, live on both the invoice
        item and the invoice line item, so updates on this endpoint will propagate to the invoice item as well.
        Updating an invoice's line item is only possible before the invoice is finalized.
        """
        url = "/v1/invoices/%s/lines/%s" % (
            sanitize_id(invoice),
            sanitize_id(line_item_id),
        )
        return cast(
            "InvoiceLineItem",
            cls._static_request(
                "post",
                url,
                params=params,
            ),
        )

    @classmethod
    async def modify_async(
        cls, invoice: str, line_item_id: str, **params
    ) -> "InvoiceLineItem":
        """
        Updates an invoice's line item. Some fields, such as tax_amounts, only live on the invoice line item,
        so they can only be updated through this endpoint. Other fields, such as amount, live on both the invoice
        item and the invoice line item, so updates on this endpoint will propagate to the invoice item as well.
        Updating an invoice's line item is only possible before the invoice is finalized.
        """
        url = "/v1/invoices/%s/lines/%s" % (
            sanitize_id(invoice),
            sanitize_id(line_item_id),
        )
        return cast(
            "InvoiceLineItem",
            await cls._static_request_async(
                "post",
                url,
                params=params,
            ),
        )

    _inner_class_types = {
        "discount_amounts": DiscountAmount,
        "margin_amounts": MarginAmount,
        "parent": Parent,
        "period": Period,
        "pretax_credit_amounts": PretaxCreditAmount,
        "pricing": Pricing,
        "tax_calculation_reference": TaxCalculationReference,
        "taxes": Tax,
    }
    _field_encodings = {"quantity_decimal": "decimal_string"}

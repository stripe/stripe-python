# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import StripeObject
from typing import ClassVar, Optional, Union
from typing_extensions import Literal


class PaymentIntentAmountDetailsLineItem(StripeObject):
    """
    A line item of a given PaymentIntent.
    """

    OBJECT_NAME: ClassVar[
        Literal["payment_intent_amount_details_line_item"]
    ] = "payment_intent_amount_details_line_item"

    class PaymentMethodOptions(StripeObject):
        class Card(StripeObject):
            class EvCharging(StripeObject):
                carbon_footprint_avoided_grams_co2: Optional[int]
                """
                The carbon footprint avoided by the charging session, in grams of CO2.
                """
                charging_ended_at: Optional[int]
                """
                The time the charging session ended, measured in seconds since the Unix epoch.
                """
                charging_power_output_capacity_kw: Optional[int]
                """
                The power output capacity of the charging station, in kilowatts (kW).
                """
                charging_started_at: Optional[int]
                """
                The time the charging session started, measured in seconds since the Unix epoch.
                """
                connector_type: Optional[str]
                """
                The type of connector used for the charging session.
                """
                estimated_range_added: Optional[int]
                """
                The estimated distance in kilometers or miles added to the vehicle during the charging session.
                """
                estimated_range_left: Optional[int]
                """
                The estimated distance in kilometers or miles remaining in the vehicle after the charging session.
                """
                maximum_power_dispensed_kw: Optional[int]
                """
                The maximum power dispensed during the charging session, in kilowatts (kW).
                """

            class FleetData(StripeObject):
                product_type: Optional[str]
                """
                The type of product being purchased at this line item.
                """
                service_type: Optional[str]
                """
                The type of service received at the acceptor location.
                """

            commodity_code: Optional[str]
            ev_charging: Optional[EvCharging]
            fleet_data: Optional[FleetData]
            _inner_class_types = {
                "ev_charging": EvCharging,
                "fleet_data": FleetData,
            }

        class CardPresent(StripeObject):
            class EvCharging(StripeObject):
                carbon_footprint_avoided_grams_co2: Optional[int]
                """
                The carbon footprint avoided by the charging session, in grams of CO2.
                """
                charging_ended_at: Optional[int]
                """
                The time the charging session ended, measured in seconds since the Unix epoch.
                """
                charging_power_output_capacity_kw: Optional[int]
                """
                The power output capacity of the charging station, in kilowatts (kW).
                """
                charging_started_at: Optional[int]
                """
                The time the charging session started, measured in seconds since the Unix epoch.
                """
                connector_type: Optional[str]
                """
                The type of connector used for the charging session.
                """
                estimated_range_added: Optional[int]
                """
                The estimated distance in kilometers or miles added to the vehicle during the charging session.
                """
                estimated_range_left: Optional[int]
                """
                The estimated distance in kilometers or miles remaining in the vehicle after the charging session.
                """
                maximum_power_dispensed_kw: Optional[int]
                """
                The maximum power dispensed during the charging session, in kilowatts (kW).
                """

            class FleetData(StripeObject):
                product_type: Optional[str]
                """
                The type of product being purchased at this line item.
                """
                service_type: Optional[str]
                """
                The type of service received at the acceptor location.
                """

            commodity_code: Optional[str]
            ev_charging: Optional[EvCharging]
            fleet_data: Optional[FleetData]
            _inner_class_types = {
                "ev_charging": EvCharging,
                "fleet_data": FleetData,
            }

        class Klarna(StripeObject):
            image_url: Optional[str]
            product_url: Optional[str]
            reference: Optional[str]
            subscription_reference: Optional[str]

        class Paypal(StripeObject):
            category: Optional[
                Union[
                    Literal["digital_goods", "donation", "physical_goods"], str
                ]
            ]
            """
            Type of the line item.
            """
            description: Optional[str]
            """
            Description of the line item.
            """
            sold_by: Optional[str]
            """
            The Stripe account ID of the connected account that sells the item. This is only needed when using [Separate Charges and Transfers](https://docs.stripe.com/connect/separate-charges-and-transfers).
            """

        card: Optional[Card]
        card_present: Optional[CardPresent]
        klarna: Optional[Klarna]
        paypal: Optional[Paypal]
        _inner_class_types = {
            "card": Card,
            "card_present": CardPresent,
            "klarna": Klarna,
            "paypal": Paypal,
        }

    class Tax(StripeObject):
        total_tax_amount: int
        """
        The total amount of tax on a single line item represented in the [smallest currency unit](https://docs.stripe.com/currencies#zero-decimal). Required for L3 rates. An integer greater than or equal to 0.

        This field is mutually exclusive with the `amount_details[tax][total_tax_amount]` field.
        """

    discount_amount: Optional[int]
    """
    The discount applied on this line item represented in the [smallest currency unit](https://docs.stripe.com/currencies#zero-decimal). An integer greater than 0.

    This field is mutually exclusive with the `amount_details[discount_amount]` field.
    """
    id: str
    """
    Unique identifier for the object.
    """
    object: Literal["payment_intent_amount_details_line_item"]
    """
    String representing the object's type. Objects of the same type share the same value.
    """
    payment_method_options: Optional[PaymentMethodOptions]
    """
    Payment method-specific information for line items.
    """
    product_code: Optional[str]
    """
    The product code of the line item, such as an SKU. Required for L3 rates. At most 12 characters long.
    """
    product_name: str
    """
    The product name of the line item. Required for L3 rates. At most 1024 characters long.

    For Cards, this field is truncated to 26 alphanumeric characters before being sent to the card networks. For PayPal, this field is truncated to 127 characters.
    """
    quantity: int
    """
    The quantity of items. Required for L3 rates. An integer greater than 0.
    """
    quantity_precision: Optional[int]
    """
    The number of decimal places implied in the quantity. For example, if quantity is 10000 and quantity_precision is 2, the actual quantity is 100.00. Defaults to 0 if not provided.
    """
    tax: Optional[Tax]
    """
    Contains information about the tax on the item.
    """
    unit_cost: int
    """
    The unit cost of the line item represented in the [smallest currency unit](https://docs.stripe.com/currencies#zero-decimal). Required for L3 rates. An integer greater than or equal to 0.
    """
    unit_cost_precision: Optional[int]
    """
    The number of decimal places implied in the unit_cost. For example, if unit_cost is 10000 and unit_cost_precision is 1, the actual unit cost is 1000.0. Defaults to 0 if not provided.
    """
    unit_of_measure: Optional[str]
    """
    A unit of measure for the line item, such as gallons, feet, meters, etc. Required for L3 rates. At most 12 alphanumeric characters long.
    """
    _inner_class_types = {
        "payment_method_options": PaymentMethodOptions,
        "tax": Tax,
    }

# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import StripeObject
from typing import ClassVar, Optional, Union
from typing_extensions import Literal


class PricingGroup(StripeObject):
    """
    A platform-owned group of accounts that inherit a pricing configuration.
    """

    OBJECT_NAME: ClassVar[Literal["pricing_group"]] = "pricing_group"
    display_name: str
    """
    Name of the group. Default groups are named Default.
    """
    id: str
    """
    Unique identifier for the object.
    """
    livemode: bool
    """
    If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.
    """
    object: Literal["pricing_group"]
    """
    String representing the object's type. Objects of the same type share the same value.
    """
    pricing_type: Union[Literal["instant_payouts", "payments"], str]
    """
    Product pricing governed by this group.
    """
    profile_config: Optional[str]
    """
    ID of the pricing configuration assigned to this group. Null if no configuration is assigned or its ID is unavailable.
    """
    type: Union[Literal["default", "named"], str]
    """
    Kind of pricing group.
    """

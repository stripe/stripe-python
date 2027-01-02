# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._expandable_field import ExpandableField
from stripe._stripe_object import StripeObject
from typing import ClassVar, Optional
from typing_extensions import Literal, TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._pricing_group import PricingGroup


class PricingGroupMembership(StripeObject):
    """
    A connected account's effective pricing groups.
    """

    OBJECT_NAME: ClassVar[Literal["pricing_group_membership"]] = (
        "pricing_group_membership"
    )
    instant_payouts_pricing_group: Optional[ExpandableField["PricingGroup"]]
    """
    Effective instant payouts pricing group. Null for custom pricing or when no default group exists.
    """
    livemode: bool
    """
    If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.
    """
    object: Literal["pricing_group_membership"]
    """
    String representing the object's type. Objects of the same type share the same value.
    """
    payments_pricing_group: Optional[ExpandableField["PricingGroup"]]
    """
    Effective payments pricing group. Null for custom pricing or when no default group exists.
    """

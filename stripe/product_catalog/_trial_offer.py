# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._createable_api_resource import CreateableAPIResource
from stripe._expandable_field import ExpandableField
from stripe._list_object import ListObject
from stripe._listable_api_resource import ListableAPIResource
from stripe._stripe_object import StripeObject
from stripe._updateable_api_resource import UpdateableAPIResource
from stripe._util import sanitize_id
from typing import ClassVar, Optional, Union, cast
from typing_extensions import Literal, Unpack, TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._price import Price
    from stripe.params.product_catalog._trial_offer_create_params import (
        TrialOfferCreateParams,
    )
    from stripe.params.product_catalog._trial_offer_list_params import (
        TrialOfferListParams,
    )
    from stripe.params.product_catalog._trial_offer_modify_params import (
        TrialOfferModifyParams,
    )
    from stripe.params.product_catalog._trial_offer_retrieve_params import (
        TrialOfferRetrieveParams,
    )


class TrialOffer(
    CreateableAPIResource["TrialOffer"],
    ListableAPIResource["TrialOffer"],
    UpdateableAPIResource["TrialOffer"],
):
    """
    Trial offers let you define free or paid introductory pricing for a subscription item.
    A TrialOffer specifies the price to charge during the trial, how many billing intervals
    the trial lasts, and what price the subscription item transitions to when the trial ends.
    You attach a TrialOffer to a subscription item
    using `items[current_trial][trial_offer]` when creating or updating a subscription.
    """

    OBJECT_NAME: ClassVar[Literal["product_catalog.trial_offer"]] = (
        "product_catalog.trial_offer"
    )

    class Duration(StripeObject):
        class Relative(StripeObject):
            iterations: int
            """
            The number of iterations of the price's interval for this trial offer.
            """

        relative: Optional[Relative]
        type: Union[Literal["relative", "timestamp"], str]
        """
        The type of trial offer duration.
        """
        _inner_class_types = {"relative": Relative}

    class EndBehavior(StripeObject):
        class Transition(StripeObject):
            price: ExpandableField["Price"]
            """
            The new price to use at the end of the trial offer period.
            """

        transition: Optional[Transition]
        type: Union[Literal["transition"], str]
        """
        The type of behavior when the trial offer ends.
        """
        _inner_class_types = {"transition": Transition}

    active: bool
    """
    Whether the trial offer is active. Set to false to archive the trial offer.
    """
    duration: Duration
    end_behavior: EndBehavior
    id: str
    """
    Unique identifier for the object.
    """
    livemode: bool
    """
    If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.
    """
    nickname: Optional[str]
    """
    A brief description of the trial offer, hidden from customers.
    """
    object: Literal["product_catalog.trial_offer"]
    """
    String representing the object's type. Objects of the same type share the same value.
    """
    price: ExpandableField["Price"]
    """
    The price during the trial offer.
    """

    @classmethod
    def create(
        cls, **params: Unpack["TrialOfferCreateParams"]
    ) -> "TrialOffer":
        """
        Creates a trial offer.
        """
        return cast(
            "TrialOffer",
            cls._static_request(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    @classmethod
    async def create_async(
        cls, **params: Unpack["TrialOfferCreateParams"]
    ) -> "TrialOffer":
        """
        Creates a trial offer.
        """
        return cast(
            "TrialOffer",
            await cls._static_request_async(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    @classmethod
    def list(
        cls, **params: Unpack["TrialOfferListParams"]
    ) -> ListObject["TrialOffer"]:
        """
        Returns a list of trial offers.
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
        cls, **params: Unpack["TrialOfferListParams"]
    ) -> ListObject["TrialOffer"]:
        """
        Returns a list of trial offers.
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
        cls, id: str, /, **params: Unpack["TrialOfferModifyParams"]
    ) -> "TrialOffer":
        """
        Updates the specified trial offer by setting the values of the parameters passed. Any parameters not provided are left unchanged.
        """
        url = "%s/%s" % (cls.class_url(), sanitize_id(id))
        return cast(
            "TrialOffer",
            cls._static_request(
                "post",
                url,
                params=params,
            ),
        )

    @classmethod
    async def modify_async(
        cls, id: str, /, **params: Unpack["TrialOfferModifyParams"]
    ) -> "TrialOffer":
        """
        Updates the specified trial offer by setting the values of the parameters passed. Any parameters not provided are left unchanged.
        """
        url = "%s/%s" % (cls.class_url(), sanitize_id(id))
        return cast(
            "TrialOffer",
            await cls._static_request_async(
                "post",
                url,
                params=params,
            ),
        )

    @classmethod
    def retrieve(
        cls, id: str, **params: Unpack["TrialOfferRetrieveParams"]
    ) -> "TrialOffer":
        """
        Retrieves the trial offer with the given ID.
        """
        instance = cls(id, **params)
        instance.refresh()
        return instance

    @classmethod
    async def retrieve_async(
        cls, id: str, **params: Unpack["TrialOfferRetrieveParams"]
    ) -> "TrialOffer":
        """
        Retrieves the trial offer with the given ID.
        """
        instance = cls(id, **params)
        await instance.refresh_async()
        return instance

    _inner_class_types = {"duration": Duration, "end_behavior": EndBehavior}

# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._api_resource import APIResource
from stripe._stripe_object import StripeObject
from stripe._util import class_method_variant, sanitize_id
from typing import ClassVar, List, Optional, Union, cast, overload
from typing_extensions import Literal, Unpack, TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._price import Price
    from stripe._pricing_experiment_assignment import (
        PricingExperimentAssignment,
    )
    from stripe.params._pricing_experiment_resolve_params import (
        PricingExperimentResolveParams,
    )
    from stripe.params._pricing_experiment_retrieve_params import (
        PricingExperimentRetrieveParams,
    )


class PricingExperiment(APIResource["PricingExperiment"]):
    """
    A pricing experiment tests a control Price against a treatment Price for one Product. Stripe assigns each visitor a variant and reports which Price performs better.
    """

    OBJECT_NAME: ClassVar[Literal["pricing_experiment"]] = "pricing_experiment"

    class Variant(StripeObject):
        allocation_percent: float
        """
        Share of visitors assigned this variant, from 0.0 to 100.0.
        """
        name: Union[Literal["control", "treatment"], str]
        """
        The variant's name.
        """
        price: "Price"
        """
        Prices define the unit cost, currency, and (optional) billing cycle for both recurring and one-time purchases of products.
        [Products](https://docs.stripe.com/api#products) help you track inventory or provisioning, and prices help you track payment terms. Different physical goods or levels of service should be represented by products, and pricing options should be represented by prices. This approach lets you change prices without having to change your provisioning scheme.

        For example, you might have a single "gold" product that has prices for $10/month, $100/year, and €9 once.

        Related guides: [Set up a subscription](https://docs.stripe.com/billing/subscriptions/set-up-subscription), [create an invoice](https://docs.stripe.com/billing/invoices/create), and more about [products and prices](https://docs.stripe.com/products-prices/overview).
        """

    created: int
    """
    Time at which the object was created. Measured in seconds since the Unix epoch.
    """
    ended_at: Optional[int]
    """
    When the experiment ended. Null while in progress, or when the end time is unknown.
    """
    id: str
    """
    Unique identifier for the object.
    """
    livemode: bool
    """
    Has the value `true` if the object exists in live mode or the value `false` if the object exists in test mode.
    """
    name: Optional[str]
    """
    The experiment's name, or null if it has none.
    """
    object: Literal["pricing_experiment"]
    product: str
    """
    ID of the Product this experiment tests.
    """
    status: Union[Literal["completed", "in_progress"], str]
    """
    `in_progress` while running, then `completed` once it reaches its scheduled end or is ended early.
    """
    variants: List[Variant]
    """
    The control and treatment variants. Each visitor is assigned one.
    """

    @classmethod
    def _cls_resolve(
        cls, id: str, /, **params: Unpack["PricingExperimentResolveParams"]
    ) -> "PricingExperimentAssignment":
        """
        Resolves a visitor's assignment for a pricing experiment and returns the Price to show. The first qualified
        resolution records the visitor's exposure, and repeat calls with the same visitor return the same assignment
        until the experiment ends.
        """
        return cast(
            "PricingExperimentAssignment",
            cls._static_request(
                "post",
                "/v1/pricing_experiments/{id}/resolve".format(
                    id=sanitize_id(id)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def resolve(
        id: str, /, **params: Unpack["PricingExperimentResolveParams"]
    ) -> "PricingExperimentAssignment":
        """
        Resolves a visitor's assignment for a pricing experiment and returns the Price to show. The first qualified
        resolution records the visitor's exposure, and repeat calls with the same visitor return the same assignment
        until the experiment ends.
        """
        ...

    @overload
    def resolve(
        self, **params: Unpack["PricingExperimentResolveParams"]
    ) -> "PricingExperimentAssignment":
        """
        Resolves a visitor's assignment for a pricing experiment and returns the Price to show. The first qualified
        resolution records the visitor's exposure, and repeat calls with the same visitor return the same assignment
        until the experiment ends.
        """
        ...

    @class_method_variant("_cls_resolve")
    def resolve(
        self, **params: Unpack["PricingExperimentResolveParams"]
    ) -> "PricingExperimentAssignment":
        """
        Resolves a visitor's assignment for a pricing experiment and returns the Price to show. The first qualified
        resolution records the visitor's exposure, and repeat calls with the same visitor return the same assignment
        until the experiment ends.
        """
        return cast(
            "PricingExperimentAssignment",
            self._request(
                "post",
                "/v1/pricing_experiments/{id}/resolve".format(
                    id=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_resolve_async(
        cls, id: str, /, **params: Unpack["PricingExperimentResolveParams"]
    ) -> "PricingExperimentAssignment":
        """
        Resolves a visitor's assignment for a pricing experiment and returns the Price to show. The first qualified
        resolution records the visitor's exposure, and repeat calls with the same visitor return the same assignment
        until the experiment ends.
        """
        return cast(
            "PricingExperimentAssignment",
            await cls._static_request_async(
                "post",
                "/v1/pricing_experiments/{id}/resolve".format(
                    id=sanitize_id(id)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def resolve_async(
        id: str, /, **params: Unpack["PricingExperimentResolveParams"]
    ) -> "PricingExperimentAssignment":
        """
        Resolves a visitor's assignment for a pricing experiment and returns the Price to show. The first qualified
        resolution records the visitor's exposure, and repeat calls with the same visitor return the same assignment
        until the experiment ends.
        """
        ...

    @overload
    async def resolve_async(
        self, **params: Unpack["PricingExperimentResolveParams"]
    ) -> "PricingExperimentAssignment":
        """
        Resolves a visitor's assignment for a pricing experiment and returns the Price to show. The first qualified
        resolution records the visitor's exposure, and repeat calls with the same visitor return the same assignment
        until the experiment ends.
        """
        ...

    @class_method_variant("_cls_resolve_async")
    async def resolve_async(
        self, **params: Unpack["PricingExperimentResolveParams"]
    ) -> "PricingExperimentAssignment":
        """
        Resolves a visitor's assignment for a pricing experiment and returns the Price to show. The first qualified
        resolution records the visitor's exposure, and repeat calls with the same visitor return the same assignment
        until the experiment ends.
        """
        return cast(
            "PricingExperimentAssignment",
            await self._request_async(
                "post",
                "/v1/pricing_experiments/{id}/resolve".format(
                    id=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def retrieve(
        cls, id: str, **params: Unpack["PricingExperimentRetrieveParams"]
    ) -> "PricingExperiment":
        """
        Retrieves a pricing experiment, including its status, end time, and variants.
        """
        instance = cls(id, **params)
        instance.refresh()
        return instance

    @classmethod
    async def retrieve_async(
        cls, id: str, **params: Unpack["PricingExperimentRetrieveParams"]
    ) -> "PricingExperiment":
        """
        Retrieves a pricing experiment, including its status, end time, and variants.
        """
        instance = cls(id, **params)
        await instance.refresh_async()
        return instance

    _inner_class_types = {"variants": Variant}

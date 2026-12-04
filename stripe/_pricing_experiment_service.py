# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_service import StripeService
from stripe._util import sanitize_id
from typing import Optional, cast
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._pricing_experiment import PricingExperiment
    from stripe._pricing_experiment_assignment import (
        PricingExperimentAssignment,
    )
    from stripe._request_options import RequestOptions
    from stripe.params._pricing_experiment_resolve_params import (
        PricingExperimentResolveParams,
    )
    from stripe.params._pricing_experiment_retrieve_params import (
        PricingExperimentRetrieveParams,
    )


class PricingExperimentService(StripeService):
    def retrieve(
        self,
        id: str,
        /,
        params: Optional["PricingExperimentRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "PricingExperiment":
        """
        Retrieves a pricing experiment, including its status, end time, and variants.
        """
        return cast(
            "PricingExperiment",
            self._request(
                "get",
                "/v1/pricing_experiments/{id}".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def retrieve_async(
        self,
        id: str,
        /,
        params: Optional["PricingExperimentRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "PricingExperiment":
        """
        Retrieves a pricing experiment, including its status, end time, and variants.
        """
        return cast(
            "PricingExperiment",
            await self._request_async(
                "get",
                "/v1/pricing_experiments/{id}".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def resolve(
        self,
        id: str,
        /,
        params: "PricingExperimentResolveParams",
        options: Optional["RequestOptions"] = None,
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
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def resolve_async(
        self,
        id: str,
        /,
        params: "PricingExperimentResolveParams",
        options: Optional["RequestOptions"] = None,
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
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

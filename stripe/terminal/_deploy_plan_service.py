# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_service import StripeService
from stripe._util import sanitize_id
from typing import Optional, cast
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._list_object import ListObject
    from stripe._request_options import RequestOptions
    from stripe.params.terminal._deploy_plan_activate_params import (
        DeployPlanActivateParams,
    )
    from stripe.params.terminal._deploy_plan_advance_params import (
        DeployPlanAdvanceParams,
    )
    from stripe.params.terminal._deploy_plan_create_params import (
        DeployPlanCreateParams,
    )
    from stripe.params.terminal._deploy_plan_list_params import (
        DeployPlanListParams,
    )
    from stripe.params.terminal._deploy_plan_pause_params import (
        DeployPlanPauseParams,
    )
    from stripe.params.terminal._deploy_plan_retrieve_params import (
        DeployPlanRetrieveParams,
    )
    from stripe.terminal._deploy_plan import DeployPlan


class DeployPlanService(StripeService):
    def list(
        self,
        params: Optional["DeployPlanListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[DeployPlan]":
        """
        Returns a list of DeployPlan objects.
        """
        return cast(
            "ListObject[DeployPlan]",
            self._request(
                "get",
                "/v1/terminal/deploy_plans",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def list_async(
        self,
        params: Optional["DeployPlanListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[DeployPlan]":
        """
        Returns a list of DeployPlan objects.
        """
        return cast(
            "ListObject[DeployPlan]",
            await self._request_async(
                "get",
                "/v1/terminal/deploy_plans",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def create(
        self,
        params: "DeployPlanCreateParams",
        options: Optional["RequestOptions"] = None,
    ) -> "DeployPlan":
        """
        Creates a new DeployPlan object.
        """
        return cast(
            "DeployPlan",
            self._request(
                "post",
                "/v1/terminal/deploy_plans",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def create_async(
        self,
        params: "DeployPlanCreateParams",
        options: Optional["RequestOptions"] = None,
    ) -> "DeployPlan":
        """
        Creates a new DeployPlan object.
        """
        return cast(
            "DeployPlan",
            await self._request_async(
                "post",
                "/v1/terminal/deploy_plans",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def retrieve(
        self,
        deploy_plan: str,
        /,
        params: Optional["DeployPlanRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeployPlan":
        """
        Retrieve a DeployPlan object.
        """
        return cast(
            "DeployPlan",
            self._request(
                "get",
                "/v1/terminal/deploy_plans/{deploy_plan}".format(
                    deploy_plan=sanitize_id(deploy_plan),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def retrieve_async(
        self,
        deploy_plan: str,
        /,
        params: Optional["DeployPlanRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeployPlan":
        """
        Retrieve a DeployPlan object.
        """
        return cast(
            "DeployPlan",
            await self._request_async(
                "get",
                "/v1/terminal/deploy_plans/{deploy_plan}".format(
                    deploy_plan=sanitize_id(deploy_plan),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def activate(
        self,
        deploy_plan: str,
        /,
        params: Optional["DeployPlanActivateParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeployPlan":
        """
        Moving DeployPlan to activated state.
        """
        return cast(
            "DeployPlan",
            self._request(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/activate".format(
                    deploy_plan=sanitize_id(deploy_plan),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def activate_async(
        self,
        deploy_plan: str,
        /,
        params: Optional["DeployPlanActivateParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeployPlan":
        """
        Moving DeployPlan to activated state.
        """
        return cast(
            "DeployPlan",
            await self._request_async(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/activate".format(
                    deploy_plan=sanitize_id(deploy_plan),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def advance(
        self,
        deploy_plan: str,
        /,
        params: "DeployPlanAdvanceParams",
        options: Optional["RequestOptions"] = None,
    ) -> "DeployPlan":
        """
        Advancing progress DeployPlan object to next rollout stage.
        """
        return cast(
            "DeployPlan",
            self._request(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/advance".format(
                    deploy_plan=sanitize_id(deploy_plan),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def advance_async(
        self,
        deploy_plan: str,
        /,
        params: "DeployPlanAdvanceParams",
        options: Optional["RequestOptions"] = None,
    ) -> "DeployPlan":
        """
        Advancing progress DeployPlan object to next rollout stage.
        """
        return cast(
            "DeployPlan",
            await self._request_async(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/advance".format(
                    deploy_plan=sanitize_id(deploy_plan),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def pause(
        self,
        deploy_plan: str,
        /,
        params: Optional["DeployPlanPauseParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeployPlan":
        """
        Moving DeployPlan to paused state.
        """
        return cast(
            "DeployPlan",
            self._request(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/pause".format(
                    deploy_plan=sanitize_id(deploy_plan),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def pause_async(
        self,
        deploy_plan: str,
        /,
        params: Optional["DeployPlanPauseParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeployPlan":
        """
        Moving DeployPlan to paused state.
        """
        return cast(
            "DeployPlan",
            await self._request_async(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/pause".format(
                    deploy_plan=sanitize_id(deploy_plan),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_service import StripeService
from stripe._util import sanitize_id
from typing import Optional, cast
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._list_object import ListObject
    from stripe._request_options import RequestOptions
    from stripe.params.terminal._device_deploy_group_create_params import (
        DeviceDeployGroupCreateParams,
    )
    from stripe.params.terminal._device_deploy_group_delete_params import (
        DeviceDeployGroupDeleteParams,
    )
    from stripe.params.terminal._device_deploy_group_list_params import (
        DeviceDeployGroupListParams,
    )
    from stripe.params.terminal._device_deploy_group_retrieve_params import (
        DeviceDeployGroupRetrieveParams,
    )
    from stripe.params.terminal._device_deploy_group_update_params import (
        DeviceDeployGroupUpdateParams,
    )
    from stripe.terminal._device_deploy_group import DeviceDeployGroup


class DeviceDeployGroupService(StripeService):
    def delete(
        self,
        device_deploy_group: str,
        /,
        params: Optional["DeviceDeployGroupDeleteParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceDeployGroup":
        """
        Deletes a DeviceDeployGroup object. Remove all location assignments from the deploy group before deleting it.
        """
        return cast(
            "DeviceDeployGroup",
            self._request(
                "delete",
                "/v1/terminal/device_deploy_groups/{device_deploy_group}".format(
                    device_deploy_group=sanitize_id(device_deploy_group),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def delete_async(
        self,
        device_deploy_group: str,
        /,
        params: Optional["DeviceDeployGroupDeleteParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceDeployGroup":
        """
        Deletes a DeviceDeployGroup object. Remove all location assignments from the deploy group before deleting it.
        """
        return cast(
            "DeviceDeployGroup",
            await self._request_async(
                "delete",
                "/v1/terminal/device_deploy_groups/{device_deploy_group}".format(
                    device_deploy_group=sanitize_id(device_deploy_group),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def retrieve(
        self,
        device_deploy_group: str,
        /,
        params: Optional["DeviceDeployGroupRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceDeployGroup":
        """
        Retrieves a DeviceDeployGroup object.
        """
        return cast(
            "DeviceDeployGroup",
            self._request(
                "get",
                "/v1/terminal/device_deploy_groups/{device_deploy_group}".format(
                    device_deploy_group=sanitize_id(device_deploy_group),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def retrieve_async(
        self,
        device_deploy_group: str,
        /,
        params: Optional["DeviceDeployGroupRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceDeployGroup":
        """
        Retrieves a DeviceDeployGroup object.
        """
        return cast(
            "DeviceDeployGroup",
            await self._request_async(
                "get",
                "/v1/terminal/device_deploy_groups/{device_deploy_group}".format(
                    device_deploy_group=sanitize_id(device_deploy_group),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def update(
        self,
        device_deploy_group: str,
        /,
        params: Optional["DeviceDeployGroupUpdateParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceDeployGroup":
        """
        Updates a new DeviceDeployGroup object.
        """
        return cast(
            "DeviceDeployGroup",
            self._request(
                "post",
                "/v1/terminal/device_deploy_groups/{device_deploy_group}".format(
                    device_deploy_group=sanitize_id(device_deploy_group),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def update_async(
        self,
        device_deploy_group: str,
        /,
        params: Optional["DeviceDeployGroupUpdateParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceDeployGroup":
        """
        Updates a new DeviceDeployGroup object.
        """
        return cast(
            "DeviceDeployGroup",
            await self._request_async(
                "post",
                "/v1/terminal/device_deploy_groups/{device_deploy_group}".format(
                    device_deploy_group=sanitize_id(device_deploy_group),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def list(
        self,
        params: Optional["DeviceDeployGroupListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[DeviceDeployGroup]":
        """
        Returns a list of DeviceDeployGroup objects.
        """
        return cast(
            "ListObject[DeviceDeployGroup]",
            self._request(
                "get",
                "/v1/terminal/device_deploy_groups",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def list_async(
        self,
        params: Optional["DeviceDeployGroupListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[DeviceDeployGroup]":
        """
        Returns a list of DeviceDeployGroup objects.
        """
        return cast(
            "ListObject[DeviceDeployGroup]",
            await self._request_async(
                "get",
                "/v1/terminal/device_deploy_groups",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def create(
        self,
        params: "DeviceDeployGroupCreateParams",
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceDeployGroup":
        """
        Creates a new DeviceDeployGroup object.
        """
        return cast(
            "DeviceDeployGroup",
            self._request(
                "post",
                "/v1/terminal/device_deploy_groups",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def create_async(
        self,
        params: "DeviceDeployGroupCreateParams",
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceDeployGroup":
        """
        Creates a new DeviceDeployGroup object.
        """
        return cast(
            "DeviceDeployGroup",
            await self._request_async(
                "post",
                "/v1/terminal/device_deploy_groups",
                base_address="api",
                params=params,
                options=options,
            ),
        )

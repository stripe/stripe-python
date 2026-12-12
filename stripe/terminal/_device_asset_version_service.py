# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_service import StripeService
from stripe._util import sanitize_id
from typing import Optional, cast
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._list_object import ListObject
    from stripe._request_options import RequestOptions
    from stripe.params.terminal._device_asset_version_archive_params import (
        DeviceAssetVersionArchiveParams,
    )
    from stripe.params.terminal._device_asset_version_create_params import (
        DeviceAssetVersionCreateParams,
    )
    from stripe.params.terminal._device_asset_version_list_params import (
        DeviceAssetVersionListParams,
    )
    from stripe.params.terminal._device_asset_version_retrieve_params import (
        DeviceAssetVersionRetrieveParams,
    )
    from stripe.params.terminal._device_asset_version_unarchive_params import (
        DeviceAssetVersionUnarchiveParams,
    )
    from stripe.params.terminal._device_asset_version_update_params import (
        DeviceAssetVersionUpdateParams,
    )
    from stripe.terminal._device_asset_version import DeviceAssetVersion


class DeviceAssetVersionService(StripeService):
    def list(
        self,
        params: "DeviceAssetVersionListParams",
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[DeviceAssetVersion]":
        """
        Returns a list of DeviceAssetVersion objects.
        """
        return cast(
            "ListObject[DeviceAssetVersion]",
            self._request(
                "get",
                "/v1/terminal/device_asset_versions",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def list_async(
        self,
        params: "DeviceAssetVersionListParams",
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[DeviceAssetVersion]":
        """
        Returns a list of DeviceAssetVersion objects.
        """
        return cast(
            "ListObject[DeviceAssetVersion]",
            await self._request_async(
                "get",
                "/v1/terminal/device_asset_versions",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def create(
        self,
        params: "DeviceAssetVersionCreateParams",
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAssetVersion":
        """
        Creates a new DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            self._request(
                "post",
                "/v1/terminal/device_asset_versions",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def create_async(
        self,
        params: "DeviceAssetVersionCreateParams",
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAssetVersion":
        """
        Creates a new DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            await self._request_async(
                "post",
                "/v1/terminal/device_asset_versions",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def retrieve(
        self,
        device_asset_version: str,
        /,
        params: Optional["DeviceAssetVersionRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAssetVersion":
        """
        Retrieve a DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            self._request(
                "get",
                "/v1/terminal/device_asset_versions/{device_asset_version}".format(
                    device_asset_version=sanitize_id(device_asset_version),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def retrieve_async(
        self,
        device_asset_version: str,
        /,
        params: Optional["DeviceAssetVersionRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAssetVersion":
        """
        Retrieve a DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            await self._request_async(
                "get",
                "/v1/terminal/device_asset_versions/{device_asset_version}".format(
                    device_asset_version=sanitize_id(device_asset_version),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def update(
        self,
        device_asset_version: str,
        /,
        params: Optional["DeviceAssetVersionUpdateParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAssetVersion":
        """
        Update a DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            self._request(
                "post",
                "/v1/terminal/device_asset_versions/{device_asset_version}".format(
                    device_asset_version=sanitize_id(device_asset_version),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def update_async(
        self,
        device_asset_version: str,
        /,
        params: Optional["DeviceAssetVersionUpdateParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAssetVersion":
        """
        Update a DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            await self._request_async(
                "post",
                "/v1/terminal/device_asset_versions/{device_asset_version}".format(
                    device_asset_version=sanitize_id(device_asset_version),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def archive(
        self,
        device_asset_version: str,
        /,
        params: Optional["DeviceAssetVersionArchiveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAssetVersion":
        """
        Archives a DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            self._request(
                "post",
                "/v1/terminal/device_asset_versions/{device_asset_version}/archive".format(
                    device_asset_version=sanitize_id(device_asset_version),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def archive_async(
        self,
        device_asset_version: str,
        /,
        params: Optional["DeviceAssetVersionArchiveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAssetVersion":
        """
        Archives a DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            await self._request_async(
                "post",
                "/v1/terminal/device_asset_versions/{device_asset_version}/archive".format(
                    device_asset_version=sanitize_id(device_asset_version),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def unarchive(
        self,
        device_asset_version: str,
        /,
        params: Optional["DeviceAssetVersionUnarchiveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAssetVersion":
        """
        Unarchives a DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            self._request(
                "post",
                "/v1/terminal/device_asset_versions/{device_asset_version}/unarchive".format(
                    device_asset_version=sanitize_id(device_asset_version),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def unarchive_async(
        self,
        device_asset_version: str,
        /,
        params: Optional["DeviceAssetVersionUnarchiveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAssetVersion":
        """
        Unarchives a DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            await self._request_async(
                "post",
                "/v1/terminal/device_asset_versions/{device_asset_version}/unarchive".format(
                    device_asset_version=sanitize_id(device_asset_version),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

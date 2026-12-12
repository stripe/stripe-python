# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_service import StripeService
from stripe._util import sanitize_id
from typing import Optional, cast
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._list_object import ListObject
    from stripe._request_options import RequestOptions
    from stripe.params.terminal._device_asset_archive_params import (
        DeviceAssetArchiveParams,
    )
    from stripe.params.terminal._device_asset_create_params import (
        DeviceAssetCreateParams,
    )
    from stripe.params.terminal._device_asset_list_params import (
        DeviceAssetListParams,
    )
    from stripe.params.terminal._device_asset_retrieve_params import (
        DeviceAssetRetrieveParams,
    )
    from stripe.params.terminal._device_asset_unarchive_params import (
        DeviceAssetUnarchiveParams,
    )
    from stripe.terminal._device_asset import DeviceAsset


class DeviceAssetService(StripeService):
    def list(
        self,
        params: Optional["DeviceAssetListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[DeviceAsset]":
        """
        Returns a list of DeviceAsset objects.
        """
        return cast(
            "ListObject[DeviceAsset]",
            self._request(
                "get",
                "/v1/terminal/device_assets",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def list_async(
        self,
        params: Optional["DeviceAssetListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[DeviceAsset]":
        """
        Returns a list of DeviceAsset objects.
        """
        return cast(
            "ListObject[DeviceAsset]",
            await self._request_async(
                "get",
                "/v1/terminal/device_assets",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def create(
        self,
        params: "DeviceAssetCreateParams",
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAsset":
        """
        Creates a new DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            self._request(
                "post",
                "/v1/terminal/device_assets",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def create_async(
        self,
        params: "DeviceAssetCreateParams",
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAsset":
        """
        Creates a new DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            await self._request_async(
                "post",
                "/v1/terminal/device_assets",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def retrieve(
        self,
        device_asset: str,
        /,
        params: Optional["DeviceAssetRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAsset":
        """
        Retrieve a DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            self._request(
                "get",
                "/v1/terminal/device_assets/{device_asset}".format(
                    device_asset=sanitize_id(device_asset),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def retrieve_async(
        self,
        device_asset: str,
        /,
        params: Optional["DeviceAssetRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAsset":
        """
        Retrieve a DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            await self._request_async(
                "get",
                "/v1/terminal/device_assets/{device_asset}".format(
                    device_asset=sanitize_id(device_asset),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def archive(
        self,
        device_asset: str,
        /,
        params: Optional["DeviceAssetArchiveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAsset":
        """
        Archives a DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            self._request(
                "post",
                "/v1/terminal/device_assets/{device_asset}/archive".format(
                    device_asset=sanitize_id(device_asset),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def archive_async(
        self,
        device_asset: str,
        /,
        params: Optional["DeviceAssetArchiveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAsset":
        """
        Archives a DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            await self._request_async(
                "post",
                "/v1/terminal/device_assets/{device_asset}/archive".format(
                    device_asset=sanitize_id(device_asset),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def unarchive(
        self,
        device_asset: str,
        /,
        params: Optional["DeviceAssetUnarchiveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAsset":
        """
        Unarchives a DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            self._request(
                "post",
                "/v1/terminal/device_assets/{device_asset}/unarchive".format(
                    device_asset=sanitize_id(device_asset),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def unarchive_async(
        self,
        device_asset: str,
        /,
        params: Optional["DeviceAssetUnarchiveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeviceAsset":
        """
        Unarchives a DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            await self._request_async(
                "post",
                "/v1/terminal/device_assets/{device_asset}/unarchive".format(
                    device_asset=sanitize_id(device_asset),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

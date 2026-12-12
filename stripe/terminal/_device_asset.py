# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._createable_api_resource import CreateableAPIResource
from stripe._list_object import ListObject
from stripe._listable_api_resource import ListableAPIResource
from stripe._stripe_object import StripeObject
from stripe._util import class_method_variant, sanitize_id
from typing import ClassVar, Optional, Union, cast, overload
from typing_extensions import Literal, Unpack, TYPE_CHECKING

if TYPE_CHECKING:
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


class DeviceAsset(
    CreateableAPIResource["DeviceAsset"],
    ListableAPIResource["DeviceAsset"],
):
    """
    A DeviceAsset includes metadata to define an asset class for a device.
    """

    OBJECT_NAME: ClassVar[Literal["terminal.device_asset"]] = (
        "terminal.device_asset"
    )

    class AndroidApk(StripeObject):
        package_name: str
        """
        Package name of this Android APK
        """

    android_apk: Optional[AndroidApk]
    created: int
    """
    Time at which the object was created. Measured in seconds since the Unix epoch.
    """
    id: str
    """
    Unique identifier for the object.
    """
    livemode: bool
    """
    If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.
    """
    name: str
    """
    Name of this device asset
    """
    object: Literal["terminal.device_asset"]
    """
    String representing the object's type. Objects of the same type share the same value.
    """
    status: Union[Literal["active", "archived"], str]
    """
    Status of this device asset
    """
    type: Union[Literal["android_apk"], str]
    """
    Type of this device asset
    """

    @classmethod
    def _cls_archive(
        cls, device_asset: str, /, **params: Unpack["DeviceAssetArchiveParams"]
    ) -> "DeviceAsset":
        """
        Archives a DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            cls._static_request(
                "post",
                "/v1/terminal/device_assets/{device_asset}/archive".format(
                    device_asset=sanitize_id(device_asset)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def archive(
        device_asset: str, /, **params: Unpack["DeviceAssetArchiveParams"]
    ) -> "DeviceAsset":
        """
        Archives a DeviceAsset object.
        """
        ...

    @overload
    def archive(
        self, **params: Unpack["DeviceAssetArchiveParams"]
    ) -> "DeviceAsset":
        """
        Archives a DeviceAsset object.
        """
        ...

    @class_method_variant("_cls_archive")
    def archive(
        self, **params: Unpack["DeviceAssetArchiveParams"]
    ) -> "DeviceAsset":
        """
        Archives a DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            self._request(
                "post",
                "/v1/terminal/device_assets/{device_asset}/archive".format(
                    device_asset=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_archive_async(
        cls, device_asset: str, /, **params: Unpack["DeviceAssetArchiveParams"]
    ) -> "DeviceAsset":
        """
        Archives a DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            await cls._static_request_async(
                "post",
                "/v1/terminal/device_assets/{device_asset}/archive".format(
                    device_asset=sanitize_id(device_asset)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def archive_async(
        device_asset: str, /, **params: Unpack["DeviceAssetArchiveParams"]
    ) -> "DeviceAsset":
        """
        Archives a DeviceAsset object.
        """
        ...

    @overload
    async def archive_async(
        self, **params: Unpack["DeviceAssetArchiveParams"]
    ) -> "DeviceAsset":
        """
        Archives a DeviceAsset object.
        """
        ...

    @class_method_variant("_cls_archive_async")
    async def archive_async(
        self, **params: Unpack["DeviceAssetArchiveParams"]
    ) -> "DeviceAsset":
        """
        Archives a DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            await self._request_async(
                "post",
                "/v1/terminal/device_assets/{device_asset}/archive".format(
                    device_asset=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def create(
        cls, **params: Unpack["DeviceAssetCreateParams"]
    ) -> "DeviceAsset":
        """
        Creates a new DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            cls._static_request(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    @classmethod
    async def create_async(
        cls, **params: Unpack["DeviceAssetCreateParams"]
    ) -> "DeviceAsset":
        """
        Creates a new DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            await cls._static_request_async(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    @classmethod
    def list(
        cls, **params: Unpack["DeviceAssetListParams"]
    ) -> ListObject["DeviceAsset"]:
        """
        Returns a list of DeviceAsset objects.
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
        cls, **params: Unpack["DeviceAssetListParams"]
    ) -> ListObject["DeviceAsset"]:
        """
        Returns a list of DeviceAsset objects.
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
    def retrieve(
        cls, id: str, **params: Unpack["DeviceAssetRetrieveParams"]
    ) -> "DeviceAsset":
        """
        Retrieve a DeviceAsset object.
        """
        instance = cls(id, **params)
        instance.refresh()
        return instance

    @classmethod
    async def retrieve_async(
        cls, id: str, **params: Unpack["DeviceAssetRetrieveParams"]
    ) -> "DeviceAsset":
        """
        Retrieve a DeviceAsset object.
        """
        instance = cls(id, **params)
        await instance.refresh_async()
        return instance

    @classmethod
    def _cls_unarchive(
        cls,
        device_asset: str,
        /,
        **params: Unpack["DeviceAssetUnarchiveParams"],
    ) -> "DeviceAsset":
        """
        Unarchives a DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            cls._static_request(
                "post",
                "/v1/terminal/device_assets/{device_asset}/unarchive".format(
                    device_asset=sanitize_id(device_asset)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def unarchive(
        device_asset: str, /, **params: Unpack["DeviceAssetUnarchiveParams"]
    ) -> "DeviceAsset":
        """
        Unarchives a DeviceAsset object.
        """
        ...

    @overload
    def unarchive(
        self, **params: Unpack["DeviceAssetUnarchiveParams"]
    ) -> "DeviceAsset":
        """
        Unarchives a DeviceAsset object.
        """
        ...

    @class_method_variant("_cls_unarchive")
    def unarchive(
        self, **params: Unpack["DeviceAssetUnarchiveParams"]
    ) -> "DeviceAsset":
        """
        Unarchives a DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            self._request(
                "post",
                "/v1/terminal/device_assets/{device_asset}/unarchive".format(
                    device_asset=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_unarchive_async(
        cls,
        device_asset: str,
        /,
        **params: Unpack["DeviceAssetUnarchiveParams"],
    ) -> "DeviceAsset":
        """
        Unarchives a DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            await cls._static_request_async(
                "post",
                "/v1/terminal/device_assets/{device_asset}/unarchive".format(
                    device_asset=sanitize_id(device_asset)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def unarchive_async(
        device_asset: str, /, **params: Unpack["DeviceAssetUnarchiveParams"]
    ) -> "DeviceAsset":
        """
        Unarchives a DeviceAsset object.
        """
        ...

    @overload
    async def unarchive_async(
        self, **params: Unpack["DeviceAssetUnarchiveParams"]
    ) -> "DeviceAsset":
        """
        Unarchives a DeviceAsset object.
        """
        ...

    @class_method_variant("_cls_unarchive_async")
    async def unarchive_async(
        self, **params: Unpack["DeviceAssetUnarchiveParams"]
    ) -> "DeviceAsset":
        """
        Unarchives a DeviceAsset object.
        """
        return cast(
            "DeviceAsset",
            await self._request_async(
                "post",
                "/v1/terminal/device_assets/{device_asset}/unarchive".format(
                    device_asset=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    _inner_class_types = {"android_apk": AndroidApk}

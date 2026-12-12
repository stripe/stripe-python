# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._createable_api_resource import CreateableAPIResource
from stripe._deletable_api_resource import DeletableAPIResource
from stripe._expandable_field import ExpandableField
from stripe._list_object import ListObject
from stripe._listable_api_resource import ListableAPIResource
from stripe._stripe_object import StripeObject
from stripe._updateable_api_resource import UpdateableAPIResource
from stripe._util import class_method_variant, sanitize_id
from typing import ClassVar, List, Optional, Union, cast, overload
from typing_extensions import Literal, Unpack, TYPE_CHECKING

if TYPE_CHECKING:
    from stripe.params.terminal._device_deploy_group_create_params import (
        DeviceDeployGroupCreateParams,
    )
    from stripe.params.terminal._device_deploy_group_delete_params import (
        DeviceDeployGroupDeleteParams,
    )
    from stripe.params.terminal._device_deploy_group_list_params import (
        DeviceDeployGroupListParams,
    )
    from stripe.params.terminal._device_deploy_group_modify_params import (
        DeviceDeployGroupModifyParams,
    )
    from stripe.params.terminal._device_deploy_group_retrieve_params import (
        DeviceDeployGroupRetrieveParams,
    )
    from stripe.terminal._device_asset_version import DeviceAssetVersion


class DeviceDeployGroup(
    CreateableAPIResource["DeviceDeployGroup"],
    DeletableAPIResource["DeviceDeployGroup"],
    ListableAPIResource["DeviceDeployGroup"],
    UpdateableAPIResource["DeviceDeployGroup"],
):
    """
    A device deploy group represents the deployable device assets for a set of readers with the same device type at a particular location.
    """

    OBJECT_NAME: ClassVar[Literal["terminal.device_deploy_group"]] = (
        "terminal.device_deploy_group"
    )

    class PreferredDeviceAssets(StripeObject):
        class AndroidApk(StripeObject):
            default_launch_app: Optional[str]
            """
            ID of the DeviceAsset for the app that launches automatically when the device starts
            """

        android_apk: AndroidApk
        """
        Preferred Android APK device assets
        """
        _inner_class_types = {"android_apk": AndroidApk}

    compatible_device_types: List[
        Union[
            Literal[
                "stripe_s700",
                "stripe_s700_devkit",
                "stripe_s710",
                "stripe_s710_devkit",
                "stripe_t600",
                "stripe_t600_devkit",
                "verifone_ux700",
                "verifone_ux700_devkit",
                "verifone_v660p",
                "verifone_v660p_devkit",
            ],
            str,
        ]
    ]
    """
    List of compatible device types for this deploy group
    """
    connected_devices_last_24_hours_count: int
    """
    Number of devices served assets from this device deploy group within the last 24 hours.
    """
    created: int
    """
    Time at which the object was created. Measured in seconds since the Unix epoch.
    """
    current_device_asset_versions: List[ExpandableField["DeviceAssetVersion"]]
    """
    A list of device asset versions currently in this device deploy group
    """
    deleted: Optional[Literal[True]]
    """
    Always true for a deleted object
    """
    id: str
    """
    Unique identifier for the object.
    """
    is_default: bool
    """
    Whether or not this is the default device deploy group
    """
    livemode: bool
    """
    If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.
    """
    name: str
    """
    Name of this device deploy group
    """
    object: Literal["terminal.device_deploy_group"]
    """
    String representing the object's type. Objects of the same type share the same value.
    """
    preferred_device_assets: PreferredDeviceAssets
    """
    Preferred device assets to use for the deployment
    """
    total_device_count: int
    """
    Number of devices assigned to this device deploy group.
    """

    @classmethod
    def create(
        cls, **params: Unpack["DeviceDeployGroupCreateParams"]
    ) -> "DeviceDeployGroup":
        """
        Creates a new DeviceDeployGroup object.
        """
        return cast(
            "DeviceDeployGroup",
            cls._static_request(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    @classmethod
    async def create_async(
        cls, **params: Unpack["DeviceDeployGroupCreateParams"]
    ) -> "DeviceDeployGroup":
        """
        Creates a new DeviceDeployGroup object.
        """
        return cast(
            "DeviceDeployGroup",
            await cls._static_request_async(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    @classmethod
    def _cls_delete(
        cls, sid: str, /, **params: Unpack["DeviceDeployGroupDeleteParams"]
    ) -> "DeviceDeployGroup":
        """
        Deletes a DeviceDeployGroup object. Remove all location assignments from the deploy group before deleting it.
        """
        url = "%s/%s" % (cls.class_url(), sanitize_id(sid))
        return cast(
            "DeviceDeployGroup",
            cls._static_request(
                "delete",
                url,
                params=params,
            ),
        )

    @overload
    @staticmethod
    def delete(
        sid: str, /, **params: Unpack["DeviceDeployGroupDeleteParams"]
    ) -> "DeviceDeployGroup":
        """
        Deletes a DeviceDeployGroup object. Remove all location assignments from the deploy group before deleting it.
        """
        ...

    @overload
    def delete(
        self, **params: Unpack["DeviceDeployGroupDeleteParams"]
    ) -> "DeviceDeployGroup":
        """
        Deletes a DeviceDeployGroup object. Remove all location assignments from the deploy group before deleting it.
        """
        ...

    @class_method_variant("_cls_delete")
    def delete(
        self, **params: Unpack["DeviceDeployGroupDeleteParams"]
    ) -> "DeviceDeployGroup":
        """
        Deletes a DeviceDeployGroup object. Remove all location assignments from the deploy group before deleting it.
        """
        return self._request_and_refresh(
            "delete",
            self.instance_url(),
            params=params,
        )

    @classmethod
    async def _cls_delete_async(
        cls, sid: str, /, **params: Unpack["DeviceDeployGroupDeleteParams"]
    ) -> "DeviceDeployGroup":
        """
        Deletes a DeviceDeployGroup object. Remove all location assignments from the deploy group before deleting it.
        """
        url = "%s/%s" % (cls.class_url(), sanitize_id(sid))
        return cast(
            "DeviceDeployGroup",
            await cls._static_request_async(
                "delete",
                url,
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def delete_async(
        sid: str, /, **params: Unpack["DeviceDeployGroupDeleteParams"]
    ) -> "DeviceDeployGroup":
        """
        Deletes a DeviceDeployGroup object. Remove all location assignments from the deploy group before deleting it.
        """
        ...

    @overload
    async def delete_async(
        self, **params: Unpack["DeviceDeployGroupDeleteParams"]
    ) -> "DeviceDeployGroup":
        """
        Deletes a DeviceDeployGroup object. Remove all location assignments from the deploy group before deleting it.
        """
        ...

    @class_method_variant("_cls_delete_async")
    async def delete_async(
        self, **params: Unpack["DeviceDeployGroupDeleteParams"]
    ) -> "DeviceDeployGroup":
        """
        Deletes a DeviceDeployGroup object. Remove all location assignments from the deploy group before deleting it.
        """
        return await self._request_and_refresh_async(
            "delete",
            self.instance_url(),
            params=params,
        )

    @classmethod
    def list(
        cls, **params: Unpack["DeviceDeployGroupListParams"]
    ) -> ListObject["DeviceDeployGroup"]:
        """
        Returns a list of DeviceDeployGroup objects.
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
        cls, **params: Unpack["DeviceDeployGroupListParams"]
    ) -> ListObject["DeviceDeployGroup"]:
        """
        Returns a list of DeviceDeployGroup objects.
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
        cls, id: str, /, **params: Unpack["DeviceDeployGroupModifyParams"]
    ) -> "DeviceDeployGroup":
        """
        Updates a new DeviceDeployGroup object.
        """
        url = "%s/%s" % (cls.class_url(), sanitize_id(id))
        return cast(
            "DeviceDeployGroup",
            cls._static_request(
                "post",
                url,
                params=params,
            ),
        )

    @classmethod
    async def modify_async(
        cls, id: str, /, **params: Unpack["DeviceDeployGroupModifyParams"]
    ) -> "DeviceDeployGroup":
        """
        Updates a new DeviceDeployGroup object.
        """
        url = "%s/%s" % (cls.class_url(), sanitize_id(id))
        return cast(
            "DeviceDeployGroup",
            await cls._static_request_async(
                "post",
                url,
                params=params,
            ),
        )

    @classmethod
    def retrieve(
        cls, id: str, **params: Unpack["DeviceDeployGroupRetrieveParams"]
    ) -> "DeviceDeployGroup":
        """
        Retrieves a DeviceDeployGroup object.
        """
        instance = cls(id, **params)
        instance.refresh()
        return instance

    @classmethod
    async def retrieve_async(
        cls, id: str, **params: Unpack["DeviceDeployGroupRetrieveParams"]
    ) -> "DeviceDeployGroup":
        """
        Retrieves a DeviceDeployGroup object.
        """
        instance = cls(id, **params)
        await instance.refresh_async()
        return instance

    _inner_class_types = {"preferred_device_assets": PreferredDeviceAssets}

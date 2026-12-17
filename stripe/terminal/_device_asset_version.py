# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._createable_api_resource import CreateableAPIResource
from stripe._list_object import ListObject
from stripe._listable_api_resource import ListableAPIResource
from stripe._stripe_object import StripeObject
from stripe._updateable_api_resource import UpdateableAPIResource
from stripe._util import class_method_variant, sanitize_id
from typing import ClassVar, List, Optional, Union, cast, overload
from typing_extensions import Literal, Unpack, TYPE_CHECKING

if TYPE_CHECKING:
    from stripe.params.terminal._device_asset_version_archive_params import (
        DeviceAssetVersionArchiveParams,
    )
    from stripe.params.terminal._device_asset_version_create_params import (
        DeviceAssetVersionCreateParams,
    )
    from stripe.params.terminal._device_asset_version_list_params import (
        DeviceAssetVersionListParams,
    )
    from stripe.params.terminal._device_asset_version_modify_params import (
        DeviceAssetVersionModifyParams,
    )
    from stripe.params.terminal._device_asset_version_retrieve_params import (
        DeviceAssetVersionRetrieveParams,
    )
    from stripe.params.terminal._device_asset_version_unarchive_params import (
        DeviceAssetVersionUnarchiveParams,
    )


class DeviceAssetVersion(
    CreateableAPIResource["DeviceAssetVersion"],
    ListableAPIResource["DeviceAssetVersion"],
    UpdateableAPIResource["DeviceAssetVersion"],
):
    """
    A DeviceAssetVersion defines a unique version of a DeviceAsset.
    """

    OBJECT_NAME: ClassVar[Literal["terminal.device_asset_version"]] = (
        "terminal.device_asset_version"
    )

    class AndroidApk(StripeObject):
        class AppReview(StripeObject):
            instructions: Optional[str]
            """
            Optional instructions and test credentials for the app reviewer to complete review
            """
            p2pe_compliance_status: Union[
                Literal["compliant", "non_compliant", "unverified"], str
            ]
            """
            Current P2PE compliance status.
            """

        app_review: AppReview
        version_code: Optional[int]
        """
        Positive integer used to determine whether one version is more recent than another, with higher numbers indicating more recent versions
        """
        version_name: Optional[str]
        """
        String version number shown to users
        """
        _inner_class_types = {"app_review": AppReview}

    android_apk: Optional[AndroidApk]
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
    List of compatible device types for this object
    """
    created: int
    """
    Time at which the object was created. Measured in seconds since the Unix epoch.
    """
    device_asset: str
    """
    ID of this object's DeviceAsset
    """
    file: Optional[str]
    """
    ID of the File containing the APK used to create this DeviceAssetVersion.
    """
    id: str
    """
    Unique identifier for the object.
    """
    livemode: bool
    """
    If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.
    """
    object: Literal["terminal.device_asset_version"]
    """
    String representing the object's type. Objects of the same type share the same value.
    """
    status: Union[
        Literal["approved", "archived", "awaiting_review", "rejected"], str
    ]
    """
    The status of this device asset version.
    """
    type: Union[Literal["android_apk"], str]
    """
    The asset type of the File object used when creating this object
    """

    @classmethod
    def _cls_archive(
        cls,
        device_asset_version: str,
        /,
        **params: Unpack["DeviceAssetVersionArchiveParams"],
    ) -> "DeviceAssetVersion":
        """
        Archives a DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            cls._static_request(
                "post",
                "/v1/terminal/device_asset_versions/{device_asset_version}/archive".format(
                    device_asset_version=sanitize_id(device_asset_version)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def archive(
        device_asset_version: str,
        /,
        **params: Unpack["DeviceAssetVersionArchiveParams"],
    ) -> "DeviceAssetVersion":
        """
        Archives a DeviceAssetVersion object.
        """
        ...

    @overload
    def archive(
        self, **params: Unpack["DeviceAssetVersionArchiveParams"]
    ) -> "DeviceAssetVersion":
        """
        Archives a DeviceAssetVersion object.
        """
        ...

    @class_method_variant("_cls_archive")
    def archive(
        self, **params: Unpack["DeviceAssetVersionArchiveParams"]
    ) -> "DeviceAssetVersion":
        """
        Archives a DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            self._request(
                "post",
                "/v1/terminal/device_asset_versions/{device_asset_version}/archive".format(
                    device_asset_version=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_archive_async(
        cls,
        device_asset_version: str,
        /,
        **params: Unpack["DeviceAssetVersionArchiveParams"],
    ) -> "DeviceAssetVersion":
        """
        Archives a DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            await cls._static_request_async(
                "post",
                "/v1/terminal/device_asset_versions/{device_asset_version}/archive".format(
                    device_asset_version=sanitize_id(device_asset_version)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def archive_async(
        device_asset_version: str,
        /,
        **params: Unpack["DeviceAssetVersionArchiveParams"],
    ) -> "DeviceAssetVersion":
        """
        Archives a DeviceAssetVersion object.
        """
        ...

    @overload
    async def archive_async(
        self, **params: Unpack["DeviceAssetVersionArchiveParams"]
    ) -> "DeviceAssetVersion":
        """
        Archives a DeviceAssetVersion object.
        """
        ...

    @class_method_variant("_cls_archive_async")
    async def archive_async(
        self, **params: Unpack["DeviceAssetVersionArchiveParams"]
    ) -> "DeviceAssetVersion":
        """
        Archives a DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            await self._request_async(
                "post",
                "/v1/terminal/device_asset_versions/{device_asset_version}/archive".format(
                    device_asset_version=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def create(
        cls, **params: Unpack["DeviceAssetVersionCreateParams"]
    ) -> "DeviceAssetVersion":
        """
        Creates a new DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            cls._static_request(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    @classmethod
    async def create_async(
        cls, **params: Unpack["DeviceAssetVersionCreateParams"]
    ) -> "DeviceAssetVersion":
        """
        Creates a new DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            await cls._static_request_async(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    @classmethod
    def list(
        cls, **params: Unpack["DeviceAssetVersionListParams"]
    ) -> ListObject["DeviceAssetVersion"]:
        """
        Returns a list of DeviceAssetVersion objects.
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
        cls, **params: Unpack["DeviceAssetVersionListParams"]
    ) -> ListObject["DeviceAssetVersion"]:
        """
        Returns a list of DeviceAssetVersion objects.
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
        cls, id: str, /, **params: Unpack["DeviceAssetVersionModifyParams"]
    ) -> "DeviceAssetVersion":
        """
        Update a DeviceAssetVersion object.
        """
        url = "%s/%s" % (cls.class_url(), sanitize_id(id))
        return cast(
            "DeviceAssetVersion",
            cls._static_request(
                "post",
                url,
                params=params,
            ),
        )

    @classmethod
    async def modify_async(
        cls, id: str, /, **params: Unpack["DeviceAssetVersionModifyParams"]
    ) -> "DeviceAssetVersion":
        """
        Update a DeviceAssetVersion object.
        """
        url = "%s/%s" % (cls.class_url(), sanitize_id(id))
        return cast(
            "DeviceAssetVersion",
            await cls._static_request_async(
                "post",
                url,
                params=params,
            ),
        )

    @classmethod
    def retrieve(
        cls, id: str, **params: Unpack["DeviceAssetVersionRetrieveParams"]
    ) -> "DeviceAssetVersion":
        """
        Retrieve a DeviceAssetVersion object.
        """
        instance = cls(id, **params)
        instance.refresh()
        return instance

    @classmethod
    async def retrieve_async(
        cls, id: str, **params: Unpack["DeviceAssetVersionRetrieveParams"]
    ) -> "DeviceAssetVersion":
        """
        Retrieve a DeviceAssetVersion object.
        """
        instance = cls(id, **params)
        await instance.refresh_async()
        return instance

    @classmethod
    def _cls_unarchive(
        cls,
        device_asset_version: str,
        /,
        **params: Unpack["DeviceAssetVersionUnarchiveParams"],
    ) -> "DeviceAssetVersion":
        """
        Unarchives a DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            cls._static_request(
                "post",
                "/v1/terminal/device_asset_versions/{device_asset_version}/unarchive".format(
                    device_asset_version=sanitize_id(device_asset_version)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def unarchive(
        device_asset_version: str,
        /,
        **params: Unpack["DeviceAssetVersionUnarchiveParams"],
    ) -> "DeviceAssetVersion":
        """
        Unarchives a DeviceAssetVersion object.
        """
        ...

    @overload
    def unarchive(
        self, **params: Unpack["DeviceAssetVersionUnarchiveParams"]
    ) -> "DeviceAssetVersion":
        """
        Unarchives a DeviceAssetVersion object.
        """
        ...

    @class_method_variant("_cls_unarchive")
    def unarchive(
        self, **params: Unpack["DeviceAssetVersionUnarchiveParams"]
    ) -> "DeviceAssetVersion":
        """
        Unarchives a DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            self._request(
                "post",
                "/v1/terminal/device_asset_versions/{device_asset_version}/unarchive".format(
                    device_asset_version=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_unarchive_async(
        cls,
        device_asset_version: str,
        /,
        **params: Unpack["DeviceAssetVersionUnarchiveParams"],
    ) -> "DeviceAssetVersion":
        """
        Unarchives a DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            await cls._static_request_async(
                "post",
                "/v1/terminal/device_asset_versions/{device_asset_version}/unarchive".format(
                    device_asset_version=sanitize_id(device_asset_version)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def unarchive_async(
        device_asset_version: str,
        /,
        **params: Unpack["DeviceAssetVersionUnarchiveParams"],
    ) -> "DeviceAssetVersion":
        """
        Unarchives a DeviceAssetVersion object.
        """
        ...

    @overload
    async def unarchive_async(
        self, **params: Unpack["DeviceAssetVersionUnarchiveParams"]
    ) -> "DeviceAssetVersion":
        """
        Unarchives a DeviceAssetVersion object.
        """
        ...

    @class_method_variant("_cls_unarchive_async")
    async def unarchive_async(
        self, **params: Unpack["DeviceAssetVersionUnarchiveParams"]
    ) -> "DeviceAssetVersion":
        """
        Unarchives a DeviceAssetVersion object.
        """
        return cast(
            "DeviceAssetVersion",
            await self._request_async(
                "post",
                "/v1/terminal/device_asset_versions/{device_asset_version}/unarchive".format(
                    device_asset_version=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    _inner_class_types = {"android_apk": AndroidApk}

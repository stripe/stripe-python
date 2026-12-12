# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import StripeObject
from typing import ClassVar, List, Optional, Union
from typing_extensions import Literal


class DeviceAssetVersion(StripeObject):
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
    _inner_class_types = {"android_apk": AndroidApk}

# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._request_options import RequestOptions
from typing import List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class DeviceAssetCreateParams(RequestOptions):
    android_apk: NotRequired["DeviceAssetCreateParamsAndroidApk"]
    """
    Metadata about the DeviceAsset if the type is android_apk
    """
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """
    name: str
    """
    Name of this DeviceAsset
    """
    type: Union[Literal["android_apk"], str]
    """
    Type of this DeviceAsset
    """


class DeviceAssetCreateParamsAndroidApk(TypedDict):
    package_name: str
    """
    The app's Android application ID. Must contain at least two dot-separated segments, each starting with an ASCII letter and containing only ASCII letters, digits, or underscores. Must be 95 characters or fewer.
    """

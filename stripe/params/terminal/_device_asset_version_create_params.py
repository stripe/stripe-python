# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._request_options import RequestOptions
from typing import List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class DeviceAssetVersionCreateParams(RequestOptions):
    app_review: NotRequired["DeviceAssetVersionCreateParamsAppReview"]
    """
    Field that contains app review related data
    """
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
    device_asset: str
    """
    ID of this object's DeviceAsset
    """
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """
    file: str
    """
    ID of File object used to create this object
    """


class DeviceAssetVersionCreateParamsAppReview(TypedDict):
    instructions: NotRequired["Literal['']|str"]
    """
    Optional instructions and test credentials for the app reviewer to complete review
    """

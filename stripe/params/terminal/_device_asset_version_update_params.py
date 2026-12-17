# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from typing import List
from typing_extensions import Literal, NotRequired, TypedDict


class DeviceAssetVersionUpdateParams(TypedDict):
    app_review: NotRequired["DeviceAssetVersionUpdateParamsAppReview"]
    """
    Field that contains app review related data
    """
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """


class DeviceAssetVersionUpdateParamsAppReview(TypedDict):
    instructions: NotRequired["Literal['']|str"]
    """
    Optional instructions and test credentials for the app reviewer to complete review
    """

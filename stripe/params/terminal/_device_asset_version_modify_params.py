# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._request_options import RequestOptions
from typing import List
from typing_extensions import Literal, NotRequired, TypedDict


class DeviceAssetVersionModifyParams(RequestOptions):
    app_review: NotRequired["DeviceAssetVersionModifyParamsAppReview"]
    """
    Field that contains app review related data
    """
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """


class DeviceAssetVersionModifyParamsAppReview(TypedDict):
    instructions: NotRequired["Literal['']|str"]
    """
    Optional instructions and test credentials for the app reviewer to complete review
    """

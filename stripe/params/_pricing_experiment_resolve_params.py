# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._request_options import RequestOptions
from typing import List
from typing_extensions import NotRequired


class PricingExperimentResolveParams(RequestOptions):
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """
    visitor: str
    """
    A stable, opaque identifier for the visitor, such as a first-party cookie value. Don't send direct
    identifiers such as email addresses. Stripe stores only a keyed hash scoped to your account, mode and this
    experiment, and never returns the value.
    """

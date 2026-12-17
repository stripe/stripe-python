# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import UntypedStripeObject
from typing import Any, Dict
from typing_extensions import NotRequired, TypedDict


class VersionInvokeParams(TypedDict):
    input: NotRequired["Dict[str, Any]|UntypedStripeObject[Any]"]
    """
    Input to pass to the invoke method. Must satisfy the version's input schema.
    """

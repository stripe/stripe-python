# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import StripeObject
from typing import ClassVar, Optional
from typing_extensions import Literal


class Extension(StripeObject):
    """
    An Extension exposes installed functionality and its available versions to an account.
    """

    OBJECT_NAME: ClassVar[Literal["v2.extend.extension"]] = (
        "v2.extend.extension"
    )

    class AppDetails(StripeObject):
        app_install: Optional[str]
        """
        Unique identifier of the App installation in the target account.
        """
        app_public_id: Optional[str]
        """
        Public identifier of the App.
        """
        id: Optional[str]
        """
        Unique identifier of the App.
        """

    app_details: Optional[AppDetails]
    """
    Details of the App and its installation, or null when the Extension is not provided by an App.
    """
    created: str
    """
    Time at which the object was created.
    """
    description: Optional[str]
    """
    Current description of the Extension.
    """
    id: str
    """
    Unique identifier of the Extension.
    """
    in_use: bool
    """
    Whether an existing usage in this account references the Extension.
    """
    interface_id: str
    """
    Interface implemented by the Extension.
    """
    latest_available_version: Optional[str]
    """
    Composite identifier of the newest available version, or null when none is available.
    """
    livemode: bool
    """
    Whether the object belongs to live mode or test mode.
    """
    name: str
    """
    Current display name of the Extension.
    """
    object: Literal["v2.extend.extension"]
    """
    String representing the object's type. Objects of the same type share the same value of the object field.
    """
    _inner_class_types = {"app_details": AppDetails}

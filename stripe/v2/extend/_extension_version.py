# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import StripeObject, UntypedStripeObject
from typing import Any, ClassVar, Optional
from typing_extensions import Literal


class ExtensionVersion(StripeObject):
    """
    A published version of an Extension and the schemas needed to invoke it.
    """

    OBJECT_NAME: ClassVar[Literal["v2.extend.extension_version"]] = (
        "v2.extend.extension_version"
    )

    class ParentDetails(StripeObject):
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
        description: Optional[str]
        """
        Current description of the parent Extension.
        """
        id: str
        """
        Unique identifier of the parent Extension.
        """
        interface_id: str
        """
        Interface implemented by the parent Extension.
        """
        name: str
        """
        Current display name of the parent Extension.
        """
        _inner_class_types = {"app_details": AppDetails}

    class Schemas(StripeObject):
        class Configuration(StripeObject):
            json_schema: UntypedStripeObject[Any]
            """
            JSON Schema defining the accepted shape of the value.
            """
            type: Literal["json_schema"]
            """
            Format of the schema definition.
            """

        class Input(StripeObject):
            json_schema: UntypedStripeObject[Any]
            """
            JSON Schema defining the accepted shape of the value.
            """
            type: Literal["json_schema"]
            """
            Format of the schema definition.
            """

        class Output(StripeObject):
            json_schema: UntypedStripeObject[Any]
            """
            JSON Schema defining the accepted shape of the value.
            """
            type: Literal["json_schema"]
            """
            Format of the schema definition.
            """

        configuration: Configuration
        """
        Configuration schema for product consumers such as Billing, not API invocation.
        """
        input: Input
        """
        Schema for all caller-provided invocation arguments.
        """
        output: Output
        """
        Schema for the invocation result.
        """
        _inner_class_types = {
            "configuration": Configuration,
            "input": Input,
            "output": Output,
        }

    created: str
    """
    Time at which the object was created.
    """
    eligibility_reason: Optional[
        Literal["version_archived", "version_deprecated"]
    ]
    """
    Reason this version cannot accept a new invocation, or null when it is available.
    """
    extension: str
    """
    Unique identifier of the parent Extension.
    """
    id: str
    """
    Composite identifier formed from the Extension ID, @, and the complete semantic version.
    """
    in_use: bool
    """
    Whether an existing usage in this account references this version.
    """
    livemode: bool
    """
    Whether the object belongs to live mode or test mode.
    """
    object: Literal["v2.extend.extension_version"]
    """
    String representing the object's type. Objects of the same type share the same value of the object field.
    """
    parent_details: ParentDetails
    """
    Current details of the parent Extension.
    """
    schemas: Schemas
    """
    Schemas for configuration and method input and output.
    """
    status: Literal["archived", "available", "deprecated"]
    """
    Lifecycle status of this version.
    """
    version: str
    """
    Complete semantic version, including any prerelease and build metadata.
    """
    _inner_class_types = {"parent_details": ParentDetails, "schemas": Schemas}

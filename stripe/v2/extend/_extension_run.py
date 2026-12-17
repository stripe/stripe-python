# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import StripeObject, UntypedStripeObject
from typing import Any, ClassVar, Optional, Union
from typing_extensions import Literal


class ExtensionRun(StripeObject):
    """
    The result of an Extension Version invocation.
    """

    OBJECT_NAME: ClassVar[Literal["v2.extend.extension_run"]] = (
        "v2.extend.extension_run"
    )

    class StatusDetails(StripeObject):
        class Failed(StripeObject):
            error_message: str
            """
            Safe failure message without provider diagnostics or caller data.
            """

        failed: Optional[Failed]
        """
        Failure details, or null when the Run has not failed.
        """
        _inner_class_types = {"failed": Failed}

    account: str
    """
    Account in which the invocation executed.
    """
    completed_at: str
    """
    Time at which execution completed.
    """
    created: str
    """
    Time at which the object was created.
    """
    extension_version: str
    """
    Composite identifier of the Extension Version invoked by this Run.
    """
    id: str
    """
    Unique identifier of the Run.
    """
    input: UntypedStripeObject[Any]
    """
    Input provided to the invocation.
    """
    livemode: bool
    """
    Whether the object belongs to live mode or test mode.
    """
    object: Literal["v2.extend.extension_run"]
    """
    String representing the object's type. Objects of the same type share the same value of the object field.
    """
    output: Optional[UntypedStripeObject[Any]]
    """
    Output returned by a successful invocation, or null when the Run has no successful output.
    """
    started_at: str
    """
    Time at which execution started.
    """
    status: Union[Literal["failed", "succeeded"], str]
    """
    Execution status of the Run.
    """
    status_details: StatusDetails
    """
    Additional status details. The failed detail is null when the Run has succeeded.
    """
    _inner_class_types = {"status_details": StatusDetails}

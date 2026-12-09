# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import StripeObject
from typing import ClassVar
from typing_extensions import Literal


class AccountTaxInformationRequirementsUpdateResult(StripeObject):
    """
    The result of an Account tax information requirements update. This does not indicate that tax information collection is complete.
    """

    OBJECT_NAME: ClassVar[
        Literal["v2.core.account_tax_information_requirements_update_result"]
    ] = "v2.core.account_tax_information_requirements_update_result"
    livemode: bool
    """
    Has the value `true` if the object exists in live mode or the value `false` if the object exists in test mode.
    """
    object: Literal[
        "v2.core.account_tax_information_requirements_update_result"
    ]
    """
    String representing the object's type. Objects of the same type share the same value of the object field.
    """
    success: bool
    """
    Whether the update completed successfully. This does not indicate that tax information collection is complete.
    """

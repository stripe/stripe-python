# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import StripeObject
from typing import ClassVar, Optional, Union
from typing_extensions import Literal


class CustomerTaxExemption(StripeObject):
    """
    Location specific customer tax exemptions.
    """

    OBJECT_NAME: ClassVar[Literal["customer_tax_exemption"]] = (
        "customer_tax_exemption"
    )

    class Ca(StripeObject):
        state: Optional[str]
        """
        Two-letter Canadian province code (ISO 3166-2). Null for country-wide GST/HST exemptions.
        """
        tax_type: str
        """
        The type of Canadian tax (gst_hst, PST, QST, RST).
        """

    class Es(StripeObject):
        state: Optional[str]
        """
        Two-letter Spanish subdivision code (ISO 3166-2). Absent for country-wide Spain exemptions.
        """

    class ReasonDetails(StripeObject):
        class Other(StripeObject):
            reason_text: Optional[str]
            """
            A free-text description of the exemption reason.
            """

        other: Optional[Other]
        _inner_class_types = {"other": Other}

    class Us(StripeObject):
        state: str
        """
        Two-letter US state code (ISO 3166-2).
        """
        tax_code_group: Optional[Union[Literal["all", "saas"], str]]
        """
        The group of tax codes this exemption applies to. Exemptions created without one have `all`.
        """

    ca: Optional[Ca]
    country: str
    """
    Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
    """
    created: int
    """
    Time at which the object was created. Measured in seconds since the Unix epoch.
    """
    creation_source: Optional[
        Union[Literal["automatic_customer_liability_shift", "manual"], str]
    ]
    """
    How was the exemption created
    """
    customer: str
    """
    ID of the customer this tax exemption belongs to.
    """
    deleted: Optional[bool]
    """
    Present and true when the exemption has been deleted.
    """
    effective_date: str
    """
    ISO 8601 date (YYYY-MM-DD) when the exemption becomes effective.
    """
    es: Optional[Es]
    expiration_date: Optional[str]
    """
    ISO 8601 date (YYYY-MM-DD) when the exemption expires.
    """
    id: str
    """
    Unique identifier for the object.
    """
    livemode: bool
    """
    If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.
    """
    object: Literal["customer_tax_exemption"]
    """
    String representing the object's type. Objects of the same type share the same value.
    """
    reason: Optional[
        Union[Literal["direct_pay_permit", "legacy_contract", "other"], str]
    ]
    """
    The reason the customer is exempt.
    """
    reason_details: Optional[ReasonDetails]
    """
    Additional details about the exemption reason.
    """
    us: Optional[Us]
    _inner_class_types = {
        "ca": Ca,
        "es": Es,
        "reason_details": ReasonDetails,
        "us": Us,
    }

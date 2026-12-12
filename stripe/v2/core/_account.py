# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from decimal import Decimal
from stripe._stripe_object import StripeObject, UntypedStripeObject
from stripe.v2._amount import Amount
from typing import ClassVar, List, Optional, Union
from typing_extensions import Literal


class Account(StripeObject):
    """
    An Account v2 object represents a company, individual, or other entity that your Stripe integration interacts with. It contains both identifying information and properties that control its behavior and functionality. An Account can have one or more configurations that enable sets of related features, such as allowing it to act as a merchant or customer.
    The Accounts v2 API is broadly available to Connect platforms, and to other users in preview. The Accounts v2 API also supports the Global Payouts preview feature.
    """

    OBJECT_NAME: ClassVar[Literal["v2.core.account"]] = "v2.core.account"

    class Configuration(StripeObject):
        class Customer(StripeObject):
            class AutomaticIndirectTax(StripeObject):
                class Location(StripeObject):
                    country: Optional[str]
                    """
                    The identified tax country of the customer.
                    """
                    state: Optional[str]
                    """
                    The identified tax state, county, province, or region of the customer.
                    """

                exempt: Optional[Literal["exempt", "none", "reverse"]]
                """
                The customer account's tax exemption status: `none`, `exempt`, or `reverse`. When `reverse`, invoice and receipt PDFs include "Reverse charge".
                """
                ip_address: Optional[str]
                """
                A recent IP address of the customer used for tax reporting and tax location inference.
                """
                location: Optional[Location]
                """
                The customer account's identified tax location, derived from `location_source`. Only rendered if the `automatic_indirect_tax` feature is requested and `active`.
                """
                location_source: Optional[
                    Literal[
                        "identity_address",
                        "ip_address",
                        "payment_method",
                        "shipping_address",
                    ]
                ]
                """
                Data source used to identify the customer account's tax location. Defaults to `identity_address`. Used for automatic indirect tax calculation.
                """
                _inner_class_types = {"location": Location}

            class Billing(StripeObject):
                class Invoice(StripeObject):
                    class CustomField(StripeObject):
                        name: str
                        """
                        The name of the custom field. This may be up to 40 characters.
                        """
                        value: str
                        """
                        The value of the custom field. This may be up to 140 characters. When updating, pass an empty string to remove previously-defined values.
                        """

                    class Rendering(StripeObject):
                        amount_tax_display: Optional[
                            Literal["exclude_tax", "include_inclusive_tax"]
                        ]
                        """
                        Indicates whether displayed line item prices and amounts on invoice PDFs include inclusive tax amounts. Must be either `include_inclusive_tax` or `exclude_tax`.
                        """
                        template: Optional[str]
                        """
                        ID of the invoice rendering template to use for future invoices.
                        """

                    custom_fields: List[CustomField]
                    """
                    The list of up to 4 default custom fields to be displayed on invoices for this customer. When updating, pass an empty array to remove previously-defined fields.
                    """
                    footer: Optional[str]
                    """
                    Default invoice footer.
                    """
                    next_sequence: Optional[int]
                    """
                    Sequence number to use on the customer account's next invoice. Defaults to 1.
                    """
                    prefix: Optional[str]
                    """
                    Prefix used to generate unique invoice numbers. Must be 3-12 uppercase letters or numbers.
                    """
                    rendering: Optional[Rendering]
                    """
                    Default invoice PDF rendering options.
                    """
                    _inner_class_types = {
                        "custom_fields": CustomField,
                        "rendering": Rendering,
                    }

                default_payment_method: Optional[str]
                """
                The ID of a `PaymentMethod` attached to this Account's `customer` configuration, used as the default payment method for invoices and subscriptions.
                """
                invoice: Optional[Invoice]
                """
                Default invoice settings for the customer account.
                """
                _inner_class_types = {"invoice": Invoice}

            class Capabilities(StripeObject):
                class AutomaticIndirectTax(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                automatic_indirect_tax: Optional[AutomaticIndirectTax]
                """
                Generates requirements for enabling automatic indirect tax calculation on this customer's invoices or subscriptions. Recommended to request this capability if planning to enable automatic tax calculation on this customer's invoices or subscriptions.
                """
                _inner_class_types = {
                    "automatic_indirect_tax": AutomaticIndirectTax,
                }

            class Shipping(StripeObject):
                class Address(StripeObject):
                    city: Optional[str]
                    """
                    City, district, suburb, town, or village.
                    """
                    country: Optional[str]
                    """
                    Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
                    """
                    line1: Optional[str]
                    """
                    Address line 1 (e.g., street, PO Box, or company name).
                    """
                    line2: Optional[str]
                    """
                    Address line 2 (e.g., apartment, suite, unit, or building).
                    """
                    postal_code: Optional[str]
                    """
                    ZIP or postal code.
                    """
                    state: Optional[str]
                    """
                    State, county, province, or region.
                    """

                address: Optional[Address]
                """
                Customer shipping address.
                """
                name: Optional[str]
                """
                Customer name.
                """
                phone: Optional[str]
                """
                Customer phone (including extension).
                """
                _inner_class_types = {"address": Address}

            applied: bool
            """
            Indicates whether the customer configuration is active. You can deactivate or reactivate the customer configuration by updating this property. Deactivating the configuration by setting this value to false will unrequest all capabilities within the configuration. It will not delete any of the configuration's other properties.
            """
            automatic_indirect_tax: Optional[AutomaticIndirectTax]
            """
            Settings for automatic indirect tax calculation on the customer's invoices, subscriptions, Checkout Sessions, and Payment Links. Available when automatic tax calculation is available for the customer account's location.
            """
            billing: Optional[Billing]
            """
            Default Billing settings for the customer account, used in Invoices and Subscriptions.
            """
            capabilities: Optional[Capabilities]
            """
            Capabilities that have been requested on the Customer Configuration.
            """
            shipping: Optional[Shipping]
            """
            The customer's shipping information. Appears on invoices emailed to this customer.
            """
            test_clock: Optional[str]
            """
            ID of the test clock to attach to the customer. Can only be set on testmode Accounts, and when the Customer Configuration is first set on an Account.
            """
            _inner_class_types = {
                "automatic_indirect_tax": AutomaticIndirectTax,
                "billing": Billing,
                "capabilities": Capabilities,
                "shipping": Shipping,
            }

        class Merchant(StripeObject):
            class BacsDebitPayments(StripeObject):
                display_name: Optional[str]
                """
                Display name for Bacs Direct Debit payments.
                """
                service_user_number: Optional[str]
                """
                Service User Number (SUN) for Bacs Direct Debit payments.
                """

            class Branding(StripeObject):
                icon: Optional[str]
                """
                ID of a [file upload](https://docs.stripe.com/api/files/create): An icon for the merchant. Must be square and at least 128px x 128px.
                """
                logo: Optional[str]
                """
                ID of a [file upload](https://docs.stripe.com/api/files/create): A logo for the merchant that will be used in Checkout instead of the icon and without the merchant's name next to it if provided. Must be at least 128px x 128px.
                """
                primary_color: Optional[str]
                """
                A CSS hex color value representing the primary branding color for the merchant.
                """
                secondary_color: Optional[str]
                """
                A CSS hex color value representing the secondary branding color for the merchant.
                """

            class Capabilities(StripeObject):
                class AchDebitPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class AcssDebitPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class AffirmPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class AfterpayClearpayPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class AlmaPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class AmazonPayPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class AuBecsDebitPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class AutomaticIndirectTax(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class BacsDebitPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class BancontactPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class BilliePayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class BlikPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class BlikRecurringPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class BoletoPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class CardPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class CartesBancairesPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class CashappPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class EpsPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class FpxPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class GbBankTransferPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class GrabpayPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class IdealPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class JcbPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class JpBankTransferPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class KakaoPayPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class KlarnaPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class KonbiniPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class KrCardPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class LinkPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class MbWayPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class MobilepayPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class MultibancoPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class MxBankTransferPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class NaverPayPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class NzBankAccountBecsDebitPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class OxxoPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class P24Payments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class PayByBankPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class PaycoPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class PaynowPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class PaypayPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class PixPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class PromptpayPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class RevolutPayPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class SamsungPayPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class SatispayPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class SepaBankTransferPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class SepaDebitPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class SequraPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class StripeBalance(StripeObject):
                    class Payouts(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    payouts: Optional[Payouts]
                    """
                    Enables this Account to complete payouts from their Stripe Balance (/v1/balance).
                    """
                    _inner_class_types = {"payouts": Payouts}

                class SunbitPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class SwishPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class TwintPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class UsBankTransferPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class WeroPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class ZipPayments(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                ach_debit_payments: Optional[AchDebitPayments]
                """
                Allow the merchant to process ACH debit payments.
                """
                acss_debit_payments: Optional[AcssDebitPayments]
                """
                Allow the merchant to process ACSS debit payments.
                """
                affirm_payments: Optional[AffirmPayments]
                """
                Allow the merchant to process Affirm payments.
                """
                afterpay_clearpay_payments: Optional[AfterpayClearpayPayments]
                """
                Allow the merchant to process Afterpay/Clearpay payments.
                """
                alma_payments: Optional[AlmaPayments]
                """
                Allow the merchant to process Alma payments.
                """
                amazon_pay_payments: Optional[AmazonPayPayments]
                """
                Allow the merchant to process Amazon Pay payments.
                """
                au_becs_debit_payments: Optional[AuBecsDebitPayments]
                """
                Allow the merchant to process Australian BECS Direct Debit payments.
                """
                automatic_indirect_tax: Optional[AutomaticIndirectTax]
                """
                Allow the merchant to be a "tax-only" merchant, enabling a reduced set of KYC requirements strictly focused on enabling Stripe Tax.
                """
                bacs_debit_payments: Optional[BacsDebitPayments]
                """
                Allow the merchant to process BACS Direct Debit payments.
                """
                bancontact_payments: Optional[BancontactPayments]
                """
                Allow the merchant to process Bancontact payments.
                """
                billie_payments: Optional[BilliePayments]
                """
                Allow the merchant to process Billie payments.
                """
                blik_payments: Optional[BlikPayments]
                """
                Allow the merchant to process BLIK payments.
                """
                blik_recurring_payments: Optional[BlikRecurringPayments]
                """
                Allow the merchant to process recurring BLIK payments.
                """
                boleto_payments: Optional[BoletoPayments]
                """
                Allow the merchant to process Boleto payments.
                """
                card_payments: Optional[CardPayments]
                """
                Allow the merchant to collect card payments.
                """
                cartes_bancaires_payments: Optional[CartesBancairesPayments]
                """
                Allow the merchant to process Cartes Bancaires payments.
                """
                cashapp_payments: Optional[CashappPayments]
                """
                Allow the merchant to process Cash App payments.
                """
                eps_payments: Optional[EpsPayments]
                """
                Allow the merchant to process EPS payments.
                """
                fpx_payments: Optional[FpxPayments]
                """
                Allow the merchant to process FPX payments.
                """
                gb_bank_transfer_payments: Optional[GbBankTransferPayments]
                """
                Allow the merchant to process UK bank transfer payments.
                """
                grabpay_payments: Optional[GrabpayPayments]
                """
                Allow the merchant to process GrabPay payments.
                """
                ideal_payments: Optional[IdealPayments]
                """
                Allow the merchant to process iDEAL payments.
                """
                jcb_payments: Optional[JcbPayments]
                """
                Allow the merchant to process JCB card payments.
                """
                jp_bank_transfer_payments: Optional[JpBankTransferPayments]
                """
                Allow the merchant to process Japanese bank transfer payments.
                """
                kakao_pay_payments: Optional[KakaoPayPayments]
                """
                Allow the merchant to process Kakao Pay payments.
                """
                klarna_payments: Optional[KlarnaPayments]
                """
                Allow the merchant to process Klarna payments.
                """
                konbini_payments: Optional[KonbiniPayments]
                """
                Allow the merchant to process Konbini convenience store payments.
                """
                kr_card_payments: Optional[KrCardPayments]
                """
                Allow the merchant to process Korean card payments.
                """
                link_payments: Optional[LinkPayments]
                """
                Allow the merchant to process Link payments.
                """
                mb_way_payments: Optional[MbWayPayments]
                """
                Allow the merchant to process MB WAY payments.
                """
                mobilepay_payments: Optional[MobilepayPayments]
                """
                Allow the merchant to process MobilePay payments.
                """
                multibanco_payments: Optional[MultibancoPayments]
                """
                Allow the merchant to process Multibanco payments.
                """
                mx_bank_transfer_payments: Optional[MxBankTransferPayments]
                """
                Allow the merchant to process Mexican bank transfer payments.
                """
                naver_pay_payments: Optional[NaverPayPayments]
                """
                Allow the merchant to process Naver Pay payments.
                """
                nz_bank_account_becs_debit_payments: Optional[
                    NzBankAccountBecsDebitPayments
                ]
                """
                Allow the merchant to process New Zealand BECS Direct Debit payments.
                """
                oxxo_payments: Optional[OxxoPayments]
                """
                Allow the merchant to process OXXO payments.
                """
                p24_payments: Optional[P24Payments]
                """
                Allow the merchant to process Przelewy24 (P24) payments.
                """
                pay_by_bank_payments: Optional[PayByBankPayments]
                """
                Allow the merchant to process Pay by Bank payments.
                """
                payco_payments: Optional[PaycoPayments]
                """
                Allow the merchant to process PAYCO payments.
                """
                paynow_payments: Optional[PaynowPayments]
                """
                Allow the merchant to process PayNow payments.
                """
                paypay_payments: Optional[PaypayPayments]
                """
                Allow the merchant to process PayPay payments.
                """
                pix_payments: Optional[PixPayments]
                """
                Allow the merchant to process Pix payments.
                """
                promptpay_payments: Optional[PromptpayPayments]
                """
                Allow the merchant to process PromptPay payments.
                """
                revolut_pay_payments: Optional[RevolutPayPayments]
                """
                Allow the merchant to process Revolut Pay payments.
                """
                samsung_pay_payments: Optional[SamsungPayPayments]
                """
                Allow the merchant to process Samsung Pay payments.
                """
                satispay_payments: Optional[SatispayPayments]
                """
                Allow the merchant to process Satispay payments.
                """
                sepa_bank_transfer_payments: Optional[SepaBankTransferPayments]
                """
                Allow the merchant to process SEPA bank transfer payments.
                """
                sepa_debit_payments: Optional[SepaDebitPayments]
                """
                Allow the merchant to process SEPA Direct Debit payments.
                """
                sequra_payments: Optional[SequraPayments]
                """
                Allow the merchant to process SeQura payments.
                """
                stripe_balance: Optional[StripeBalance]
                """
                Capabilities that enable the merchant to manage their Stripe Balance (/v1/balance).
                """
                sunbit_payments: Optional[SunbitPayments]
                """
                Allow the merchant to process Sunbit payments.
                """
                swish_payments: Optional[SwishPayments]
                """
                Allow the merchant to process Swish payments.
                """
                twint_payments: Optional[TwintPayments]
                """
                Allow the merchant to process TWINT payments.
                """
                us_bank_transfer_payments: Optional[UsBankTransferPayments]
                """
                Allow the merchant to process US bank transfer payments.
                """
                wero_payments: Optional[WeroPayments]
                """
                Allow the merchant to process Wero payments.
                """
                zip_payments: Optional[ZipPayments]
                """
                Allow the merchant to process Zip payments.
                """
                _inner_class_types = {
                    "ach_debit_payments": AchDebitPayments,
                    "acss_debit_payments": AcssDebitPayments,
                    "affirm_payments": AffirmPayments,
                    "afterpay_clearpay_payments": AfterpayClearpayPayments,
                    "alma_payments": AlmaPayments,
                    "amazon_pay_payments": AmazonPayPayments,
                    "au_becs_debit_payments": AuBecsDebitPayments,
                    "automatic_indirect_tax": AutomaticIndirectTax,
                    "bacs_debit_payments": BacsDebitPayments,
                    "bancontact_payments": BancontactPayments,
                    "billie_payments": BilliePayments,
                    "blik_payments": BlikPayments,
                    "blik_recurring_payments": BlikRecurringPayments,
                    "boleto_payments": BoletoPayments,
                    "card_payments": CardPayments,
                    "cartes_bancaires_payments": CartesBancairesPayments,
                    "cashapp_payments": CashappPayments,
                    "eps_payments": EpsPayments,
                    "fpx_payments": FpxPayments,
                    "gb_bank_transfer_payments": GbBankTransferPayments,
                    "grabpay_payments": GrabpayPayments,
                    "ideal_payments": IdealPayments,
                    "jcb_payments": JcbPayments,
                    "jp_bank_transfer_payments": JpBankTransferPayments,
                    "kakao_pay_payments": KakaoPayPayments,
                    "klarna_payments": KlarnaPayments,
                    "konbini_payments": KonbiniPayments,
                    "kr_card_payments": KrCardPayments,
                    "link_payments": LinkPayments,
                    "mb_way_payments": MbWayPayments,
                    "mobilepay_payments": MobilepayPayments,
                    "multibanco_payments": MultibancoPayments,
                    "mx_bank_transfer_payments": MxBankTransferPayments,
                    "naver_pay_payments": NaverPayPayments,
                    "nz_bank_account_becs_debit_payments": NzBankAccountBecsDebitPayments,
                    "oxxo_payments": OxxoPayments,
                    "p24_payments": P24Payments,
                    "pay_by_bank_payments": PayByBankPayments,
                    "payco_payments": PaycoPayments,
                    "paynow_payments": PaynowPayments,
                    "paypay_payments": PaypayPayments,
                    "pix_payments": PixPayments,
                    "promptpay_payments": PromptpayPayments,
                    "revolut_pay_payments": RevolutPayPayments,
                    "samsung_pay_payments": SamsungPayPayments,
                    "satispay_payments": SatispayPayments,
                    "sepa_bank_transfer_payments": SepaBankTransferPayments,
                    "sepa_debit_payments": SepaDebitPayments,
                    "sequra_payments": SequraPayments,
                    "stripe_balance": StripeBalance,
                    "sunbit_payments": SunbitPayments,
                    "swish_payments": SwishPayments,
                    "twint_payments": TwintPayments,
                    "us_bank_transfer_payments": UsBankTransferPayments,
                    "wero_payments": WeroPayments,
                    "zip_payments": ZipPayments,
                }

            class CardPayments(StripeObject):
                class DeclineOn(StripeObject):
                    avs_failure: Optional[bool]
                    """
                    Whether Stripe automatically declines charges with an incorrect ZIP or postal code. This setting only applies when a ZIP or postal code is provided and they fail bank verification.
                    """
                    cvc_failure: Optional[bool]
                    """
                    Whether Stripe automatically declines charges with an incorrect CVC. This setting only applies when a CVC is provided and it fails bank verification.
                    """

                decline_on: Optional[DeclineOn]
                """
                Automatically declines certain charge types regardless of whether the card issuer accepted or declined the charge.
                """
                _inner_class_types = {"decline_on": DeclineOn}

            class KonbiniPayments(StripeObject):
                class Support(StripeObject):
                    class Hours(StripeObject):
                        end_time: Optional[str]
                        """
                        Support hours end time (JST time of day) for in `HH:MM` format.
                        """
                        start_time: Optional[str]
                        """
                        Support hours start time (JST time of day) for in `HH:MM` format.
                        """

                    email: Optional[str]
                    """
                    Support email address for Konbini payments.
                    """
                    hours: Optional[Hours]
                    """
                    Support hours for Konbini payments.
                    """
                    phone: Optional[str]
                    """
                    Support phone number for Konbini payments.
                    """
                    _inner_class_types = {"hours": Hours}

                additional_material: Optional[str]
                """
                Information provided to support the onboarding process for Konbini payments.
                """
                support: Optional[Support]
                """
                Support for Konbini payments.
                """
                _inner_class_types = {"support": Support}

            class PaypayPayments(StripeObject):
                class Site(StripeObject):
                    class Accessible(StripeObject):
                        pass

                    class InDevelopment(StripeObject):
                        password_provided: bool
                        """
                        Whether a password needed to access the business's website has been provided.
                        """
                        username: Optional[str]
                        """
                        The username needed to access the business's website.
                        """

                    class Restricted(StripeObject):
                        payment_flow_file: Optional[str]
                        """
                        The file explaining the payment flow for the business.
                        """

                    accessible: Optional[Accessible]
                    """
                    Additional information about the business's website when it's accessible.
                    """
                    in_development: Optional[InDevelopment]
                    """
                    Additional information about the business's website when it's in development.
                    """
                    restricted: Optional[Restricted]
                    """
                    Additional information about the business's website when it has restricted access.
                    """
                    type: Optional[
                        Literal["accessible", "in_development", "restricted"]
                    ]
                    """
                    The status of the business's website.
                    """
                    _inner_class_types = {
                        "accessible": Accessible,
                        "in_development": InDevelopment,
                        "restricted": Restricted,
                    }

                additional_files: List[str]
                """
                Additional files supporting PayPay payments configuration.
                """
                goods_type: Optional[Literal["digital_content", "other"]]
                """
                The type of goods sold by the merchant for PayPay payments.
                """
                site: Optional[Site]
                """
                The business's website for PayPay payments.
                """
                specified_commercial_transactions_act_url: Optional[str]
                """
                URL to the Specified Commercial Transactions Act page for PayPay payments.
                """
                _inner_class_types = {"site": Site}

            class ScriptStatementDescriptor(StripeObject):
                class Kana(StripeObject):
                    descriptor: Optional[str]
                    """
                    The default text that appears on statements for non-card charges outside of Japan. For card charges, if you don't set a statement_descriptor_prefix, this text is also used as the statement descriptor prefix. In that case, if concatenating the statement descriptor suffix causes the combined statement descriptor to exceed 22 characters, we truncate the statement_descriptor text to limit the full descriptor to 22 characters. For more information about statement descriptors and their requirements, see the Merchant Configuration settings documentation.
                    """
                    prefix: Optional[str]
                    """
                    Default text that appears on statements for card charges outside of Japan, prefixing any dynamic statement_descriptor_suffix specified on the charge. To maximize space for the dynamic part of the descriptor, keep this text short. If you don't specify this value, statement_descriptor is used as the prefix. For more information about statement descriptors and their requirements, see the Merchant Configuration settings documentation.
                    """

                class Kanji(StripeObject):
                    descriptor: Optional[str]
                    """
                    The default text that appears on statements for non-card charges outside of Japan. For card charges, if you don't set a statement_descriptor_prefix, this text is also used as the statement descriptor prefix. In that case, if concatenating the statement descriptor suffix causes the combined statement descriptor to exceed 22 characters, we truncate the statement_descriptor text to limit the full descriptor to 22 characters. For more information about statement descriptors and their requirements, see the Merchant Configuration settings documentation.
                    """
                    prefix: Optional[str]
                    """
                    Default text that appears on statements for card charges outside of Japan, prefixing any dynamic statement_descriptor_suffix specified on the charge. To maximize space for the dynamic part of the descriptor, keep this text short. If you don't specify this value, statement_descriptor is used as the prefix. For more information about statement descriptors and their requirements, see the Merchant Configuration settings documentation.
                    """

                kana: Optional[Kana]
                """
                The Kana variation of statement_descriptor used for charges in Japan. Japanese statement descriptors have [special requirements](https://docs.stripe.com/get-started/account/statement-descriptors#set-japanese-statement-descriptors).
                """
                kanji: Optional[Kanji]
                """
                The Kanji variation of statement_descriptor used for charges in Japan. Japanese statement descriptors have [special requirements](https://docs.stripe.com/get-started/account/statement-descriptors#set-japanese-statement-descriptors).
                """
                _inner_class_types = {"kana": Kana, "kanji": Kanji}

            class SepaDebitPayments(StripeObject):
                creditor_id: Optional[str]
                """
                Creditor ID for SEPA Direct Debit payments.
                """

            class SmartDisputes(StripeObject):
                class AutoRespond(StripeObject):
                    preference: Optional[Literal["inherit", "off", "on"]]
                    """
                    The preference for automatic dispute responses.
                    """
                    value: Optional[Literal["off", "on"]]
                    """
                    The effective value for automatic dispute responses.
                    """

                auto_respond: Optional[AutoRespond]
                """
                Settings for Smart Disputes auto_respond.
                """
                _inner_class_types = {"auto_respond": AutoRespond}

            class StatementDescriptor(StripeObject):
                descriptor: Optional[str]
                """
                The default text that appears on statements for non-card charges outside of Japan. For card charges, if you don't set a statement_descriptor_prefix, this text is also used as the statement descriptor prefix. In that case, if concatenating the statement descriptor suffix causes the combined statement descriptor to exceed 22 characters, we truncate the statement_descriptor text to limit the full descriptor to 22 characters. For more information about statement descriptors and their requirements, see the Merchant Configuration settings documentation.
                """
                prefix: Optional[str]
                """
                Default text that appears on statements for card charges outside of Japan, prefixing any dynamic statement_descriptor_suffix specified on the charge. To maximize space for the dynamic part of the descriptor, keep this text short. If you don't specify this value, statement_descriptor is used as the prefix. For more information about statement descriptors and their requirements, see the Merchant Configuration settings documentation.
                """

            class Support(StripeObject):
                class Address(StripeObject):
                    city: Optional[str]
                    """
                    City, district, suburb, town, or village.
                    """
                    country: Optional[str]
                    """
                    Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
                    """
                    line1: Optional[str]
                    """
                    Address line 1 (e.g., street, PO Box, or company name).
                    """
                    line2: Optional[str]
                    """
                    Address line 2 (e.g., apartment, suite, unit, or building).
                    """
                    postal_code: Optional[str]
                    """
                    ZIP or postal code.
                    """
                    state: Optional[str]
                    """
                    State, county, province, or region.
                    """
                    town: Optional[str]
                    """
                    Town or district.
                    """

                address: Optional[Address]
                """
                A publicly available mailing address for sending support issues to.
                """
                email: Optional[str]
                """
                A publicly available email address for sending support issues to.
                """
                phone: Optional[str]
                """
                A publicly available phone number to call with support issues.
                """
                url: Optional[str]
                """
                A publicly available website for handling support issues.
                """
                _inner_class_types = {"address": Address}

            applied: bool
            """
            Indicates whether the merchant configuration is active. You can deactivate or reactivate the merchant configuration by updating this property. Deactivating the configuration by setting this value to false doesn't delete the configuration's properties.
            """
            bacs_debit_payments: Optional[BacsDebitPayments]
            """
            Settings for Bacs Direct Debit payments.
            """
            branding: Optional[Branding]
            """
            Settings used to apply the merchant's branding to email receipts, invoices, Checkout, and other products.
            """
            capabilities: Optional[Capabilities]
            """
            Capabilities that have been requested on the Merchant Configuration.
            """
            card_payments: Optional[CardPayments]
            """
            Card payments settings.
            """
            konbini_payments: Optional[KonbiniPayments]
            """
            Settings specific to Konbini payments on the account.
            """
            mcc: Optional[str]
            """
            The Merchant Category Code (MCC) for the merchant. MCCs classify businesses based on the goods or services they provide.
            """
            paypay_payments: Optional[PaypayPayments]
            """
            Settings for PayPay payments.
            """
            script_statement_descriptor: Optional[ScriptStatementDescriptor]
            """
            Settings for the default text that appears on statements for language variations.
            """
            sepa_debit_payments: Optional[SepaDebitPayments]
            """
            Settings for SEPA Direct Debit payments.
            """
            smart_disputes: Optional[SmartDisputes]
            """
            Settings for Smart Disputes automatic response feature.
            """
            statement_descriptor: Optional[StatementDescriptor]
            """
            Statement descriptor.
            """
            support: Optional[Support]
            """
            Publicly available contact information for sending support issues to.
            """
            _inner_class_types = {
                "bacs_debit_payments": BacsDebitPayments,
                "branding": Branding,
                "capabilities": Capabilities,
                "card_payments": CardPayments,
                "konbini_payments": KonbiniPayments,
                "paypay_payments": PaypayPayments,
                "script_statement_descriptor": ScriptStatementDescriptor,
                "sepa_debit_payments": SepaDebitPayments,
                "smart_disputes": SmartDisputes,
                "statement_descriptor": StatementDescriptor,
                "support": Support,
            }

        class MoneyManager(StripeObject):
            class Capabilities(StripeObject):
                class BusinessStorage(StripeObject):
                    class Inbound(StripeObject):
                        class Aud(StripeObject):
                            class StatusDetail(StripeObject):
                                code: Literal[
                                    "determining_status",
                                    "rejected_fraud",
                                    "rejected_incomplete_verification",
                                    "rejected_listed",
                                    "rejected_other",
                                    "rejected_platform_fraud",
                                    "rejected_platform_other",
                                    "rejected_platform_terms_of_service",
                                    "rejected_terms_of_service",
                                    "requirements_past_due",
                                    "requirements_pending_verification",
                                    "restricted_other",
                                    "unsupported_business",
                                    "unsupported_country",
                                    "unsupported_entity_type",
                                ]
                                """
                                Machine-readable code explaining the reason for the Capability to be in its current status.
                                """
                                resolution: Literal[
                                    "contact_stripe",
                                    "no_resolution",
                                    "provide_info",
                                ]
                                """
                                Machine-readable code explaining how to make the Capability active.
                                """

                            status: Literal[
                                "active",
                                "pending",
                                "rejected",
                                "restricted",
                                "unsupported",
                            ]
                            """
                            The status of the Capability.
                            """
                            status_details: List[StatusDetail]
                            """
                            Additional details about the capability's status. This value is empty when `status` is `active`.
                            """
                            _inner_class_types = {
                                "status_details": StatusDetail,
                            }

                        class Cad(StripeObject):
                            class StatusDetail(StripeObject):
                                code: Literal[
                                    "determining_status",
                                    "rejected_fraud",
                                    "rejected_incomplete_verification",
                                    "rejected_listed",
                                    "rejected_other",
                                    "rejected_platform_fraud",
                                    "rejected_platform_other",
                                    "rejected_platform_terms_of_service",
                                    "rejected_terms_of_service",
                                    "requirements_past_due",
                                    "requirements_pending_verification",
                                    "restricted_other",
                                    "unsupported_business",
                                    "unsupported_country",
                                    "unsupported_entity_type",
                                ]
                                """
                                Machine-readable code explaining the reason for the Capability to be in its current status.
                                """
                                resolution: Literal[
                                    "contact_stripe",
                                    "no_resolution",
                                    "provide_info",
                                ]
                                """
                                Machine-readable code explaining how to make the Capability active.
                                """

                            status: Literal[
                                "active",
                                "pending",
                                "rejected",
                                "restricted",
                                "unsupported",
                            ]
                            """
                            The status of the Capability.
                            """
                            status_details: List[StatusDetail]
                            """
                            Additional details about the capability's status. This value is empty when `status` is `active`.
                            """
                            _inner_class_types = {
                                "status_details": StatusDetail,
                            }

                        class Dkk(StripeObject):
                            class StatusDetail(StripeObject):
                                code: Literal[
                                    "determining_status",
                                    "rejected_fraud",
                                    "rejected_incomplete_verification",
                                    "rejected_listed",
                                    "rejected_other",
                                    "rejected_platform_fraud",
                                    "rejected_platform_other",
                                    "rejected_platform_terms_of_service",
                                    "rejected_terms_of_service",
                                    "requirements_past_due",
                                    "requirements_pending_verification",
                                    "restricted_other",
                                    "unsupported_business",
                                    "unsupported_country",
                                    "unsupported_entity_type",
                                ]
                                """
                                Machine-readable code explaining the reason for the Capability to be in its current status.
                                """
                                resolution: Literal[
                                    "contact_stripe",
                                    "no_resolution",
                                    "provide_info",
                                ]
                                """
                                Machine-readable code explaining how to make the Capability active.
                                """

                            status: Literal[
                                "active",
                                "pending",
                                "rejected",
                                "restricted",
                                "unsupported",
                            ]
                            """
                            The status of the Capability.
                            """
                            status_details: List[StatusDetail]
                            """
                            Additional details about the capability's status. This value is empty when `status` is `active`.
                            """
                            _inner_class_types = {
                                "status_details": StatusDetail,
                            }

                        class Eur(StripeObject):
                            class StatusDetail(StripeObject):
                                code: Literal[
                                    "determining_status",
                                    "rejected_fraud",
                                    "rejected_incomplete_verification",
                                    "rejected_listed",
                                    "rejected_other",
                                    "rejected_platform_fraud",
                                    "rejected_platform_other",
                                    "rejected_platform_terms_of_service",
                                    "rejected_terms_of_service",
                                    "requirements_past_due",
                                    "requirements_pending_verification",
                                    "restricted_other",
                                    "unsupported_business",
                                    "unsupported_country",
                                    "unsupported_entity_type",
                                ]
                                """
                                Machine-readable code explaining the reason for the Capability to be in its current status.
                                """
                                resolution: Literal[
                                    "contact_stripe",
                                    "no_resolution",
                                    "provide_info",
                                ]
                                """
                                Machine-readable code explaining how to make the Capability active.
                                """

                            status: Literal[
                                "active",
                                "pending",
                                "rejected",
                                "restricted",
                                "unsupported",
                            ]
                            """
                            The status of the Capability.
                            """
                            status_details: List[StatusDetail]
                            """
                            Additional details about the capability's status. This value is empty when `status` is `active`.
                            """
                            _inner_class_types = {
                                "status_details": StatusDetail,
                            }

                        class Gbp(StripeObject):
                            class StatusDetail(StripeObject):
                                code: Literal[
                                    "determining_status",
                                    "rejected_fraud",
                                    "rejected_incomplete_verification",
                                    "rejected_listed",
                                    "rejected_other",
                                    "rejected_platform_fraud",
                                    "rejected_platform_other",
                                    "rejected_platform_terms_of_service",
                                    "rejected_terms_of_service",
                                    "requirements_past_due",
                                    "requirements_pending_verification",
                                    "restricted_other",
                                    "unsupported_business",
                                    "unsupported_country",
                                    "unsupported_entity_type",
                                ]
                                """
                                Machine-readable code explaining the reason for the Capability to be in its current status.
                                """
                                resolution: Literal[
                                    "contact_stripe",
                                    "no_resolution",
                                    "provide_info",
                                ]
                                """
                                Machine-readable code explaining how to make the Capability active.
                                """

                            status: Literal[
                                "active",
                                "pending",
                                "rejected",
                                "restricted",
                                "unsupported",
                            ]
                            """
                            The status of the Capability.
                            """
                            status_details: List[StatusDetail]
                            """
                            Additional details about the capability's status. This value is empty when `status` is `active`.
                            """
                            _inner_class_types = {
                                "status_details": StatusDetail,
                            }

                        class Usd(StripeObject):
                            class StatusDetail(StripeObject):
                                code: Literal[
                                    "determining_status",
                                    "rejected_fraud",
                                    "rejected_incomplete_verification",
                                    "rejected_listed",
                                    "rejected_other",
                                    "rejected_platform_fraud",
                                    "rejected_platform_other",
                                    "rejected_platform_terms_of_service",
                                    "rejected_terms_of_service",
                                    "requirements_past_due",
                                    "requirements_pending_verification",
                                    "restricted_other",
                                    "unsupported_business",
                                    "unsupported_country",
                                    "unsupported_entity_type",
                                ]
                                """
                                Machine-readable code explaining the reason for the Capability to be in its current status.
                                """
                                resolution: Literal[
                                    "contact_stripe",
                                    "no_resolution",
                                    "provide_info",
                                ]
                                """
                                Machine-readable code explaining how to make the Capability active.
                                """

                            status: Literal[
                                "active",
                                "pending",
                                "rejected",
                                "restricted",
                                "unsupported",
                            ]
                            """
                            The status of the Capability.
                            """
                            status_details: List[StatusDetail]
                            """
                            Additional details about the capability's status. This value is empty when `status` is `active`.
                            """
                            _inner_class_types = {
                                "status_details": StatusDetail,
                            }

                        aud: Optional[Aud]
                        """
                        Can receive business storage-type funds on Stripe in AUD.
                        """
                        cad: Optional[Cad]
                        """
                        Can receive business storage-type funds on Stripe in CAD.
                        """
                        dkk: Optional[Dkk]
                        """
                        Can receive business storage-type funds on Stripe in DKK.
                        """
                        eur: Optional[Eur]
                        """
                        Can receive business storage-type funds on Stripe in EUR.
                        """
                        gbp: Optional[Gbp]
                        """
                        Can receive business storage-type funds on Stripe in GBP.
                        """
                        usd: Optional[Usd]
                        """
                        Can receive business storage-type funds on Stripe in USD.
                        """
                        _inner_class_types = {
                            "aud": Aud,
                            "cad": Cad,
                            "dkk": Dkk,
                            "eur": Eur,
                            "gbp": Gbp,
                            "usd": Usd,
                        }

                    class Outbound(StripeObject):
                        class Aud(StripeObject):
                            class StatusDetail(StripeObject):
                                code: Literal[
                                    "determining_status",
                                    "rejected_fraud",
                                    "rejected_incomplete_verification",
                                    "rejected_listed",
                                    "rejected_other",
                                    "rejected_platform_fraud",
                                    "rejected_platform_other",
                                    "rejected_platform_terms_of_service",
                                    "rejected_terms_of_service",
                                    "requirements_past_due",
                                    "requirements_pending_verification",
                                    "restricted_other",
                                    "unsupported_business",
                                    "unsupported_country",
                                    "unsupported_entity_type",
                                ]
                                """
                                Machine-readable code explaining the reason for the Capability to be in its current status.
                                """
                                resolution: Literal[
                                    "contact_stripe",
                                    "no_resolution",
                                    "provide_info",
                                ]
                                """
                                Machine-readable code explaining how to make the Capability active.
                                """

                            status: Literal[
                                "active",
                                "pending",
                                "rejected",
                                "restricted",
                                "unsupported",
                            ]
                            """
                            The status of the Capability.
                            """
                            status_details: List[StatusDetail]
                            """
                            Additional details about the capability's status. This value is empty when `status` is `active`.
                            """
                            _inner_class_types = {
                                "status_details": StatusDetail,
                            }

                        class Cad(StripeObject):
                            class StatusDetail(StripeObject):
                                code: Literal[
                                    "determining_status",
                                    "rejected_fraud",
                                    "rejected_incomplete_verification",
                                    "rejected_listed",
                                    "rejected_other",
                                    "rejected_platform_fraud",
                                    "rejected_platform_other",
                                    "rejected_platform_terms_of_service",
                                    "rejected_terms_of_service",
                                    "requirements_past_due",
                                    "requirements_pending_verification",
                                    "restricted_other",
                                    "unsupported_business",
                                    "unsupported_country",
                                    "unsupported_entity_type",
                                ]
                                """
                                Machine-readable code explaining the reason for the Capability to be in its current status.
                                """
                                resolution: Literal[
                                    "contact_stripe",
                                    "no_resolution",
                                    "provide_info",
                                ]
                                """
                                Machine-readable code explaining how to make the Capability active.
                                """

                            status: Literal[
                                "active",
                                "pending",
                                "rejected",
                                "restricted",
                                "unsupported",
                            ]
                            """
                            The status of the Capability.
                            """
                            status_details: List[StatusDetail]
                            """
                            Additional details about the capability's status. This value is empty when `status` is `active`.
                            """
                            _inner_class_types = {
                                "status_details": StatusDetail,
                            }

                        class Dkk(StripeObject):
                            class StatusDetail(StripeObject):
                                code: Literal[
                                    "determining_status",
                                    "rejected_fraud",
                                    "rejected_incomplete_verification",
                                    "rejected_listed",
                                    "rejected_other",
                                    "rejected_platform_fraud",
                                    "rejected_platform_other",
                                    "rejected_platform_terms_of_service",
                                    "rejected_terms_of_service",
                                    "requirements_past_due",
                                    "requirements_pending_verification",
                                    "restricted_other",
                                    "unsupported_business",
                                    "unsupported_country",
                                    "unsupported_entity_type",
                                ]
                                """
                                Machine-readable code explaining the reason for the Capability to be in its current status.
                                """
                                resolution: Literal[
                                    "contact_stripe",
                                    "no_resolution",
                                    "provide_info",
                                ]
                                """
                                Machine-readable code explaining how to make the Capability active.
                                """

                            status: Literal[
                                "active",
                                "pending",
                                "rejected",
                                "restricted",
                                "unsupported",
                            ]
                            """
                            The status of the Capability.
                            """
                            status_details: List[StatusDetail]
                            """
                            Additional details about the capability's status. This value is empty when `status` is `active`.
                            """
                            _inner_class_types = {
                                "status_details": StatusDetail,
                            }

                        class Eur(StripeObject):
                            class StatusDetail(StripeObject):
                                code: Literal[
                                    "determining_status",
                                    "rejected_fraud",
                                    "rejected_incomplete_verification",
                                    "rejected_listed",
                                    "rejected_other",
                                    "rejected_platform_fraud",
                                    "rejected_platform_other",
                                    "rejected_platform_terms_of_service",
                                    "rejected_terms_of_service",
                                    "requirements_past_due",
                                    "requirements_pending_verification",
                                    "restricted_other",
                                    "unsupported_business",
                                    "unsupported_country",
                                    "unsupported_entity_type",
                                ]
                                """
                                Machine-readable code explaining the reason for the Capability to be in its current status.
                                """
                                resolution: Literal[
                                    "contact_stripe",
                                    "no_resolution",
                                    "provide_info",
                                ]
                                """
                                Machine-readable code explaining how to make the Capability active.
                                """

                            status: Literal[
                                "active",
                                "pending",
                                "rejected",
                                "restricted",
                                "unsupported",
                            ]
                            """
                            The status of the Capability.
                            """
                            status_details: List[StatusDetail]
                            """
                            Additional details about the capability's status. This value is empty when `status` is `active`.
                            """
                            _inner_class_types = {
                                "status_details": StatusDetail,
                            }

                        class Gbp(StripeObject):
                            class StatusDetail(StripeObject):
                                code: Literal[
                                    "determining_status",
                                    "rejected_fraud",
                                    "rejected_incomplete_verification",
                                    "rejected_listed",
                                    "rejected_other",
                                    "rejected_platform_fraud",
                                    "rejected_platform_other",
                                    "rejected_platform_terms_of_service",
                                    "rejected_terms_of_service",
                                    "requirements_past_due",
                                    "requirements_pending_verification",
                                    "restricted_other",
                                    "unsupported_business",
                                    "unsupported_country",
                                    "unsupported_entity_type",
                                ]
                                """
                                Machine-readable code explaining the reason for the Capability to be in its current status.
                                """
                                resolution: Literal[
                                    "contact_stripe",
                                    "no_resolution",
                                    "provide_info",
                                ]
                                """
                                Machine-readable code explaining how to make the Capability active.
                                """

                            status: Literal[
                                "active",
                                "pending",
                                "rejected",
                                "restricted",
                                "unsupported",
                            ]
                            """
                            The status of the Capability.
                            """
                            status_details: List[StatusDetail]
                            """
                            Additional details about the capability's status. This value is empty when `status` is `active`.
                            """
                            _inner_class_types = {
                                "status_details": StatusDetail,
                            }

                        class Usd(StripeObject):
                            class StatusDetail(StripeObject):
                                code: Literal[
                                    "determining_status",
                                    "rejected_fraud",
                                    "rejected_incomplete_verification",
                                    "rejected_listed",
                                    "rejected_other",
                                    "rejected_platform_fraud",
                                    "rejected_platform_other",
                                    "rejected_platform_terms_of_service",
                                    "rejected_terms_of_service",
                                    "requirements_past_due",
                                    "requirements_pending_verification",
                                    "restricted_other",
                                    "unsupported_business",
                                    "unsupported_country",
                                    "unsupported_entity_type",
                                ]
                                """
                                Machine-readable code explaining the reason for the Capability to be in its current status.
                                """
                                resolution: Literal[
                                    "contact_stripe",
                                    "no_resolution",
                                    "provide_info",
                                ]
                                """
                                Machine-readable code explaining how to make the Capability active.
                                """

                            status: Literal[
                                "active",
                                "pending",
                                "rejected",
                                "restricted",
                                "unsupported",
                            ]
                            """
                            The status of the Capability.
                            """
                            status_details: List[StatusDetail]
                            """
                            Additional details about the capability's status. This value is empty when `status` is `active`.
                            """
                            _inner_class_types = {
                                "status_details": StatusDetail,
                            }

                        aud: Optional[Aud]
                        """
                        Can send business storage-type funds on Stripe in AUD.
                        """
                        cad: Optional[Cad]
                        """
                        Can send business storage-type funds on Stripe in CAD.
                        """
                        dkk: Optional[Dkk]
                        """
                        Can send business storage-type funds on Stripe in DKK.
                        """
                        eur: Optional[Eur]
                        """
                        Can send business storage-type funds on Stripe in EUR.
                        """
                        gbp: Optional[Gbp]
                        """
                        Can send business storage-type funds on Stripe in GBP.
                        """
                        usd: Optional[Usd]
                        """
                        Can send business storage-type funds on Stripe in USD.
                        """
                        _inner_class_types = {
                            "aud": Aud,
                            "cad": Cad,
                            "dkk": Dkk,
                            "eur": Eur,
                            "gbp": Gbp,
                            "usd": Usd,
                        }

                    inbound: Optional[Inbound]
                    """
                    Can receive business storage-type funds on Stripe.
                    """
                    outbound: Optional[Outbound]
                    """
                    Can send business storage-type funds on Stripe.
                    """
                    _inner_class_types = {
                        "inbound": Inbound,
                        "outbound": Outbound,
                    }

                class InboundTransfers(StripeObject):
                    class BankAccounts(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    bank_accounts: Optional[BankAccounts]
                    """
                    Can pull funds into a FinancialAccount from an external bank account owned by the user.
                    """
                    _inner_class_types = {"bank_accounts": BankAccounts}

                class OutboundPayments(StripeObject):
                    class BankAccounts(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    class Cards(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    class FinancialAccounts(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    bank_accounts: Optional[BankAccounts]
                    """
                    Can send funds from a FinancialAccount to a bank account owned by a different entity.
                    """
                    cards: Optional[Cards]
                    """
                    Can send funds from a FinancialAccount to a debit card owned by a different entity.
                    """
                    financial_accounts: Optional[FinancialAccounts]
                    """
                    Can send funds from a FinancialAccount to a FinancialAccount owned by a different entity.
                    """
                    _inner_class_types = {
                        "bank_accounts": BankAccounts,
                        "cards": Cards,
                        "financial_accounts": FinancialAccounts,
                    }

                class OutboundTransfers(StripeObject):
                    class BankAccounts(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    class FinancialAccounts(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    bank_accounts: Optional[BankAccounts]
                    """
                    Can send funds from a FinancialAccount to a bank account belonging to the same user.
                    """
                    financial_accounts: Optional[FinancialAccounts]
                    """
                    Can send funds from a FinancialAccount to another FinancialAccount belonging to the same user.
                    """
                    _inner_class_types = {
                        "bank_accounts": BankAccounts,
                        "financial_accounts": FinancialAccounts,
                    }

                class ReceivedCredits(StripeObject):
                    class BankAccounts(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    bank_accounts: Optional[BankAccounts]
                    """
                    Can receive credits to a bank-account like financial address to credit a FinancialAccount.
                    """
                    _inner_class_types = {"bank_accounts": BankAccounts}

                class ReceivedDebits(StripeObject):
                    class BankAccounts(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    bank_accounts: Optional[BankAccounts]
                    """
                    Can receive debits to a FinancialAccount from a bank account.
                    """
                    _inner_class_types = {"bank_accounts": BankAccounts}

                business_storage: Optional[BusinessStorage]
                """
                Can send or receive business storage-type funds on Stripe.
                """
                inbound_transfers: Optional[InboundTransfers]
                """
                Hash containing capabilities related to InboundTransfers.
                """
                outbound_payments: Optional[OutboundPayments]
                """
                Hash containing capabilities related to [OutboundPayments](https://docs.stripe.com/api/treasury/outbound_payments?api-version=preview).
                """
                outbound_transfers: Optional[OutboundTransfers]
                """
                Hash containing capabilities related to [OutboundTransfers](https://docs.stripe.com/api/treasury/outbound_transfers?api-version=preview).
                """
                received_credits: Optional[ReceivedCredits]
                """
                Hash containing capabilities related to ReceivedCredits.
                """
                received_debits: Optional[ReceivedDebits]
                """
                Hash containing capabilities related to ReceivedDebits.
                """
                _inner_class_types = {
                    "business_storage": BusinessStorage,
                    "inbound_transfers": InboundTransfers,
                    "outbound_payments": OutboundPayments,
                    "outbound_transfers": OutboundTransfers,
                    "received_credits": ReceivedCredits,
                    "received_debits": ReceivedDebits,
                }

            applied: bool
            """
            Indicates whether the money manager configuration is active. You cannot deactivate (or reactivate) the money manager configuration by updating this property.
            """
            capabilities: Optional[Capabilities]
            """
            Capabilities that have been requested on the Money Manager Configuration.
            """
            _inner_class_types = {"capabilities": Capabilities}

        class Recipient(StripeObject):
            class Capabilities(StripeObject):
                class BankAccounts(StripeObject):
                    class Ach(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    class Fedwire(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    class Fps(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    class Local(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    class Rtp(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    class Sepa(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    class SepaInstant(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    class Swift(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    ach: Optional[Ach]
                    """
                    Enables this Account to receive OutboundPayments to linked bank accounts over ACH rails.
                    """
                    fedwire: Optional[Fedwire]
                    """
                    Enables this Account to receive OutboundPayments to linked bank accounts over Fedwire or CHIPS.
                    """
                    fps: Optional[Fps]
                    """
                    Enables this Account to receive OutboundPayments to linked bank accounts over FPS rails.
                    """
                    local: Optional[Local]
                    """
                    Enables this Account to receive OutboundPayments to linked bank accounts over local networks.
                    """
                    rtp: Optional[Rtp]
                    """
                    Enables this Account to receive OutboundPayments to linked bank accounts over RTP rails.
                    """
                    sepa: Optional[Sepa]
                    """
                    Enables this Account to receive OutboundPayments to linked bank accounts over SEPA rails.
                    """
                    sepa_instant: Optional[SepaInstant]
                    """
                    Enables this Account to receive OutboundPayments to linked bank accounts over SEPA instant (real time) rails.
                    """
                    swift: Optional[Swift]
                    """
                    Enables this Account to receive OutboundPayments to linked bank accounts over SWIFT.
                    """
                    _inner_class_types = {
                        "ach": Ach,
                        "fedwire": Fedwire,
                        "fps": Fps,
                        "local": Local,
                        "rtp": Rtp,
                        "sepa": Sepa,
                        "sepa_instant": SepaInstant,
                        "swift": Swift,
                    }

                class Cards(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class CryptoWallets(StripeObject):
                    class StatusDetail(StripeObject):
                        code: Literal[
                            "determining_status",
                            "rejected_fraud",
                            "rejected_incomplete_verification",
                            "rejected_listed",
                            "rejected_other",
                            "rejected_platform_fraud",
                            "rejected_platform_other",
                            "rejected_platform_terms_of_service",
                            "rejected_terms_of_service",
                            "requirements_past_due",
                            "requirements_pending_verification",
                            "restricted_other",
                            "unsupported_business",
                            "unsupported_country",
                            "unsupported_entity_type",
                        ]
                        """
                        Machine-readable code explaining the reason for the Capability to be in its current status.
                        """
                        resolution: Literal[
                            "contact_stripe", "no_resolution", "provide_info"
                        ]
                        """
                        Machine-readable code explaining how to make the Capability active.
                        """

                    status: Literal[
                        "active",
                        "pending",
                        "rejected",
                        "restricted",
                        "unsupported",
                    ]
                    """
                    The status of the Capability.
                    """
                    status_details: List[StatusDetail]
                    """
                    Additional details about the capability's status. This value is empty when `status` is `active`.
                    """
                    _inner_class_types = {"status_details": StatusDetail}

                class StripeBalance(StripeObject):
                    class Payouts(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    class StripeTransfers(StripeObject):
                        class StatusDetail(StripeObject):
                            code: Literal[
                                "determining_status",
                                "rejected_fraud",
                                "rejected_incomplete_verification",
                                "rejected_listed",
                                "rejected_other",
                                "rejected_platform_fraud",
                                "rejected_platform_other",
                                "rejected_platform_terms_of_service",
                                "rejected_terms_of_service",
                                "requirements_past_due",
                                "requirements_pending_verification",
                                "restricted_other",
                                "unsupported_business",
                                "unsupported_country",
                                "unsupported_entity_type",
                            ]
                            """
                            Machine-readable code explaining the reason for the Capability to be in its current status.
                            """
                            resolution: Literal[
                                "contact_stripe",
                                "no_resolution",
                                "provide_info",
                            ]
                            """
                            Machine-readable code explaining how to make the Capability active.
                            """

                        status: Literal[
                            "active",
                            "pending",
                            "rejected",
                            "restricted",
                            "unsupported",
                        ]
                        """
                        The status of the Capability.
                        """
                        status_details: List[StatusDetail]
                        """
                        Additional details about the capability's status. This value is empty when `status` is `active`.
                        """
                        _inner_class_types = {"status_details": StatusDetail}

                    payouts: Optional[Payouts]
                    """
                    Enables this Account to complete payouts from their Stripe Balance (/v1/balance).
                    """
                    stripe_transfers: Optional[StripeTransfers]
                    """
                    Enables this Account to receive /v1/transfers into their Stripe Balance (/v1/balance). Use this capability if the Account will not be the Merchant of Record, like with Separate Charges & Transfers, or Destination Charges without on_behalf_of set.
                    """
                    _inner_class_types = {
                        "payouts": Payouts,
                        "stripe_transfers": StripeTransfers,
                    }

                bank_accounts: Optional[BankAccounts]
                """
                Capabilities that enable OutboundPayments to a bank account linked to this Account.
                """
                cards: Optional[Cards]
                """
                Enables this Account to receive OutboundPayments to a linked debit card.
                """
                crypto_wallets: Optional[CryptoWallets]
                """
                Enables this Account to receive OutboundPayments to a linked crypto wallet.
                """
                stripe_balance: Optional[StripeBalance]
                """
                Capabilities that enable the recipient to manage their Stripe Balance (/v1/balance).
                """
                _inner_class_types = {
                    "bank_accounts": BankAccounts,
                    "cards": Cards,
                    "crypto_wallets": CryptoWallets,
                    "stripe_balance": StripeBalance,
                }

            applied: bool
            """
            Indicates whether the recipient configuration is active. You can deactivate or reactivate the recipient configuration by updating this property. Deactivating the configuration by setting this value to false  unrequest all capabilities within the configuration. It will not delete any of the configuration's other properties.
            """
            capabilities: Optional[Capabilities]
            """
            Capabilities that have been requested on the Recipient Configuration.
            """
            _inner_class_types = {"capabilities": Capabilities}

        customer: Optional[Customer]
        """
        The Customer Configuration allows the Account to be used in inbound payment flows (i.e. customer-facing payment and billing flows).
        """
        merchant: Optional[Merchant]
        """
        Enables the Account to act as a connected account and collect payments facilitated by a Connect platform. You must onboard your platform to Connect before you can add this configuration to your connected accounts. Utilize this configuration when the Account will be the Merchant of Record, like with Direct charges or Destination Charges with on_behalf_of set.
        """
        money_manager: Optional[MoneyManager]
        """
        The Money Manager Configuration allows the Account to store and move funds using FinancialAccounts.
        """
        recipient: Optional[Recipient]
        """
        The Recipient Configuration allows the Account to receive funds from you.
        """
        _inner_class_types = {
            "customer": Customer,
            "merchant": Merchant,
            "money_manager": MoneyManager,
            "recipient": Recipient,
        }

    class Defaults(StripeObject):
        class Profile(StripeObject):
            business_url: Optional[str]
            """
            The business's publicly-available website.
            """
            doing_business_as: Optional[str]
            """
            The customer-facing business name.
            """
            product_description: Optional[str]
            """
            Internal-only description of the product sold or service provided by the business. It's used by Stripe for risk and underwriting purposes.
            """

        class Responsibilities(StripeObject):
            application_controller: Optional[Literal["other", "self"]]
            """
            The application that controls this account, relative to the caller. Null when no application controls the account.
            """
            fees_collector: Optional[
                Literal[
                    "application",
                    "application_custom",
                    "application_express",
                    "stripe",
                ]
            ]
            """
            Controls who pays Stripe fees for direct charges and other pricing-control-eligible Stripe products. For new integrations, setting `losses_collector=application` requires `fees_collector=application`; legacy Custom and Express accounts can also use `application_custom` or `application_express`. For destination charges and separate charges and transfers, Stripe bills the platform regardless of this setting. Learn more about [fee behavior on connected accounts](https://docs.stripe.com/connect/direct-charges-fee-payer-behavior), including application fees and pricing considerations.
            """
            losses_collector: Optional[Literal["application", "stripe"]]
            """
            Controls who is responsible for payment-related negative balances on this account. The platform remains liable for negative balances on its own account. To use Stripe negative balance liability, your integration must meet [Managed Risk requirements](https://docs.stripe.com/connect/risk-management/managed-risk).
            """
            requirements_collector: Literal["application", "stripe"]
            """
            A value indicating responsibility for collecting requirements on this account.
            """

        currency: Optional[str]
        """
        Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
        """
        locales: Optional[
            List[
                Union[
                    Literal[
                        "ar-SA",
                        "bg",
                        "bg-BG",
                        "cs",
                        "cs-CZ",
                        "da",
                        "da-DK",
                        "de",
                        "de-DE",
                        "el",
                        "el-GR",
                        "en",
                        "en-AU",
                        "en-CA",
                        "en-GB",
                        "en-IE",
                        "en-IN",
                        "en-NZ",
                        "en-SG",
                        "en-US",
                        "es",
                        "es-419",
                        "es-ES",
                        "et",
                        "et-EE",
                        "fi",
                        "fil",
                        "fil-PH",
                        "fi-FI",
                        "fr",
                        "fr-CA",
                        "fr-FR",
                        "he-IL",
                        "hr",
                        "hr-HR",
                        "hu",
                        "hu-HU",
                        "id",
                        "id-ID",
                        "it",
                        "it-IT",
                        "ja",
                        "ja-JP",
                        "ko",
                        "ko-KR",
                        "lt",
                        "lt-LT",
                        "lv",
                        "lv-LV",
                        "ms",
                        "ms-MY",
                        "mt",
                        "mt-MT",
                        "nb",
                        "nb-NO",
                        "nl",
                        "nl-NL",
                        "pl",
                        "pl-PL",
                        "pt",
                        "pt-BR",
                        "pt-PT",
                        "ro",
                        "ro-RO",
                        "ru",
                        "ru-RU",
                        "sk",
                        "sk-SK",
                        "sl",
                        "sl-SI",
                        "sv",
                        "sv-SE",
                        "th",
                        "th-TH",
                        "tr",
                        "tr-TR",
                        "vi",
                        "vi-VN",
                        "zh",
                        "zh-Hans",
                        "zh-Hant-HK",
                        "zh-Hant-TW",
                        "zh-HK",
                        "zh-TW",
                    ],
                    str,
                ]
            ]
        ]
        """
        The Account's preferred locales (languages), ordered by preference.
        """
        payout_methods: Optional[UntypedStripeObject[str]]
        """
        Default payout methods per currency. Keys are three-letter [ISO currency codes](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Values are v2 Payout Method IDs.
        """
        profile: Optional[Profile]
        """
        Account profile information.
        """
        responsibilities: Responsibilities
        """
        Default responsibilities held by either Stripe or the platform.
        """
        timezone: Optional[str]
        """
        The Account's local timezone. A list of possible time zone values is maintained at the [IANA Time Zone Database](https://www.iana.org/time-zones).
        """
        _inner_class_types = {
            "profile": Profile,
            "responsibilities": Responsibilities,
        }

    class FutureRequirements(StripeObject):
        class Alternative(StripeObject):
            class Option(StripeObject):
                class Entry(StripeObject):
                    class Error(StripeObject):
                        code: Union[
                            Literal[
                                "invalid_address_city_state_postal_code",
                                "invalid_address_cmra_address",
                                "invalid_address_crypto_regulated_state",
                                "invalid_address_highway_contract_box",
                                "invalid_address_private_mailbox",
                                "invalid_address_registered_agent_address",
                                "invalid_business_profile_name",
                                "invalid_business_profile_name_denylisted",
                                "invalid_company_name_denylisted",
                                "invalid_dob_age_over_maximum",
                                "invalid_dob_age_under_18",
                                "invalid_dob_age_under_minimum",
                                "invalid_product_description_length",
                                "invalid_product_description_url_match",
                                "invalid_representative_country",
                                "invalid_statement_descriptor_business_mismatch",
                                "invalid_statement_descriptor_denylisted",
                                "invalid_statement_descriptor_length",
                                "invalid_statement_descriptor_prefix_denylisted",
                                "invalid_statement_descriptor_prefix_mismatch",
                                "invalid_street_address",
                                "invalid_tax_id",
                                "invalid_tax_id_format",
                                "invalid_tos_acceptance",
                                "invalid_url_denylisted",
                                "invalid_url_format",
                                "invalid_url_website_business_information_mismatch",
                                "invalid_url_website_empty",
                                "invalid_url_website_inaccessible",
                                "invalid_url_website_inaccessible_geoblocked",
                                "invalid_url_website_inaccessible_password_protected",
                                "invalid_url_website_incomplete",
                                "invalid_url_website_incomplete_cancellation_policy",
                                "invalid_url_website_incomplete_customer_service_details",
                                "invalid_url_website_incomplete_legal_restrictions",
                                "invalid_url_website_incomplete_refund_policy",
                                "invalid_url_website_incomplete_return_policy",
                                "invalid_url_website_incomplete_terms_and_conditions",
                                "invalid_url_website_incomplete_under_construction",
                                "invalid_url_website_other",
                                "invalid_url_web_presence_detected",
                                "invalid_value_other",
                                "unresolvable_ip_address",
                                "unresolvable_postal_code",
                                "verification_data_not_found",
                                "verification_directors_mismatch",
                                "verification_document_address_mismatch",
                                "verification_document_address_missing",
                                "verification_document_corrupt",
                                "verification_document_country_not_supported",
                                "verification_document_directors_mismatch",
                                "verification_document_dob_mismatch",
                                "verification_document_duplicate_type",
                                "verification_document_expired",
                                "verification_document_failed_copy",
                                "verification_document_failed_greyscale",
                                "verification_document_failed_other",
                                "verification_document_failed_test_mode",
                                "verification_document_fraudulent",
                                "verification_document_id_number_mismatch",
                                "verification_document_id_number_missing",
                                "verification_document_incomplete",
                                "verification_document_invalid",
                                "verification_document_issue_or_expiry_date_missing",
                                "verification_document_manipulated",
                                "verification_document_missing_back",
                                "verification_document_missing_front",
                                "verification_document_name_mismatch",
                                "verification_document_name_missing",
                                "verification_document_nationality_mismatch",
                                "verification_document_not_readable",
                                "verification_document_not_signed",
                                "verification_document_not_uploaded",
                                "verification_document_photo_mismatch",
                                "verification_document_too_large",
                                "verification_document_type_not_supported",
                                "verification_extraneous_directors",
                                "verification_failed_address_match",
                                "verification_failed_business_iec_number",
                                "verification_failed_document_match",
                                "verification_failed_id_number_match",
                                "verification_failed_keyed_identity",
                                "verification_failed_keyed_match",
                                "verification_failed_name_match",
                                "verification_failed_other",
                                "verification_failed_representative_authority",
                                "verification_failed_residential_address",
                                "verification_failed_tax_id_match",
                                "verification_failed_tax_id_not_issued",
                                "verification_missing_directors",
                                "verification_missing_executives",
                                "verification_missing_owners",
                                "verification_relationships_not_found",
                                "verification_requires_additional_memorandum_of_associations",
                                "verification_requires_additional_proof_of_registration",
                                "verification_selfie_document_missing_photo",
                                "verification_selfie_face_mismatch",
                                "verification_selfie_manipulated",
                                "verification_selfie_unverified_other",
                                "verification_supportability",
                                "verification_token_stale",
                            ],
                            str,
                        ]
                        """
                        Machine-readable code describing the error.
                        """
                        description: str
                        """
                        Human-readable description of the error.
                        """

                    class Reference(StripeObject):
                        inquiry: Optional[str]
                        """
                        If `inquiry` is the type, the inquiry token.
                        """
                        resource: Optional[str]
                        """
                        If the type is an API resource, such as `person` or `payment_method`, the ID of that resource.
                        """
                        type: Union[
                            Literal["inquiry", "payment_method", "person"], str
                        ]
                        """
                        The type of the reference. If the type is "inquiry", the inquiry token can be found in the "inquiry" field.
                        Otherwise the type is an API resource, the token for which can be found in the "resource" field.
                        """

                    awaiting_action_from: Literal["stripe", "user"]
                    """
                    Indicates whether the user or Stripe is currently responsible for taking action on the requirement. Value can be `user` or `stripe`.
                    """
                    description: str
                    """
                    Machine-readable string describing the requirement.
                    """
                    errors: List[Error]
                    """
                    Descriptions of why the requirement must be collected, or why the collected information isn't satisfactory to Stripe.
                    """
                    reference: Optional[Reference]
                    """
                    A reference to the location of the requirement.
                    """
                    _inner_class_types = {
                        "errors": Error,
                        "reference": Reference,
                    }

                entries: List[Entry]
                """
                The requirements that must all be provided to satisfy this option.
                """
                _inner_class_types = {"entries": Entry}

            class OriginalEntry(StripeObject):
                class Reference(StripeObject):
                    inquiry: Optional[str]
                    """
                    If `inquiry` is the type, the inquiry token.
                    """
                    resource: Optional[str]
                    """
                    If the type is an API resource, such as `person` or `payment_method`, the ID of that resource.
                    """
                    type: Union[
                        Literal["inquiry", "payment_method", "person"], str
                    ]
                    """
                    The type of the reference. If the type is "inquiry", the inquiry token can be found in the "inquiry" field.
                    Otherwise the type is an API resource, the token for which can be found in the "resource" field.
                    """

                description: str
                """
                Machine-readable string describing the requirement.
                """
                reference: Optional[Reference]
                """
                A reference to the location of the requirement.
                """
                _inner_class_types = {"reference": Reference}

            options: List[Option]
            """
            The alternative sets of requirements that can be provided. Providing every entry in any one of these options resolves all of the requirements in `original_entries`.
            """
            original_entries: List[OriginalEntry]
            """
            The requirements that can be satisfied either directly, or by providing every entry in any one of `options`.
            """
            _inner_class_types = {
                "options": Option,
                "original_entries": OriginalEntry,
            }

        class Entry(StripeObject):
            class Error(StripeObject):
                code: Union[
                    Literal[
                        "invalid_address_city_state_postal_code",
                        "invalid_address_cmra_address",
                        "invalid_address_crypto_regulated_state",
                        "invalid_address_highway_contract_box",
                        "invalid_address_private_mailbox",
                        "invalid_address_registered_agent_address",
                        "invalid_business_profile_name",
                        "invalid_business_profile_name_denylisted",
                        "invalid_company_name_denylisted",
                        "invalid_dob_age_over_maximum",
                        "invalid_dob_age_under_18",
                        "invalid_dob_age_under_minimum",
                        "invalid_product_description_length",
                        "invalid_product_description_url_match",
                        "invalid_representative_country",
                        "invalid_statement_descriptor_business_mismatch",
                        "invalid_statement_descriptor_denylisted",
                        "invalid_statement_descriptor_length",
                        "invalid_statement_descriptor_prefix_denylisted",
                        "invalid_statement_descriptor_prefix_mismatch",
                        "invalid_street_address",
                        "invalid_tax_id",
                        "invalid_tax_id_format",
                        "invalid_tos_acceptance",
                        "invalid_url_denylisted",
                        "invalid_url_format",
                        "invalid_url_website_business_information_mismatch",
                        "invalid_url_website_empty",
                        "invalid_url_website_inaccessible",
                        "invalid_url_website_inaccessible_geoblocked",
                        "invalid_url_website_inaccessible_password_protected",
                        "invalid_url_website_incomplete",
                        "invalid_url_website_incomplete_cancellation_policy",
                        "invalid_url_website_incomplete_customer_service_details",
                        "invalid_url_website_incomplete_legal_restrictions",
                        "invalid_url_website_incomplete_refund_policy",
                        "invalid_url_website_incomplete_return_policy",
                        "invalid_url_website_incomplete_terms_and_conditions",
                        "invalid_url_website_incomplete_under_construction",
                        "invalid_url_website_other",
                        "invalid_url_web_presence_detected",
                        "invalid_value_other",
                        "unresolvable_ip_address",
                        "unresolvable_postal_code",
                        "verification_data_not_found",
                        "verification_directors_mismatch",
                        "verification_document_address_mismatch",
                        "verification_document_address_missing",
                        "verification_document_corrupt",
                        "verification_document_country_not_supported",
                        "verification_document_directors_mismatch",
                        "verification_document_dob_mismatch",
                        "verification_document_duplicate_type",
                        "verification_document_expired",
                        "verification_document_failed_copy",
                        "verification_document_failed_greyscale",
                        "verification_document_failed_other",
                        "verification_document_failed_test_mode",
                        "verification_document_fraudulent",
                        "verification_document_id_number_mismatch",
                        "verification_document_id_number_missing",
                        "verification_document_incomplete",
                        "verification_document_invalid",
                        "verification_document_issue_or_expiry_date_missing",
                        "verification_document_manipulated",
                        "verification_document_missing_back",
                        "verification_document_missing_front",
                        "verification_document_name_mismatch",
                        "verification_document_name_missing",
                        "verification_document_nationality_mismatch",
                        "verification_document_not_readable",
                        "verification_document_not_signed",
                        "verification_document_not_uploaded",
                        "verification_document_photo_mismatch",
                        "verification_document_too_large",
                        "verification_document_type_not_supported",
                        "verification_extraneous_directors",
                        "verification_failed_address_match",
                        "verification_failed_business_iec_number",
                        "verification_failed_document_match",
                        "verification_failed_id_number_match",
                        "verification_failed_keyed_identity",
                        "verification_failed_keyed_match",
                        "verification_failed_name_match",
                        "verification_failed_other",
                        "verification_failed_representative_authority",
                        "verification_failed_residential_address",
                        "verification_failed_tax_id_match",
                        "verification_failed_tax_id_not_issued",
                        "verification_missing_directors",
                        "verification_missing_executives",
                        "verification_missing_owners",
                        "verification_relationships_not_found",
                        "verification_requires_additional_memorandum_of_associations",
                        "verification_requires_additional_proof_of_registration",
                        "verification_selfie_document_missing_photo",
                        "verification_selfie_face_mismatch",
                        "verification_selfie_manipulated",
                        "verification_selfie_unverified_other",
                        "verification_supportability",
                        "verification_token_stale",
                    ],
                    str,
                ]
                """
                Machine-readable code describing the error.
                """
                description: str
                """
                Human-readable description of the error.
                """

            class Impact(StripeObject):
                class RestrictsCapability(StripeObject):
                    class Deadline(StripeObject):
                        status: Literal[
                            "currently_due", "eventually_due", "past_due"
                        ]
                        """
                        The current status of the requirement's impact.
                        """

                    capability: Union[
                        Literal[
                            "ach_debit_payments",
                            "acss_debit_payments",
                            "affirm_payments",
                            "afterpay_clearpay_payments",
                            "alma_payments",
                            "amazon_pay_payments",
                            "automatic_indirect_tax",
                            "au_becs_debit_payments",
                            "bacs_debit_payments",
                            "bancontact_payments",
                            "bank_accounts.ach",
                            "bank_accounts.fedwire",
                            "bank_accounts.fps",
                            "bank_accounts.local",
                            "bank_accounts.rtp",
                            "bank_accounts.sepa",
                            "bank_accounts.sepa_instant",
                            "bank_accounts.swift",
                            "bank_accounts.wire",
                            "billie_payments",
                            "blik_payments",
                            "blik_recurring_payments",
                            "boleto_payments",
                            "business_storage.inbound.eur",
                            "business_storage.inbound.gbp",
                            "business_storage.inbound.usd",
                            "business_storage.outbound.eur",
                            "business_storage.outbound.gbp",
                            "business_storage.outbound.usd",
                            "cards",
                            "card_payments",
                            "cartes_bancaires_payments",
                            "cashapp_payments",
                            "crypto_wallets",
                            "eps_payments",
                            "financial_addresses.bank_accounts",
                            "fpx_payments",
                            "gb_bank_transfer_payments",
                            "grabpay_payments",
                            "holds_currencies.eur",
                            "holds_currencies.gbp",
                            "holds_currencies.usd",
                            "ideal_payments",
                            "inbound_transfers.bank_accounts",
                            "jcb_payments",
                            "jp_bank_transfer_payments",
                            "kakao_pay_payments",
                            "klarna_payments",
                            "konbini_payments",
                            "kr_card_payments",
                            "link_payments",
                            "mb_way_payments",
                            "mobilepay_payments",
                            "multibanco_payments",
                            "mx_bank_transfer_payments",
                            "naver_pay_payments",
                            "nz_bank_account_becs_debit_payments",
                            "outbound_payments.bank_accounts",
                            "outbound_payments.cards",
                            "outbound_payments.financial_accounts",
                            "outbound_transfers.bank_accounts",
                            "outbound_transfers.financial_accounts",
                            "oxxo_payments",
                            "p24_payments",
                            "payco_payments",
                            "paynow_payments",
                            "paypay_payments",
                            "pay_by_bank_payments",
                            "pix_payments",
                            "promptpay_payments",
                            "received_credits.bank_accounts",
                            "received_debits.bank_accounts",
                            "revolut_pay_payments",
                            "samsung_pay_payments",
                            "satispay_payments",
                            "sepa_bank_transfer_payments",
                            "sepa_debit_payments",
                            "stripe_balance.payouts",
                            "stripe_balance.stripe_transfers",
                            "swish_payments",
                            "twint_payments",
                            "us_bank_transfer_payments",
                            "wero_payments",
                            "zip_payments",
                        ],
                        str,
                    ]
                    """
                    The name of the Capability which will be restricted.
                    """
                    configuration: Union[
                        Literal[
                            "customer",
                            "merchant",
                            "money_manager",
                            "recipient",
                            "storer",
                        ],
                        str,
                    ]
                    """
                    The configuration which specifies the Capability which will be restricted.
                    """
                    deadline: Deadline
                    """
                    Details about when in the account lifecycle the requirement must be collected by the avoid the Capability restriction.
                    """
                    _inner_class_types = {"deadline": Deadline}

                restricts_capabilities: Optional[List[RestrictsCapability]]
                """
                The Capabilities that will be restricted if the requirement is not collected and satisfactory to Stripe.
                """
                _inner_class_types = {
                    "restricts_capabilities": RestrictsCapability,
                }

            class MinimumDeadline(StripeObject):
                status: Literal["currently_due", "eventually_due", "past_due"]
                """
                The current status of the requirement's impact.
                """

            class Reference(StripeObject):
                inquiry: Optional[str]
                """
                If `inquiry` is the type, the inquiry token.
                """
                resource: Optional[str]
                """
                If the type is an API resource, such as `person` or `payment_method`, the ID of that resource.
                """
                type: Union[
                    Literal["inquiry", "payment_method", "person"], str
                ]
                """
                The type of the reference. If the type is "inquiry", the inquiry token can be found in the "inquiry" field.
                Otherwise the type is an API resource, the token for which can be found in the "resource" field.
                """

            class RequestedReason(StripeObject):
                code: Literal["routine_onboarding", "routine_verification"]
                """
                Machine-readable description of Stripe's reason for collecting the requirement.
                """

            awaiting_action_from: Literal["stripe", "user"]
            """
            Indicates whether the user or Stripe is currently responsible for taking action on the requirement. Value can be `user` or `stripe`.
            """
            description: str
            """
            Machine-readable string describing the requirement.
            """
            errors: List[Error]
            """
            Descriptions of why the requirement must be collected, or why the collected information isn't satisfactory to Stripe.
            """
            impact: Impact
            """
            A hash describing the impact of not collecting the requirement, or Stripe not being able to verify the collected information.
            """
            minimum_deadline: MinimumDeadline
            """
            The soonest point when the account will be impacted by not providing the requirement.
            """
            reference: Optional[Reference]
            """
            A reference to the location of the requirement.
            """
            requested_reasons: List[RequestedReason]
            """
            A list of reasons why Stripe is collecting the requirement.
            """
            _inner_class_types = {
                "errors": Error,
                "impact": Impact,
                "minimum_deadline": MinimumDeadline,
                "reference": Reference,
                "requested_reasons": RequestedReason,
            }

        class Summary(StripeObject):
            class MinimumDeadline(StripeObject):
                status: Literal["currently_due", "eventually_due", "past_due"]
                """
                The current strictest status of all requirements on the Account.
                """
                time: Optional[str]
                """
                The soonest RFC3339 date & time UTC value a requirement can impact the Account.
                """

            minimum_deadline: Optional[MinimumDeadline]
            """
            The soonest deadline across the Account's requirements: `status` is the strictest current status of all requirements, and `time` is the soonest time a requirement can impact the Account.
            """
            _inner_class_types = {"minimum_deadline": MinimumDeadline}

        alternatives: Optional[List[Alternative]]
        """
        A list of alternative sets of requirements that can be provided in lieu of requirements in `entries`.
        """
        entries: Optional[List[Entry]]
        """
        A list of requirements for the Account.
        """
        minimum_transition_date: Optional[str]
        """
        The time at which the future requirements become effective.
        """
        summary: Optional[Summary]
        """
        An object containing an overview of requirements for the Account.
        """
        _inner_class_types = {
            "alternatives": Alternative,
            "entries": Entry,
            "summary": Summary,
        }

    class Identity(StripeObject):
        class Attestations(StripeObject):
            class DirectorshipDeclaration(StripeObject):
                date: Optional[str]
                """
                The time marking when the director attestation was made. Represented as a RFC 3339 date & time UTC value in millisecond precision, for example: 2022-09-18T13:22:18.123Z.
                """
                ip: Optional[str]
                """
                The IP address from which the director attestation was made.
                """
                user_agent: Optional[str]
                """
                The user agent of the browser from which the director attestation was made.
                """

            class OwnershipDeclaration(StripeObject):
                date: Optional[str]
                """
                The time marking when the beneficial owner attestation was made. Represented as a RFC 3339 date & time UTC value in millisecond precision, for example: 2022-09-18T13:22:18.123Z.
                """
                ip: Optional[str]
                """
                The IP address from which the beneficial owner attestation was made.
                """
                user_agent: Optional[str]
                """
                The user agent of the browser from which the beneficial owner attestation was made.
                """

            class PersonsProvided(StripeObject):
                directors: Optional[bool]
                """
                Whether the company's directors have been provided. Set this Boolean to true after creating all the company's directors with the [Persons API](https://docs.stripe.com/api/v2/core/persons/create).
                """
                executives: Optional[bool]
                """
                Whether the company's executives have been provided. Set this Boolean to true after creating all the company's executives with the [Persons API](https://docs.stripe.com/api/v2/core/persons/create).
                """
                owners: Optional[bool]
                """
                Whether the company's owners have been provided. Set this Boolean to true after creating all the company's owners with the [Persons API](https://docs.stripe.com/api/v2/core/persons/create).
                """
                ownership_exemption_reason: Optional[
                    Literal[
                        "qualified_entity_exceeds_ownership_threshold",
                        "qualifies_as_financial_institution",
                    ]
                ]
                """
                Reason for why the company is exempt from providing ownership information.
                """

            class RepresentativeDeclaration(StripeObject):
                date: Optional[str]
                """
                The time marking when the representative attestation was made. Represented as a RFC 3339 date & time UTC value in millisecond precision, for example: 2022-09-18T13:22:18.123Z.
                """
                ip: Optional[str]
                """
                The IP address from which the representative attestation was made.
                """
                user_agent: Optional[str]
                """
                The user agent of the browser from which the representative attestation was made.
                """

            class TermsOfService(StripeObject):
                class Account(StripeObject):
                    date: Optional[str]
                    """
                    The time when the Account's representative accepted the terms of service. Represented as a RFC 3339 date & time UTC value in millisecond precision, for example: 2022-09-18T13:22:18.123Z.
                    """
                    ip: Optional[str]
                    """
                    The IP address from which the Account's representative accepted the terms of service.
                    """
                    user_agent: Optional[str]
                    """
                    The user agent of the browser from which the Account's representative accepted the terms of service.
                    """

                class MoneyManager(StripeObject):
                    date: Optional[str]
                    """
                    The time when the Account's representative accepted the terms of service. Represented as a RFC 3339 date & time UTC value in millisecond precision, for example: 2022-09-18T13:22:18.123Z.
                    """
                    ip: Optional[str]
                    """
                    The IP address from which the Account's representative accepted the terms of service.
                    """
                    user_agent: Optional[str]
                    """
                    The user agent of the browser from which the Account's representative accepted the terms of service.
                    """

                account: Optional[Account]
                """
                Details on the Account's acceptance of the Stripe Services Agreement.
                """
                money_manager: Optional[MoneyManager]
                """
                Details on the Account's acceptance of Treasury-specific terms of service.
                """
                _inner_class_types = {
                    "account": Account,
                    "money_manager": MoneyManager,
                }

            directorship_declaration: Optional[DirectorshipDeclaration]
            """
            This hash is used to attest that the directors information provided to Stripe is both current and correct.
            """
            ownership_declaration: Optional[OwnershipDeclaration]
            """
            This hash is used to attest that the beneficial owner information provided to Stripe is both current and correct.
            """
            persons_provided: Optional[PersonsProvided]
            """
            Attestation that all Persons with a specific Relationship value have been provided.
            """
            representative_declaration: Optional[RepresentativeDeclaration]
            """
            This hash is used to attest that the representative is authorized to act as the representative of their legal entity.
            """
            terms_of_service: Optional[TermsOfService]
            """
            Attestations of accepted terms of service agreements.
            """
            _inner_class_types = {
                "directorship_declaration": DirectorshipDeclaration,
                "ownership_declaration": OwnershipDeclaration,
                "persons_provided": PersonsProvided,
                "representative_declaration": RepresentativeDeclaration,
                "terms_of_service": TermsOfService,
            }

        class BusinessDetails(StripeObject):
            class AdditionalAddress(StripeObject):
                city: Optional[str]
                """
                City, district, suburb, town, or village.
                """
                country: Optional[str]
                """
                Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
                """
                line1: Optional[str]
                """
                Address line 1 (e.g., street, PO Box, or company name).
                """
                line2: Optional[str]
                """
                Address line 2 (e.g., apartment, suite, unit, or building).
                """
                postal_code: Optional[str]
                """
                ZIP or postal code.
                """
                purpose: Literal[
                    "administrative", "physical", "principal_place_of_business"
                ]
                """
                Purpose of additional address.
                """
                state: Optional[str]
                """
                State, county, province, or region.
                """
                town: Optional[str]
                """
                Town or district.
                """

            class Address(StripeObject):
                city: Optional[str]
                """
                City, district, suburb, town, or village.
                """
                country: Optional[str]
                """
                Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
                """
                line1: Optional[str]
                """
                Address line 1 (e.g., street, PO Box, or company name).
                """
                line2: Optional[str]
                """
                Address line 2 (e.g., apartment, suite, unit, or building).
                """
                postal_code: Optional[str]
                """
                ZIP or postal code.
                """
                state: Optional[str]
                """
                State, county, province, or region.
                """
                town: Optional[str]
                """
                Town or district.
                """

            class AnnualRevenue(StripeObject):
                amount: Optional[Amount]
                """
                Annual revenue amount in minor currency units (for example, '123' for 1.23 USD).
                """
                fiscal_year_end: Optional[str]
                """
                The close-out date of the preceding fiscal year in ISO 8601 format. E.g. 2023-12-31 for the 31st of December, 2023.
                """

            class Documents(StripeObject):
                class BankAccountOwnershipVerification(StripeObject):
                    files: List[str]
                    """
                    One or more document IDs returned by a [file upload](https://docs.stripe.com/api/files/create) with a purpose value of `account_requirement`.
                    """
                    type: Union[Literal["files"], str]
                    """
                    The format of the document. Currently supports `files` only.
                    """

                class CompanyLicense(StripeObject):
                    files: List[str]
                    """
                    One or more document IDs returned by a [file upload](https://docs.stripe.com/api/files/create) with a purpose value of `account_requirement`.
                    """
                    type: Union[Literal["files"], str]
                    """
                    The format of the document. Currently supports `files` only.
                    """

                class CompanyMemorandumOfAssociation(StripeObject):
                    files: List[str]
                    """
                    One or more document IDs returned by a [file upload](https://docs.stripe.com/api/files/create) with a purpose value of `account_requirement`.
                    """
                    type: Union[Literal["files"], str]
                    """
                    The format of the document. Currently supports `files` only.
                    """

                class CompanyMinisterialDecree(StripeObject):
                    files: List[str]
                    """
                    One or more document IDs returned by a [file upload](https://docs.stripe.com/api/files/create) with a purpose value of `account_requirement`.
                    """
                    type: Union[Literal["files"], str]
                    """
                    The format of the document. Currently supports `files` only.
                    """

                class CompanyRegistrationVerification(StripeObject):
                    files: List[str]
                    """
                    One or more document IDs returned by a [file upload](https://docs.stripe.com/api/files/create) with a purpose value of `account_requirement`.
                    """
                    type: Union[Literal["files"], str]
                    """
                    The format of the document. Currently supports `files` only.
                    """

                class CompanyTaxIdVerification(StripeObject):
                    files: List[str]
                    """
                    One or more document IDs returned by a [file upload](https://docs.stripe.com/api/files/create) with a purpose value of `account_requirement`.
                    """
                    type: Union[Literal["files"], str]
                    """
                    The format of the document. Currently supports `files` only.
                    """

                class PrimaryVerification(StripeObject):
                    class FrontBack(StripeObject):
                        back: Optional[str]
                        """
                        A [file upload](https://docs.stripe.com/api/files/create) token representing the back of the verification document. The purpose of the uploaded file should be 'identity_document'. The uploaded file needs to be a color image (smaller than 8,000px by 8,000px), in JPG, PNG, or PDF format, and less than 10 MB in size.
                        """
                        front: str
                        """
                        A [file upload](https://docs.stripe.com/api/files/create) token representing the front of the verification document. The purpose of the uploaded file should be 'identity_document'. The uploaded file needs to be a color image (smaller than 8,000px by 8,000px), in JPG, PNG, or PDF format, and less than 10 MB in size.
                        """

                    front_back: FrontBack
                    """
                    The [file upload](https://docs.stripe.com/api/files/create) tokens for the front and back of the verification document.
                    """
                    type: Union[Literal["front_back"], str]
                    """
                    The format of the verification document. Currently supports `front_back` only.
                    """
                    _inner_class_types = {"front_back": FrontBack}

                class ProofOfAddress(StripeObject):
                    files: List[str]
                    """
                    One or more document IDs returned by a [file upload](https://docs.stripe.com/api/files/create) with a purpose value of `account_requirement`.
                    """
                    type: Union[Literal["files"], str]
                    """
                    The format of the document. Currently supports `files` only.
                    """

                class ProofOfBusinessPresence(StripeObject):
                    files: List[str]
                    """
                    One or more document IDs returned by a [file upload](https://docs.stripe.com/api/files/create) with a purpose value of `account_requirement`.
                    """
                    type: Union[Literal["files"], str]
                    """
                    The format of the document. Currently supports `files` only.
                    """

                class ProofOfRegistration(StripeObject):
                    class Signer(StripeObject):
                        person: str
                        """
                        Person signing the document.
                        """

                    files: List[str]
                    """
                    One or more document IDs returned by a [file upload](https://docs.stripe.com/api/files/create) with a purpose value of `account_requirement`.
                    """
                    signer: Optional[Signer]
                    """
                    Person that is signing the document.
                    """
                    type: Union[Literal["files"], str]
                    """
                    The format of the document. Currently supports `files` only.
                    """
                    _inner_class_types = {"signer": Signer}

                class ProofOfUltimateBeneficialOwnership(StripeObject):
                    class Signer(StripeObject):
                        person: str
                        """
                        Person signing the document.
                        """

                    files: List[str]
                    """
                    One or more document IDs returned by a [file upload](https://docs.stripe.com/api/files/create) with a purpose value of `account_requirement`.
                    """
                    signer: Optional[Signer]
                    """
                    Person that is signing the document.
                    """
                    type: Union[Literal["files"], str]
                    """
                    The format of the document. Currently supports `files` only.
                    """
                    _inner_class_types = {"signer": Signer}

                bank_account_ownership_verification: Optional[
                    BankAccountOwnershipVerification
                ]
                """
                One or more documents that support the Bank account ownership verification requirement. Must be a document associated with the account's primary active bank account that displays the last 4 digits of the account number, either a statement or a check.
                """
                company_license: Optional[CompanyLicense]
                """
                One or more documents that demonstrate proof of a company's license to operate.
                """
                company_memorandum_of_association: Optional[
                    CompanyMemorandumOfAssociation
                ]
                """
                One or more documents showing the company's Memorandum of Association.
                """
                company_ministerial_decree: Optional[CompanyMinisterialDecree]
                """
                Certain countries only: One or more documents showing the ministerial decree legalizing the company's establishment.
                """
                company_registration_verification: Optional[
                    CompanyRegistrationVerification
                ]
                """
                One or more documents that demonstrate proof of a company's registration with the appropriate local authorities.
                """
                company_tax_id_verification: Optional[CompanyTaxIdVerification]
                """
                One or more documents that demonstrate proof of a company's tax ID.
                """
                primary_verification: Optional[PrimaryVerification]
                """
                A document verifying the business.
                """
                proof_of_address: Optional[ProofOfAddress]
                """
                One or more documents that demonstrate proof of address.
                """
                proof_of_business_presence: Optional[ProofOfBusinessPresence]
                """
                One or more documents that demonstrate proof of business presence.
                """
                proof_of_registration: Optional[ProofOfRegistration]
                """
                One or more documents showing the company's proof of registration with the national business registry.
                """
                proof_of_ultimate_beneficial_ownership: Optional[
                    ProofOfUltimateBeneficialOwnership
                ]
                """
                One or more documents that demonstrate proof of ultimate beneficial ownership.
                """
                _inner_class_types = {
                    "bank_account_ownership_verification": BankAccountOwnershipVerification,
                    "company_license": CompanyLicense,
                    "company_memorandum_of_association": CompanyMemorandumOfAssociation,
                    "company_ministerial_decree": CompanyMinisterialDecree,
                    "company_registration_verification": CompanyRegistrationVerification,
                    "company_tax_id_verification": CompanyTaxIdVerification,
                    "primary_verification": PrimaryVerification,
                    "proof_of_address": ProofOfAddress,
                    "proof_of_business_presence": ProofOfBusinessPresence,
                    "proof_of_registration": ProofOfRegistration,
                    "proof_of_ultimate_beneficial_ownership": ProofOfUltimateBeneficialOwnership,
                }

            class IdNumber(StripeObject):
                registrar: Optional[str]
                """
                The registrar of the ID number (Only valid for DE ID number types).
                """
                type: Union[
                    Literal[
                        "ae_crn",
                        "ae_vat",
                        "ag_tin",
                        "ao_nif",
                        "ar_cuit",
                        "at_fn",
                        "at_stn",
                        "at_vat",
                        "au_abn",
                        "au_acn",
                        "au_in",
                        "au_wpn",
                        "az_tin",
                        "ba_pib",
                        "bd_etin",
                        "be_cbe",
                        "be_vat",
                        "bg_uic",
                        "bg_vat",
                        "bj_ifu",
                        "br_cnpj",
                        "ca_cn",
                        "ca_crarr",
                        "ca_gst_hst",
                        "ca_neq",
                        "ca_qst",
                        "ca_rid",
                        "ch_chid",
                        "ch_uid",
                        "cl_rut",
                        "cn_uscc",
                        "cr_cpj",
                        "cr_nite",
                        "cy_he",
                        "cy_tic",
                        "cy_vat",
                        "cz_dic",
                        "cz_ico",
                        "cz_vat",
                        "de_hrn",
                        "de_stn",
                        "de_vat",
                        "dk_cvr",
                        "dk_vat",
                        "do_rcn",
                        "dz_nif",
                        "ee_rk",
                        "ee_vat",
                        "es_cif",
                        "es_vat",
                        "et_tin",
                        "fi_vat",
                        "fi_yt",
                        "fr_rna",
                        "fr_siren",
                        "fr_vat",
                        "gb_crn",
                        "gb_vat",
                        "ge_tin",
                        "gi_crn",
                        "gi_vat",
                        "gr_afm",
                        "gr_gemi",
                        "gr_vat",
                        "gt_nit",
                        "hk_br",
                        "hk_cr",
                        "hr_mbs",
                        "hr_oib",
                        "hr_vat",
                        "hu_cjs",
                        "hu_tin",
                        "hu_vat",
                        "id_npwp",
                        "ie_crn",
                        "ie_trn",
                        "ie_vat",
                        "il_tin",
                        "il_vat",
                        "in_gst",
                        "in_pan",
                        "is_kt",
                        "it_rea",
                        "it_vat",
                        "jp_cn",
                        "kh_tin",
                        "kr_brn",
                        "kz_bin",
                        "la_tin",
                        "lc_tin",
                        "li_uid",
                        "li_vat",
                        "lt_ccrn",
                        "lt_vat",
                        "lu_nif",
                        "lu_rcs",
                        "lu_vat",
                        "lv_urn",
                        "lv_vat",
                        "md_cf",
                        "mg_nif",
                        "mk_edb",
                        "mt_crn",
                        "mt_tin",
                        "mt_vat",
                        "mu_vat",
                        "mx_rfc",
                        "my_brn",
                        "my_coid",
                        "my_itn",
                        "my_sst",
                        "mz_nuit",
                        "ne_tin",
                        "nl_kvk",
                        "nl_rsin",
                        "nl_vat",
                        "no_orgnr",
                        "nz_bn",
                        "nz_ird",
                        "om_tin",
                        "pe_ruc",
                        "pk_ntn",
                        "pl_nip",
                        "pl_regon",
                        "pl_vat",
                        "pt_vat",
                        "qa_tin",
                        "ro_cui",
                        "ro_orc",
                        "ro_vat",
                        "rw_tin",
                        "sa_crn",
                        "sa_tin",
                        "se_orgnr",
                        "se_vat",
                        "sg_uen",
                        "si_msp",
                        "si_tin",
                        "si_vat",
                        "sk_dic",
                        "sk_ico",
                        "sk_vat",
                        "sm_coe",
                        "th_crn",
                        "th_prn",
                        "th_tin",
                        "tr_tin",
                        "tt_bir",
                        "tt_vat",
                        "us_ein",
                        "vn_tin",
                    ],
                    str,
                ]
                """
                Open Enum. The ID number type of a business entity.
                """
                value: Optional[str]
                """
                The value of the ID number. Returned only when the API key is authorized to read it; otherwise null.
                """

            class MonthlyEstimatedRevenue(StripeObject):
                amount: Optional[Amount]
                """
                Estimated monthly revenue amount in minor currency units (for example, '123' for 1.23 USD).
                """

            class RegistrationDate(StripeObject):
                day: int
                """
                The day of registration, between 1 and 31.
                """
                month: int
                """
                The month of registration, between 1 and 12.
                """
                year: int
                """
                The four-digit year of registration.
                """

            class ScriptAddresses(StripeObject):
                class Kana(StripeObject):
                    city: Optional[str]
                    """
                    City, district, suburb, town, or village.
                    """
                    country: Optional[str]
                    """
                    Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
                    """
                    line1: Optional[str]
                    """
                    Address line 1 (e.g., street, PO Box, or company name).
                    """
                    line2: Optional[str]
                    """
                    Address line 2 (e.g., apartment, suite, unit, or building).
                    """
                    postal_code: Optional[str]
                    """
                    ZIP or postal code.
                    """
                    state: Optional[str]
                    """
                    State, county, province, or region.
                    """
                    town: Optional[str]
                    """
                    Town or district.
                    """

                class Kanji(StripeObject):
                    city: Optional[str]
                    """
                    City, district, suburb, town, or village.
                    """
                    country: Optional[str]
                    """
                    Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
                    """
                    line1: Optional[str]
                    """
                    Address line 1 (e.g., street, PO Box, or company name).
                    """
                    line2: Optional[str]
                    """
                    Address line 2 (e.g., apartment, suite, unit, or building).
                    """
                    postal_code: Optional[str]
                    """
                    ZIP or postal code.
                    """
                    state: Optional[str]
                    """
                    State, county, province, or region.
                    """
                    town: Optional[str]
                    """
                    Town or district.
                    """

                kana: Optional[Kana]
                """
                Kana Address.
                """
                kanji: Optional[Kanji]
                """
                Kanji Address.
                """
                _inner_class_types = {"kana": Kana, "kanji": Kanji}

            class ScriptNames(StripeObject):
                class Chinese(StripeObject):
                    registered_name: Optional[str]
                    """
                    Registered name of the business.
                    """

                class Kana(StripeObject):
                    registered_name: Optional[str]
                    """
                    Registered name of the business.
                    """

                class Kanji(StripeObject):
                    registered_name: Optional[str]
                    """
                    Registered name of the business.
                    """

                chinese: Optional[Chinese]
                """
                Chinese name. The registered name can't exceed 32 characters.
                """
                kana: Optional[Kana]
                """
                Kana name.
                """
                kanji: Optional[Kanji]
                """
                Kanji name.
                """
                _inner_class_types = {
                    "chinese": Chinese,
                    "kana": Kana,
                    "kanji": Kanji,
                }

            additional_addresses: Optional[List[AdditionalAddress]]
            """
            Additional addresses associated with the business.
            """
            address: Optional[Address]
            """
            The company's primary address.
            """
            annual_revenue: Optional[AnnualRevenue]
            """
            The business gross annual revenue for its preceding fiscal year.
            """
            documents: Optional[Documents]
            """
            Documents that may be submitted to satisfy various informational requests.
            """
            estimated_worker_count: Optional[int]
            """
            Estimated maximum number of workers currently engaged by the business (including employees, contractors, and vendors).
            """
            id_numbers: Optional[List[IdNumber]]
            """
            The provided ID numbers of a business entity.
            """
            monthly_estimated_revenue: Optional[MonthlyEstimatedRevenue]
            """
            An estimate of the monthly revenue of the business. Only accepted for accounts in Brazil and India.
            """
            phone: Optional[str]
            """
            The company's phone number (used for verification).
            """
            registered_name: Optional[str]
            """
            The business legal name.
            """
            registration_date: Optional[RegistrationDate]
            """
            When the business was incorporated or registered.
            """
            script_addresses: Optional[ScriptAddresses]
            """
            The business registration address of the business entity in non latin script.
            """
            script_names: Optional[ScriptNames]
            """
            The business legal name in non latin script.
            """
            structure: Optional[
                Union[
                    Literal[
                        "cooperative",
                        "free_zone_establishment",
                        "free_zone_llc",
                        "governmental_unit",
                        "government_instrumentality",
                        "incorporated_association",
                        "incorporated_non_profit",
                        "incorporated_partnership",
                        "limited_liability_partnership",
                        "llc",
                        "multi_member_llc",
                        "private_company",
                        "private_corporation",
                        "private_partnership",
                        "public_company",
                        "public_corporation",
                        "public_listed_corporation",
                        "public_partnership",
                        "registered_charity",
                        "single_member_llc",
                        "sole_establishment",
                        "sole_proprietorship",
                        "tax_exempt_government_instrumentality",
                        "trust",
                        "unincorporated_association",
                        "unincorporated_non_profit",
                        "unincorporated_partnership",
                    ],
                    str,
                ]
            ]
            """
            The category identifying the legal structure of the business.
            """
            _inner_class_types = {
                "additional_addresses": AdditionalAddress,
                "address": Address,
                "annual_revenue": AnnualRevenue,
                "documents": Documents,
                "id_numbers": IdNumber,
                "monthly_estimated_revenue": MonthlyEstimatedRevenue,
                "registration_date": RegistrationDate,
                "script_addresses": ScriptAddresses,
                "script_names": ScriptNames,
            }

        class Individual(StripeObject):
            class AdditionalAddress(StripeObject):
                city: Optional[str]
                """
                City, district, suburb, town, or village.
                """
                country: Optional[str]
                """
                Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
                """
                line1: Optional[str]
                """
                Address line 1 (e.g., street, PO Box, or company name).
                """
                line2: Optional[str]
                """
                Address line 2 (e.g., apartment, suite, unit, or building).
                """
                postal_code: Optional[str]
                """
                ZIP or postal code.
                """
                purpose: Literal["registered"]
                """
                Purpose of additional address.
                """
                state: Optional[str]
                """
                State, county, province, or region.
                """
                town: Optional[str]
                """
                Town or district.
                """

            class AdditionalName(StripeObject):
                full_name: Optional[str]
                """
                The individual's full name.
                """
                given_name: Optional[str]
                """
                The individual's first or given name.
                """
                purpose: Literal["alias", "maiden"]
                """
                The purpose or type of the additional name.
                """
                surname: Optional[str]
                """
                The individual's last or family name.
                """

            class AdditionalTermsOfService(StripeObject):
                class Account(StripeObject):
                    date: Optional[str]
                    """
                    The time when the Account's representative accepted the terms of service. Represented as a RFC 3339 date & time UTC value in millisecond precision, for example: 2022-09-18T13:22:18.123Z.
                    """
                    ip: Optional[str]
                    """
                    The IP address from which the Account's representative accepted the terms of service.
                    """
                    user_agent: Optional[str]
                    """
                    The user agent of the browser from which the Account's representative accepted the terms of service.
                    """

                account: Optional[Account]
                """
                Stripe terms of service agreement.
                """
                _inner_class_types = {"account": Account}

            class Address(StripeObject):
                city: Optional[str]
                """
                City, district, suburb, town, or village.
                """
                country: Optional[str]
                """
                Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
                """
                line1: Optional[str]
                """
                Address line 1 (e.g., street, PO Box, or company name).
                """
                line2: Optional[str]
                """
                Address line 2 (e.g., apartment, suite, unit, or building).
                """
                postal_code: Optional[str]
                """
                ZIP or postal code.
                """
                state: Optional[str]
                """
                State, county, province, or region.
                """
                town: Optional[str]
                """
                Town or district.
                """

            class DateOfBirth(StripeObject):
                day: int
                """
                The day of birth, between 1 and 31.
                """
                month: int
                """
                The month of birth, between 1 and 12.
                """
                year: int
                """
                The four-digit year of birth.
                """

            class Documents(StripeObject):
                class CompanyAuthorization(StripeObject):
                    files: List[str]
                    """
                    One or more document IDs returned by a [file upload](https://docs.stripe.com/api/files/create) with a purpose value of `account_requirement`.
                    """
                    type: Union[Literal["files"], str]
                    """
                    The format of the document. Currently supports `files` only.
                    """

                class Passport(StripeObject):
                    files: List[str]
                    """
                    One or more document IDs returned by a [file upload](https://docs.stripe.com/api/files/create) with a purpose value of `account_requirement`.
                    """
                    type: Union[Literal["files"], str]
                    """
                    The format of the document. Currently supports `files` only.
                    """

                class PrimaryVerification(StripeObject):
                    class FrontBack(StripeObject):
                        back: Optional[str]
                        """
                        A [file upload](https://docs.stripe.com/api/files/create) token representing the back of the verification document. The purpose of the uploaded file should be 'identity_document'. The uploaded file needs to be a color image (smaller than 8,000px by 8,000px), in JPG, PNG, or PDF format, and less than 10 MB in size.
                        """
                        front: str
                        """
                        A [file upload](https://docs.stripe.com/api/files/create) token representing the front of the verification document. The purpose of the uploaded file should be 'identity_document'. The uploaded file needs to be a color image (smaller than 8,000px by 8,000px), in JPG, PNG, or PDF format, and less than 10 MB in size.
                        """

                    front_back: FrontBack
                    """
                    The [file upload](https://docs.stripe.com/api/files/create) tokens for the front and back of the verification document.
                    """
                    type: Union[Literal["front_back"], str]
                    """
                    The format of the verification document. Currently supports `front_back` only.
                    """
                    _inner_class_types = {"front_back": FrontBack}

                class SecondaryVerification(StripeObject):
                    class FrontBack(StripeObject):
                        back: Optional[str]
                        """
                        A [file upload](https://docs.stripe.com/api/files/create) token representing the back of the verification document. The purpose of the uploaded file should be 'identity_document'. The uploaded file needs to be a color image (smaller than 8,000px by 8,000px), in JPG, PNG, or PDF format, and less than 10 MB in size.
                        """
                        front: str
                        """
                        A [file upload](https://docs.stripe.com/api/files/create) token representing the front of the verification document. The purpose of the uploaded file should be 'identity_document'. The uploaded file needs to be a color image (smaller than 8,000px by 8,000px), in JPG, PNG, or PDF format, and less than 10 MB in size.
                        """

                    front_back: FrontBack
                    """
                    The [file upload](https://docs.stripe.com/api/files/create) tokens for the front and back of the verification document.
                    """
                    type: Union[Literal["front_back"], str]
                    """
                    The format of the verification document. Currently supports `front_back` only.
                    """
                    _inner_class_types = {"front_back": FrontBack}

                class Visa(StripeObject):
                    files: List[str]
                    """
                    One or more document IDs returned by a [file upload](https://docs.stripe.com/api/files/create) with a purpose value of `account_requirement`.
                    """
                    type: Union[Literal["files"], str]
                    """
                    The format of the document. Currently supports `files` only.
                    """

                company_authorization: Optional[CompanyAuthorization]
                """
                One or more documents that demonstrate proof that this person is authorized to represent the company.
                """
                passport: Optional[Passport]
                """
                One or more documents showing the person's passport page with photo and personal data.
                """
                primary_verification: Optional[PrimaryVerification]
                """
                An identifying document showing the person's name, either a passport or local ID card.
                """
                secondary_verification: Optional[SecondaryVerification]
                """
                A document showing address, either a passport, local ID card, or utility bill from a well-known utility company.
                """
                visa: Optional[Visa]
                """
                One or more documents showing the person's visa required for living in the country where they are residing.
                """
                _inner_class_types = {
                    "company_authorization": CompanyAuthorization,
                    "passport": Passport,
                    "primary_verification": PrimaryVerification,
                    "secondary_verification": SecondaryVerification,
                    "visa": Visa,
                }

            class IdNumber(StripeObject):
                type: Union[
                    Literal[
                        "ae_eid",
                        "ae_pp",
                        "al_pp",
                        "am_pp",
                        "ao_nif",
                        "ar_cuil",
                        "ar_dni",
                        "ar_pp",
                        "at_pp",
                        "at_stn",
                        "au_pp",
                        "az_pin",
                        "az_pp",
                        "az_tin",
                        "bd_brc",
                        "bd_etin",
                        "bd_nid",
                        "bd_pp",
                        "be_nrn",
                        "be_pp",
                        "bg_pp",
                        "bg_ucn",
                        "bh_pp",
                        "bj_pp",
                        "bn_nric",
                        "bo_pp",
                        "br_cpf",
                        "br_pp",
                        "br_rg",
                        "bs_pp",
                        "bs_tin",
                        "by_pp",
                        "ca_pp",
                        "ca_sin",
                        "ch_oasi",
                        "ch_pp",
                        "ci_pp",
                        "cl_pp",
                        "cl_rut",
                        "cm_pp",
                        "cn_pp",
                        "cn_ric",
                        "cn_tp",
                        "co_nuip",
                        "co_pp",
                        "cr_ci",
                        "cr_cpf",
                        "cr_dimex",
                        "cr_nite",
                        "cr_pp",
                        "cy_pp",
                        "cy_tic",
                        "cz_dic",
                        "cz_pp",
                        "cz_rc",
                        "de_pp",
                        "de_stn",
                        "dk_cpr",
                        "dk_pp",
                        "do_cie",
                        "do_pp",
                        "do_rcn",
                        "dz_pp",
                        "ec_ci",
                        "ec_pp",
                        "ee_ik",
                        "ee_pp",
                        "eg_pp",
                        "es_nif",
                        "es_pp",
                        "et_tin",
                        "fi_hetu",
                        "fi_pp",
                        "fr_nir",
                        "fr_pp",
                        "fr_spi",
                        "ga_nif",
                        "gb_nino",
                        "gb_pp",
                        "ge_pp",
                        "gh_pp",
                        "gr_afm",
                        "gr_pp",
                        "gt_cui",
                        "gt_nit",
                        "gt_pp",
                        "hk_id",
                        "hk_pp",
                        "hn_dni",
                        "hn_pp",
                        "hr_oib",
                        "hr_pp",
                        "ht_pp",
                        "hu_ad",
                        "hu_pp",
                        "id_nik",
                        "id_pp",
                        "ie_pp",
                        "ie_ppsn",
                        "il_pp",
                        "in_pan",
                        "in_pp",
                        "iq_pp",
                        "is_kt",
                        "is_pp",
                        "it_cf",
                        "it_pp",
                        "je_pp",
                        "jm_pp",
                        "jo_pp",
                        "jp_inc",
                        "jp_pp",
                        "ke_pin",
                        "ke_pp",
                        "kr_pp",
                        "kw_pp",
                        "kz_iin",
                        "kz_pp",
                        "lb_pp",
                        "li_peid",
                        "li_pp",
                        "lk_pp",
                        "lt_ak",
                        "lt_pp",
                        "lu_nif",
                        "lu_pp",
                        "lv_pk",
                        "lv_pp",
                        "ma_pp",
                        "md_cf",
                        "md_pp",
                        "mg_nif",
                        "mk_pin",
                        "mk_pp",
                        "mm_pp",
                        "mn_pp",
                        "mt_pp",
                        "mu_pp",
                        "mx_curp",
                        "mx_pp",
                        "mx_rfc",
                        "my_nric",
                        "my_pp",
                        "mz_nuit",
                        "ng_nin",
                        "ng_pp",
                        "nl_bsn",
                        "nl_pp",
                        "no_nin",
                        "no_pp",
                        "np_pp",
                        "nz_ird",
                        "nz_pp",
                        "pa_pp",
                        "pe_dni",
                        "pe_pp",
                        "ph_pp",
                        "pk_cnic",
                        "pk_pp",
                        "pk_snic",
                        "pl_pesel",
                        "pl_pp",
                        "pr_pp",
                        "ps_pp",
                        "pt_nif",
                        "pt_pp",
                        "py_ci",
                        "py_pp",
                        "ro_cnp",
                        "ro_pp",
                        "rs_jmbg",
                        "rs_pp",
                        "ru_pp",
                        "rw_tin",
                        "sa_pp",
                        "sa_ptin",
                        "sa_tin",
                        "se_pin",
                        "se_pp",
                        "sg_fin",
                        "sg_nric",
                        "sg_pp",
                        "si_pp",
                        "si_ptin",
                        "sk_dic",
                        "sk_pp",
                        "sv_pp",
                        "th_lc",
                        "th_pin",
                        "th_pp",
                        "tn_pp",
                        "tr_pp",
                        "tr_tin",
                        "tt_bir",
                        "tw_pp",
                        "ua_pp",
                        "ug_pp",
                        "us_itin",
                        "us_itin_last_4",
                        "us_pp",
                        "us_ssn",
                        "us_ssn_last_4",
                        "uy_dni",
                        "uy_pp",
                        "uz_pp",
                        "uz_tin",
                        "ve_pp",
                        "vn_pp",
                        "za_id",
                        "za_pp",
                    ],
                    str,
                ]
                """
                The ID number type of an individual.
                """
                value: Optional[str]
                """
                The value of the ID number. Returned only when the API key is authorized to read it; otherwise null.
                """

            class Relationship(StripeObject):
                authorizer: Optional[bool]
                """
                Whether the individual is an authorizer of the Account's identity.
                """
                director: Optional[bool]
                """
                Whether the individual is a director of the Account's identity. Directors are typically members of the governing board of the company or are responsible for making sure that the company meets its regulatory obligations.
                """
                executive: Optional[bool]
                """
                Whether the individual has significant responsibility to control, manage, or direct the organization.
                """
                legal_guardian: Optional[bool]
                """
                Whether the individual is the legal guardian of the Account's representative.
                """
                owner: Optional[bool]
                """
                Whether the individual is an owner of the Account's identity.
                """
                percent_ownership: Optional[Decimal]
                """
                The percentage of the Account's identity that the individual owns.
                """
                representative: Optional[bool]
                """
                Whether the individual is authorized as the primary representative of the Account. This is the person nominated by the business to provide information about themselves, and general information about the account. There can only be one representative at any given time. At the time the account is created, this person should be set to the person responsible for opening the account.
                """
                title: Optional[str]
                """
                The individual's title (e.g., CEO, Support Engineer).
                """
                _field_encodings = {"percent_ownership": "decimal_string"}

            class ScriptAddresses(StripeObject):
                class Kana(StripeObject):
                    city: Optional[str]
                    """
                    City, district, suburb, town, or village.
                    """
                    country: Optional[str]
                    """
                    Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
                    """
                    line1: Optional[str]
                    """
                    Address line 1 (e.g., street, PO Box, or company name).
                    """
                    line2: Optional[str]
                    """
                    Address line 2 (e.g., apartment, suite, unit, or building).
                    """
                    postal_code: Optional[str]
                    """
                    ZIP or postal code.
                    """
                    state: Optional[str]
                    """
                    State, county, province, or region.
                    """
                    town: Optional[str]
                    """
                    Town or district.
                    """

                class Kanji(StripeObject):
                    city: Optional[str]
                    """
                    City, district, suburb, town, or village.
                    """
                    country: Optional[str]
                    """
                    Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
                    """
                    line1: Optional[str]
                    """
                    Address line 1 (e.g., street, PO Box, or company name).
                    """
                    line2: Optional[str]
                    """
                    Address line 2 (e.g., apartment, suite, unit, or building).
                    """
                    postal_code: Optional[str]
                    """
                    ZIP or postal code.
                    """
                    state: Optional[str]
                    """
                    State, county, province, or region.
                    """
                    town: Optional[str]
                    """
                    Town or district.
                    """

                kana: Optional[Kana]
                """
                Kana Address.
                """
                kanji: Optional[Kanji]
                """
                Kanji Address.
                """
                _inner_class_types = {"kana": Kana, "kanji": Kanji}

            class ScriptNames(StripeObject):
                class Chinese(StripeObject):
                    given_name: Optional[str]
                    """
                    The person's first or given name.
                    """
                    surname: Optional[str]
                    """
                    The person's last or family name.
                    """

                class Kana(StripeObject):
                    given_name: Optional[str]
                    """
                    The person's first or given name.
                    """
                    surname: Optional[str]
                    """
                    The person's last or family name.
                    """

                class Kanji(StripeObject):
                    given_name: Optional[str]
                    """
                    The person's first or given name.
                    """
                    surname: Optional[str]
                    """
                    The person's last or family name.
                    """

                chinese: Optional[Chinese]
                """
                Persons name in Chinese script. The surname and given name combined can't exceed 32 characters.
                """
                kana: Optional[Kana]
                """
                Persons name in kana script.
                """
                kanji: Optional[Kanji]
                """
                Persons name in kanji script.
                """
                _inner_class_types = {
                    "chinese": Chinese,
                    "kana": Kana,
                    "kanji": Kanji,
                }

            account: str
            """
            The account ID which the individual belongs to.
            """
            additional_addresses: Optional[List[AdditionalAddress]]
            """
            Additional addresses associated with the individual.
            """
            additional_names: Optional[List[AdditionalName]]
            """
            Additional names (e.g. aliases) associated with the individual.
            """
            additional_terms_of_service: Optional[AdditionalTermsOfService]
            """
            Terms of service acceptances.
            """
            address: Optional[Address]
            """
            The individual's residential address.
            """
            created: str
            """
            Time at which the object was created. Represented as a RFC 3339 date & time UTC value in millisecond precision, for example: 2022-09-18T13:22:18.123Z.
            """
            date_of_birth: Optional[DateOfBirth]
            """
            The individual's date of birth.
            """
            documents: Optional[Documents]
            """
            Documents that may be submitted to satisfy various informational requests.
            """
            email: Optional[str]
            """
            The individual's email address. You can only set this field when the Account is configured as a `merchant` or `recipient`. Use `contact_email` as the primary contact email for this Account.
            """
            given_name: Optional[str]
            """
            The individual's first name.
            """
            id: str
            """
            Unique identifier for the object.
            """
            id_numbers: Optional[List[IdNumber]]
            """
            The identification numbers (e.g., SSN) associated with the individual.
            """
            legal_gender: Optional[Union[Literal["female", "male"], str]]
            """
            The individual's gender (International regulations require either "male" or "female").
            """
            metadata: Optional[UntypedStripeObject[str]]
            """
            Set of key-value pairs that you can attach to an object. This can be useful for storing additional information about the object in a structured format.
            """
            nationalities: Optional[List[str]]
            """
            The countries where the individual is a national. Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
            """
            object: str
            """
            String representing the object's type. Objects of the same type share the same value.
            """
            phone: Optional[str]
            """
            The individual's phone number.
            """
            political_exposure: Optional[
                Union[Literal["existing", "none"], str]
            ]
            """
            Indicates if the individual or any of their representatives, family members, or other closely related persons, declares that they hold or have held an important public job or function, in any jurisdiction.
            """
            relationship: Optional[Relationship]
            """
            The relationship that this individual has with the Account's identity.
            """
            script_addresses: Optional[ScriptAddresses]
            """
            The script addresses (e.g., non-Latin characters) associated with the individual.
            """
            script_names: Optional[ScriptNames]
            """
            The script names (e.g. non-Latin characters) associated with the individual.
            """
            surname: Optional[str]
            """
            The individual's last name.
            """
            updated: str
            """
            Time at which the object was last updated.
            """
            _inner_class_types = {
                "additional_addresses": AdditionalAddress,
                "additional_names": AdditionalName,
                "additional_terms_of_service": AdditionalTermsOfService,
                "address": Address,
                "date_of_birth": DateOfBirth,
                "documents": Documents,
                "id_numbers": IdNumber,
                "relationship": Relationship,
                "script_addresses": ScriptAddresses,
                "script_names": ScriptNames,
            }

        attestations: Optional[Attestations]
        """
        Attestations from the identity's key people, e.g. owners, executives, directors, representatives.
        """
        business_details: Optional[BusinessDetails]
        """
        Information about the company or business.
        """
        country: Optional[str]
        """
        The country in which the account holder resides, or in which the business is legally established. This should be an [ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) country code.
        """
        entity_type: Optional[
            Union[
                Literal[
                    "company", "government_entity", "individual", "non_profit"
                ],
                str,
            ]
        ]
        """
        The entity type represented by the Account. Ensure this field is accurate before adding configurations that rely on identity information, as it determines which identity fields apply and how the Account is validated.
        """
        individual: Optional[Individual]
        """
        Information about the individual represented by the Account. This property is `null` unless `entity_type` is set to `individual`.
        """
        _inner_class_types = {
            "attestations": Attestations,
            "business_details": BusinessDetails,
            "individual": Individual,
        }

    class Rejection(StripeObject):
        class PlatformRejection(StripeObject):
            reason: Union[
                Literal[
                    "credit",
                    "fraud",
                    "fraud_no_intent_to_fulfill",
                    "fraud_other",
                    "fraud_payment_method_casher",
                    "fraud_payment_method_tester",
                    "other",
                    "terms_of_service",
                ],
                str,
            ]
            """
            The reason the platform rejected the Account.
            """

        platform_rejection: Optional[PlatformRejection]
        """
        Details about the platform's rejection of the Account. Null if the platform hasn't rejected the Account.
        """
        _inner_class_types = {"platform_rejection": PlatformRejection}

    class Requirements(StripeObject):
        class Alternative(StripeObject):
            class Option(StripeObject):
                class Entry(StripeObject):
                    class Error(StripeObject):
                        code: Union[
                            Literal[
                                "invalid_address_city_state_postal_code",
                                "invalid_address_cmra_address",
                                "invalid_address_crypto_regulated_state",
                                "invalid_address_highway_contract_box",
                                "invalid_address_private_mailbox",
                                "invalid_address_registered_agent_address",
                                "invalid_business_profile_name",
                                "invalid_business_profile_name_denylisted",
                                "invalid_company_name_denylisted",
                                "invalid_dob_age_over_maximum",
                                "invalid_dob_age_under_18",
                                "invalid_dob_age_under_minimum",
                                "invalid_product_description_length",
                                "invalid_product_description_url_match",
                                "invalid_representative_country",
                                "invalid_statement_descriptor_business_mismatch",
                                "invalid_statement_descriptor_denylisted",
                                "invalid_statement_descriptor_length",
                                "invalid_statement_descriptor_prefix_denylisted",
                                "invalid_statement_descriptor_prefix_mismatch",
                                "invalid_street_address",
                                "invalid_tax_id",
                                "invalid_tax_id_format",
                                "invalid_tos_acceptance",
                                "invalid_url_denylisted",
                                "invalid_url_format",
                                "invalid_url_website_business_information_mismatch",
                                "invalid_url_website_empty",
                                "invalid_url_website_inaccessible",
                                "invalid_url_website_inaccessible_geoblocked",
                                "invalid_url_website_inaccessible_password_protected",
                                "invalid_url_website_incomplete",
                                "invalid_url_website_incomplete_cancellation_policy",
                                "invalid_url_website_incomplete_customer_service_details",
                                "invalid_url_website_incomplete_legal_restrictions",
                                "invalid_url_website_incomplete_refund_policy",
                                "invalid_url_website_incomplete_return_policy",
                                "invalid_url_website_incomplete_terms_and_conditions",
                                "invalid_url_website_incomplete_under_construction",
                                "invalid_url_website_other",
                                "invalid_url_web_presence_detected",
                                "invalid_value_other",
                                "unresolvable_ip_address",
                                "unresolvable_postal_code",
                                "verification_data_not_found",
                                "verification_directors_mismatch",
                                "verification_document_address_mismatch",
                                "verification_document_address_missing",
                                "verification_document_corrupt",
                                "verification_document_country_not_supported",
                                "verification_document_directors_mismatch",
                                "verification_document_dob_mismatch",
                                "verification_document_duplicate_type",
                                "verification_document_expired",
                                "verification_document_failed_copy",
                                "verification_document_failed_greyscale",
                                "verification_document_failed_other",
                                "verification_document_failed_test_mode",
                                "verification_document_fraudulent",
                                "verification_document_id_number_mismatch",
                                "verification_document_id_number_missing",
                                "verification_document_incomplete",
                                "verification_document_invalid",
                                "verification_document_issue_or_expiry_date_missing",
                                "verification_document_manipulated",
                                "verification_document_missing_back",
                                "verification_document_missing_front",
                                "verification_document_name_mismatch",
                                "verification_document_name_missing",
                                "verification_document_nationality_mismatch",
                                "verification_document_not_readable",
                                "verification_document_not_signed",
                                "verification_document_not_uploaded",
                                "verification_document_photo_mismatch",
                                "verification_document_too_large",
                                "verification_document_type_not_supported",
                                "verification_extraneous_directors",
                                "verification_failed_address_match",
                                "verification_failed_business_iec_number",
                                "verification_failed_document_match",
                                "verification_failed_id_number_match",
                                "verification_failed_keyed_identity",
                                "verification_failed_keyed_match",
                                "verification_failed_name_match",
                                "verification_failed_other",
                                "verification_failed_representative_authority",
                                "verification_failed_residential_address",
                                "verification_failed_tax_id_match",
                                "verification_failed_tax_id_not_issued",
                                "verification_missing_directors",
                                "verification_missing_executives",
                                "verification_missing_owners",
                                "verification_relationships_not_found",
                                "verification_requires_additional_memorandum_of_associations",
                                "verification_requires_additional_proof_of_registration",
                                "verification_selfie_document_missing_photo",
                                "verification_selfie_face_mismatch",
                                "verification_selfie_manipulated",
                                "verification_selfie_unverified_other",
                                "verification_supportability",
                                "verification_token_stale",
                            ],
                            str,
                        ]
                        """
                        Machine-readable code describing the error.
                        """
                        description: str
                        """
                        Human-readable description of the error.
                        """

                    class Reference(StripeObject):
                        inquiry: Optional[str]
                        """
                        If `inquiry` is the type, the inquiry token.
                        """
                        resource: Optional[str]
                        """
                        If the type is an API resource, such as `person` or `payment_method`, the ID of that resource.
                        """
                        type: Union[
                            Literal["inquiry", "payment_method", "person"], str
                        ]
                        """
                        The type of the reference. If the type is "inquiry", the inquiry token can be found in the "inquiry" field.
                        Otherwise the type is an API resource, the token for which can be found in the "resource" field.
                        """

                    awaiting_action_from: Literal["stripe", "user"]
                    """
                    Indicates whether the user or Stripe is currently responsible for taking action on the requirement. Value can be `user` or `stripe`.
                    """
                    description: str
                    """
                    Machine-readable string describing the requirement.
                    """
                    errors: List[Error]
                    """
                    Descriptions of why the requirement must be collected, or why the collected information isn't satisfactory to Stripe.
                    """
                    reference: Optional[Reference]
                    """
                    A reference to the location of the requirement.
                    """
                    _inner_class_types = {
                        "errors": Error,
                        "reference": Reference,
                    }

                entries: List[Entry]
                """
                The requirements that must all be provided to satisfy this option.
                """
                _inner_class_types = {"entries": Entry}

            class OriginalEntry(StripeObject):
                class Reference(StripeObject):
                    inquiry: Optional[str]
                    """
                    If `inquiry` is the type, the inquiry token.
                    """
                    resource: Optional[str]
                    """
                    If the type is an API resource, such as `person` or `payment_method`, the ID of that resource.
                    """
                    type: Union[
                        Literal["inquiry", "payment_method", "person"], str
                    ]
                    """
                    The type of the reference. If the type is "inquiry", the inquiry token can be found in the "inquiry" field.
                    Otherwise the type is an API resource, the token for which can be found in the "resource" field.
                    """

                description: str
                """
                Machine-readable string describing the requirement.
                """
                reference: Optional[Reference]
                """
                A reference to the location of the requirement.
                """
                _inner_class_types = {"reference": Reference}

            options: List[Option]
            """
            The alternative sets of requirements that can be provided. Providing every entry in any one of these options resolves all of the requirements in `original_entries`.
            """
            original_entries: List[OriginalEntry]
            """
            The requirements that can be satisfied either directly, or by providing every entry in any one of `options`.
            """
            _inner_class_types = {
                "options": Option,
                "original_entries": OriginalEntry,
            }

        class Entry(StripeObject):
            class Error(StripeObject):
                code: Union[
                    Literal[
                        "invalid_address_city_state_postal_code",
                        "invalid_address_cmra_address",
                        "invalid_address_crypto_regulated_state",
                        "invalid_address_highway_contract_box",
                        "invalid_address_private_mailbox",
                        "invalid_address_registered_agent_address",
                        "invalid_business_profile_name",
                        "invalid_business_profile_name_denylisted",
                        "invalid_company_name_denylisted",
                        "invalid_dob_age_over_maximum",
                        "invalid_dob_age_under_18",
                        "invalid_dob_age_under_minimum",
                        "invalid_product_description_length",
                        "invalid_product_description_url_match",
                        "invalid_representative_country",
                        "invalid_statement_descriptor_business_mismatch",
                        "invalid_statement_descriptor_denylisted",
                        "invalid_statement_descriptor_length",
                        "invalid_statement_descriptor_prefix_denylisted",
                        "invalid_statement_descriptor_prefix_mismatch",
                        "invalid_street_address",
                        "invalid_tax_id",
                        "invalid_tax_id_format",
                        "invalid_tos_acceptance",
                        "invalid_url_denylisted",
                        "invalid_url_format",
                        "invalid_url_website_business_information_mismatch",
                        "invalid_url_website_empty",
                        "invalid_url_website_inaccessible",
                        "invalid_url_website_inaccessible_geoblocked",
                        "invalid_url_website_inaccessible_password_protected",
                        "invalid_url_website_incomplete",
                        "invalid_url_website_incomplete_cancellation_policy",
                        "invalid_url_website_incomplete_customer_service_details",
                        "invalid_url_website_incomplete_legal_restrictions",
                        "invalid_url_website_incomplete_refund_policy",
                        "invalid_url_website_incomplete_return_policy",
                        "invalid_url_website_incomplete_terms_and_conditions",
                        "invalid_url_website_incomplete_under_construction",
                        "invalid_url_website_other",
                        "invalid_url_web_presence_detected",
                        "invalid_value_other",
                        "unresolvable_ip_address",
                        "unresolvable_postal_code",
                        "verification_data_not_found",
                        "verification_directors_mismatch",
                        "verification_document_address_mismatch",
                        "verification_document_address_missing",
                        "verification_document_corrupt",
                        "verification_document_country_not_supported",
                        "verification_document_directors_mismatch",
                        "verification_document_dob_mismatch",
                        "verification_document_duplicate_type",
                        "verification_document_expired",
                        "verification_document_failed_copy",
                        "verification_document_failed_greyscale",
                        "verification_document_failed_other",
                        "verification_document_failed_test_mode",
                        "verification_document_fraudulent",
                        "verification_document_id_number_mismatch",
                        "verification_document_id_number_missing",
                        "verification_document_incomplete",
                        "verification_document_invalid",
                        "verification_document_issue_or_expiry_date_missing",
                        "verification_document_manipulated",
                        "verification_document_missing_back",
                        "verification_document_missing_front",
                        "verification_document_name_mismatch",
                        "verification_document_name_missing",
                        "verification_document_nationality_mismatch",
                        "verification_document_not_readable",
                        "verification_document_not_signed",
                        "verification_document_not_uploaded",
                        "verification_document_photo_mismatch",
                        "verification_document_too_large",
                        "verification_document_type_not_supported",
                        "verification_extraneous_directors",
                        "verification_failed_address_match",
                        "verification_failed_business_iec_number",
                        "verification_failed_document_match",
                        "verification_failed_id_number_match",
                        "verification_failed_keyed_identity",
                        "verification_failed_keyed_match",
                        "verification_failed_name_match",
                        "verification_failed_other",
                        "verification_failed_representative_authority",
                        "verification_failed_residential_address",
                        "verification_failed_tax_id_match",
                        "verification_failed_tax_id_not_issued",
                        "verification_missing_directors",
                        "verification_missing_executives",
                        "verification_missing_owners",
                        "verification_relationships_not_found",
                        "verification_requires_additional_memorandum_of_associations",
                        "verification_requires_additional_proof_of_registration",
                        "verification_selfie_document_missing_photo",
                        "verification_selfie_face_mismatch",
                        "verification_selfie_manipulated",
                        "verification_selfie_unverified_other",
                        "verification_supportability",
                        "verification_token_stale",
                    ],
                    str,
                ]
                """
                Machine-readable code describing the error.
                """
                description: str
                """
                Human-readable description of the error.
                """

            class Impact(StripeObject):
                class RestrictsCapability(StripeObject):
                    class Deadline(StripeObject):
                        status: Literal[
                            "currently_due", "eventually_due", "past_due"
                        ]
                        """
                        The current status of the requirement's impact.
                        """

                    capability: Union[
                        Literal[
                            "ach_debit_payments",
                            "acss_debit_payments",
                            "affirm_payments",
                            "afterpay_clearpay_payments",
                            "alma_payments",
                            "amazon_pay_payments",
                            "automatic_indirect_tax",
                            "au_becs_debit_payments",
                            "bacs_debit_payments",
                            "bancontact_payments",
                            "bank_accounts.ach",
                            "bank_accounts.fedwire",
                            "bank_accounts.fps",
                            "bank_accounts.local",
                            "bank_accounts.rtp",
                            "bank_accounts.sepa",
                            "bank_accounts.sepa_instant",
                            "bank_accounts.swift",
                            "bank_accounts.wire",
                            "billie_payments",
                            "blik_payments",
                            "blik_recurring_payments",
                            "boleto_payments",
                            "business_storage.inbound.eur",
                            "business_storage.inbound.gbp",
                            "business_storage.inbound.usd",
                            "business_storage.outbound.eur",
                            "business_storage.outbound.gbp",
                            "business_storage.outbound.usd",
                            "cards",
                            "card_payments",
                            "cartes_bancaires_payments",
                            "cashapp_payments",
                            "crypto_wallets",
                            "eps_payments",
                            "financial_addresses.bank_accounts",
                            "fpx_payments",
                            "gb_bank_transfer_payments",
                            "grabpay_payments",
                            "holds_currencies.eur",
                            "holds_currencies.gbp",
                            "holds_currencies.usd",
                            "ideal_payments",
                            "inbound_transfers.bank_accounts",
                            "jcb_payments",
                            "jp_bank_transfer_payments",
                            "kakao_pay_payments",
                            "klarna_payments",
                            "konbini_payments",
                            "kr_card_payments",
                            "link_payments",
                            "mb_way_payments",
                            "mobilepay_payments",
                            "multibanco_payments",
                            "mx_bank_transfer_payments",
                            "naver_pay_payments",
                            "nz_bank_account_becs_debit_payments",
                            "outbound_payments.bank_accounts",
                            "outbound_payments.cards",
                            "outbound_payments.financial_accounts",
                            "outbound_transfers.bank_accounts",
                            "outbound_transfers.financial_accounts",
                            "oxxo_payments",
                            "p24_payments",
                            "payco_payments",
                            "paynow_payments",
                            "paypay_payments",
                            "pay_by_bank_payments",
                            "pix_payments",
                            "promptpay_payments",
                            "received_credits.bank_accounts",
                            "received_debits.bank_accounts",
                            "revolut_pay_payments",
                            "samsung_pay_payments",
                            "satispay_payments",
                            "sepa_bank_transfer_payments",
                            "sepa_debit_payments",
                            "stripe_balance.payouts",
                            "stripe_balance.stripe_transfers",
                            "swish_payments",
                            "twint_payments",
                            "us_bank_transfer_payments",
                            "wero_payments",
                            "zip_payments",
                        ],
                        str,
                    ]
                    """
                    The name of the Capability which will be restricted.
                    """
                    configuration: Union[
                        Literal[
                            "customer",
                            "merchant",
                            "money_manager",
                            "recipient",
                            "storer",
                        ],
                        str,
                    ]
                    """
                    The configuration which specifies the Capability which will be restricted.
                    """
                    deadline: Deadline
                    """
                    Details about when in the account lifecycle the requirement must be collected by the avoid the Capability restriction.
                    """
                    _inner_class_types = {"deadline": Deadline}

                restricts_capabilities: Optional[List[RestrictsCapability]]
                """
                The Capabilities that will be restricted if the requirement is not collected and satisfactory to Stripe.
                """
                _inner_class_types = {
                    "restricts_capabilities": RestrictsCapability,
                }

            class MinimumDeadline(StripeObject):
                status: Literal["currently_due", "eventually_due", "past_due"]
                """
                The current status of the requirement's impact.
                """

            class Reference(StripeObject):
                inquiry: Optional[str]
                """
                If `inquiry` is the type, the inquiry token.
                """
                resource: Optional[str]
                """
                If the type is an API resource, such as `person` or `payment_method`, the ID of that resource.
                """
                type: Union[
                    Literal["inquiry", "payment_method", "person"], str
                ]
                """
                The type of the reference. If the type is "inquiry", the inquiry token can be found in the "inquiry" field.
                Otherwise the type is an API resource, the token for which can be found in the "resource" field.
                """

            class RequestedReason(StripeObject):
                code: Literal["routine_onboarding", "routine_verification"]
                """
                Machine-readable description of Stripe's reason for collecting the requirement.
                """

            awaiting_action_from: Literal["stripe", "user"]
            """
            Indicates whether the user or Stripe is currently responsible for taking action on the requirement. Value can be `user` or `stripe`.
            """
            description: str
            """
            Machine-readable string describing the requirement.
            """
            errors: List[Error]
            """
            Descriptions of why the requirement must be collected, or why the collected information isn't satisfactory to Stripe.
            """
            impact: Impact
            """
            A hash describing the impact of not collecting the requirement, or Stripe not being able to verify the collected information.
            """
            minimum_deadline: MinimumDeadline
            """
            The soonest point when the account will be impacted by not providing the requirement.
            """
            reference: Optional[Reference]
            """
            A reference to the location of the requirement.
            """
            requested_reasons: List[RequestedReason]
            """
            A list of reasons why Stripe is collecting the requirement.
            """
            _inner_class_types = {
                "errors": Error,
                "impact": Impact,
                "minimum_deadline": MinimumDeadline,
                "reference": Reference,
                "requested_reasons": RequestedReason,
            }

        class Summary(StripeObject):
            class MinimumDeadline(StripeObject):
                status: Literal["currently_due", "eventually_due", "past_due"]
                """
                The current strictest status of all requirements on the Account.
                """
                time: Optional[str]
                """
                The soonest RFC3339 date & time UTC value a requirement can impact the Account.
                """

            minimum_deadline: Optional[MinimumDeadline]
            """
            The soonest deadline across the Account's requirements: `status` is the strictest current status of all requirements, and `time` is the soonest time a requirement can impact the Account.
            """
            _inner_class_types = {"minimum_deadline": MinimumDeadline}

        alternatives: Optional[List[Alternative]]
        """
        A list of alternative sets of requirements that can be provided in lieu of requirements in `entries`.
        """
        entries: Optional[List[Entry]]
        """
        A list of requirements for the Account.
        """
        summary: Optional[Summary]
        """
        An object containing an overview of requirements for the Account.
        """
        _inner_class_types = {
            "alternatives": Alternative,
            "entries": Entry,
            "summary": Summary,
        }

    applied_configurations: List[
        Literal["customer", "merchant", "recipient", "money_manager"]
    ]
    """
    The configurations that have been applied to this account.
    """
    closed: Optional[bool]
    """
    Indicates whether the account has been closed.
    """
    configuration: Optional[Configuration]
    """
    An Account represents a company, individual, or other entity that a user interacts with. Accounts store identity information and one or more configurations that enable product-specific capabilities. You can assign configurations at creation or add them later.
    """
    contact_email: Optional[str]
    """
    The primary contact email address for the Account.
    """
    contact_phone: Optional[str]
    """
    The default contact phone for the Account.
    """
    created: str
    """
    Time at which the object was created. Represented as a RFC 3339 date & time UTC value in millisecond precision, for example: 2022-09-18T13:22:18.123Z.
    """
    dashboard: Optional[Literal["express", "full", "none"]]
    """
    Specifies the account's Stripe-hosted Dashboard access. Available values depend on the configurations enabled for the account. Learn more about [configuring Dashboard access](https://docs.stripe.com/connect/accounts-v2/connected-account-configuration#set-dashboard-access).
    """
    defaults: Optional[Defaults]
    """
    Default values for settings shared across Account configurations.
    """
    display_name: Optional[str]
    """
    A descriptive name for the Account. This name will be surfaced in the Stripe Dashboard and on any invoices sent to the Account.
    """
    future_requirements: Optional[FutureRequirements]
    """
    Information about the future requirements for the Account that will eventually come into effect, including what information needs to be collected, and by when.
    """
    id: str
    """
    Unique identifier for the Account.
    """
    identity: Optional[Identity]
    """
    Information about the company, individual, and business represented by the Account.
    """
    livemode: bool
    """
    Has the value `true` if the object exists in live mode or the value `false` if the object exists in test mode.
    """
    metadata: Optional[UntypedStripeObject[str]]
    """
    Set of key-value pairs that you can attach to an object. This can be useful for storing additional information about the object in a structured format.
    """
    object: Literal["v2.core.account"]
    """
    String representing the object's type. Objects of the same type share the same value of the object field.
    """
    rejection: Optional[Rejection]
    """
    Information about the rejection of the Account. Null if the platform has not rejected the Account.
    """
    requirements: Optional[Requirements]
    """
    Information about the active requirements for the Account, including what information needs to be collected, and by when.
    """
    _inner_class_types = {
        "configuration": Configuration,
        "defaults": Defaults,
        "future_requirements": FutureRequirements,
        "identity": Identity,
        "rejection": Rejection,
        "requirements": Requirements,
    }

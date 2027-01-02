# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._createable_api_resource import CreateableAPIResource
from stripe._list_object import ListObject
from stripe._listable_api_resource import ListableAPIResource
from stripe._stripe_object import StripeObject, UntypedStripeObject
from stripe._updateable_api_resource import UpdateableAPIResource
from stripe._util import class_method_variant, sanitize_id
from typing import ClassVar, List, Optional, Union, cast, overload
from typing_extensions import Literal, Unpack, TYPE_CHECKING

if TYPE_CHECKING:
    from stripe.params._invoice_rendering_template_archive_params import (
        InvoiceRenderingTemplateArchiveParams,
    )
    from stripe.params._invoice_rendering_template_create_params import (
        InvoiceRenderingTemplateCreateParams,
    )
    from stripe.params._invoice_rendering_template_list_params import (
        InvoiceRenderingTemplateListParams,
    )
    from stripe.params._invoice_rendering_template_modify_params import (
        InvoiceRenderingTemplateModifyParams,
    )
    from stripe.params._invoice_rendering_template_retrieve_params import (
        InvoiceRenderingTemplateRetrieveParams,
    )
    from stripe.params._invoice_rendering_template_unarchive_params import (
        InvoiceRenderingTemplateUnarchiveParams,
    )


class InvoiceRenderingTemplate(
    CreateableAPIResource["InvoiceRenderingTemplate"],
    ListableAPIResource["InvoiceRenderingTemplate"],
    UpdateableAPIResource["InvoiceRenderingTemplate"],
):
    """
    Invoice Rendering Templates are used to configure how invoices are rendered on surfaces like the PDF. Invoice Rendering Templates
    can be created from within the Dashboard, and they can be used over the API when creating invoices.
    """

    OBJECT_NAME: ClassVar[Literal["invoice_rendering_template"]] = (
        "invoice_rendering_template"
    )

    class LineItemPolicy(StripeObject):
        display: Optional[str]
        """
        A CEL expression that takes in a line item and returns a string indicating whether the line item should be 'hidden_if_zero' or 'visible'.
         If 'hidden_if_zero', the line item will be hidden if the line item's amount is zero on the invoice.
         If 'visible', the line item will be shown regardless of the line item's amount.
        """

    class RenderingSettings(StripeObject):
        class InvoicePdf(StripeObject):
            class Block(StripeObject):
                class CustomHtmlCel(StripeObject):
                    code_snippet: Optional[str]
                    """
                    The inline CEL expression for this block. Present only when `type` is `code_snippet`.
                    """
                    file: Optional[str]
                    """
                    ID of the File that contains the CEL expression for this block. Present only when `type` is `file`.
                    """
                    type: Union[Literal["code_snippet", "file"], str]
                    """
                    Where the CEL expression for this block comes from.
                    """

                class CustomPlainText(StripeObject):
                    plain_text: str
                    """
                    Literal text to render, preserving whitespace and newlines.
                    """

                class CustomPlainTextCel(StripeObject):
                    cel_expression: str
                    """
                    A CEL expression that returns text using the invoice context.
                    """

                custom_html_cel: Optional[CustomHtmlCel]
                custom_plain_text: Optional[CustomPlainText]
                custom_plain_text_cel: Optional[CustomPlainTextCel]
                key: str
                """
                The key of this block in the template.
                """
                type: Union[
                    Literal[
                        "custom_html_cel",
                        "custom_plain_text",
                        "custom_plain_text_cel",
                        "footer_content",
                        "invoice_details",
                        "line_items",
                        "parties",
                        "payment_remittance_instructions",
                        "qr_code",
                        "status_and_memo",
                        "tax_footnotes",
                        "title_and_logo",
                    ],
                    str,
                ]
                """
                The type of content block
                """
                _inner_class_types = {
                    "custom_html_cel": CustomHtmlCel,
                    "custom_plain_text": CustomPlainText,
                    "custom_plain_text_cel": CustomPlainTextCel,
                }

            blocks: List[Block]
            """
            The ordered invoice PDF blocks.
            """
            _inner_class_types = {"blocks": Block}

        class LineItems(StripeObject):
            class Column(StripeObject):
                class CustomPlainTextCel(StripeObject):
                    cel_expression: str
                    """
                    The merchant's CEL expression for this column.
                    """

                custom_plain_text_cel: Optional[CustomPlainTextCel]
                key: str
                """
                The stable key of this column within the template.
                """
                label: Optional[str]
                """
                The merchant's column heading. Null uses the standard heading in the invoice's language.
                """
                type: Union[
                    Literal[
                        "amount",
                        "custom_plain_text_cel",
                        "description",
                        "quantity",
                        "tax",
                        "unit_price",
                    ],
                    str,
                ]
                """
                The type of column.
                """
                visibility: Union[Literal["auto", "hidden", "visible"], str]
                """
                The column visibility mode. Tax defaults to auto, following invoice tax-display rules. Merchants can override it with visible or hidden; other columns use visible or hidden.
                """
                _inner_class_types = {
                    "custom_plain_text_cel": CustomPlainTextCel,
                }

            class SummaryItem(StripeObject):
                display_items: Optional[str]
                """
                Either `all` or `none`. For all summary items created from this policy, if `all`, every line item will be shown under the summary item header. If `none`, the line items will be hidden and only the summary item header will be shown.
                """
                filter: Optional[str]
                """
                A CEL expression that takes in a line item and returns a boolean indicating whether the line item should be considered when grouping.
                """
                group_by: Optional[str]
                """
                A CEL expression that takes in a line item and returns a string. Line items with the same string results are put in the same summary items. The string result will become the description of the summary item.
                """

            columns: Optional[List[Column]]
            """
            The ordered line item columns. Null uses the default columns.
            """
            hidden_if_zero: Optional[str]
            """
            The saved boolean CEL expression for hiding zero-amount lines. Null when unset.
            """
            summary_items: Optional[List[SummaryItem]]
            """
            The saved summary policies, applied in order. Null when unset.
            """
            _inner_class_types = {
                "columns": Column,
                "summary_items": SummaryItem,
            }

        invoice_pdf: InvoicePdf
        line_items: Optional[LineItems]
        """
        Rendering settings for invoice line items.
        """
        _inner_class_types = {
            "invoice_pdf": InvoicePdf,
            "line_items": LineItems,
        }

    class SummaryItemPolicy(StripeObject):
        display_items: Optional[str]
        """
        Either `all` or `none`. For all summary items created from this policy, if `all`, every line item will be shown under the summary item header. If `none`, the line items will be hidden and only the summary item header will be shown.
        """
        filter: Optional[str]
        """
        A CEL expression that takes in a line item and returns a boolean indicating whether the line item should be considered when grouping.
        """
        group_by: Optional[str]
        """
        A CEL expression that takes in a line item and returns a string. Line items with the same string results are put in the same summary items. The string result will become the description of the summary item.
        """

    created: int
    """
    Time at which the object was created. Measured in seconds since the Unix epoch.
    """
    id: str
    """
    Unique identifier for the object.
    """
    line_item_policy: Optional[LineItemPolicy]
    """
    Deprecated: use rendering_settings.line_items.hidden_if_zero. The policy that controls how individual line items are rendered
    """
    livemode: bool
    """
    If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.
    """
    metadata: Optional[UntypedStripeObject[str]]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an object. This can be useful for storing additional information about the object in a structured format.
    """
    nickname: Optional[str]
    """
    A brief description of the template, hidden from customers
    """
    object: Literal["invoice_rendering_template"]
    """
    String representing the object's type. Objects of the same type share the same value.
    """
    rendering_settings: Optional[RenderingSettings]
    status: Union[Literal["active", "archived"], str]
    """
    The status of the template, one of `active` or `archived`.
    """
    summary_item_policies: Optional[List[SummaryItemPolicy]]
    """
    Deprecated: use rendering_settings.line_items.summary_items. The policies that control how line items are grouped into summary items
    """
    version: int
    """
    Version of this template; version increases by one when an update on the template changes any field that controls invoice rendering
    """

    @classmethod
    def _cls_archive(
        cls,
        template: str,
        /,
        **params: Unpack["InvoiceRenderingTemplateArchiveParams"],
    ) -> "InvoiceRenderingTemplate":
        """
        Updates the status of an invoice rendering template to ‘archived' so no new Stripe objects (customers, invoices, etc.) can reference it. The template can also no longer be updated. However, if the template is already set on a Stripe object, it will continue to be applied on invoices generated by it.
        """
        return cast(
            "InvoiceRenderingTemplate",
            cls._static_request(
                "post",
                "/v1/invoice_rendering_templates/{template}/archive".format(
                    template=sanitize_id(template)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def archive(
        template: str,
        /,
        **params: Unpack["InvoiceRenderingTemplateArchiveParams"],
    ) -> "InvoiceRenderingTemplate":
        """
        Updates the status of an invoice rendering template to ‘archived' so no new Stripe objects (customers, invoices, etc.) can reference it. The template can also no longer be updated. However, if the template is already set on a Stripe object, it will continue to be applied on invoices generated by it.
        """
        ...

    @overload
    def archive(
        self, **params: Unpack["InvoiceRenderingTemplateArchiveParams"]
    ) -> "InvoiceRenderingTemplate":
        """
        Updates the status of an invoice rendering template to ‘archived' so no new Stripe objects (customers, invoices, etc.) can reference it. The template can also no longer be updated. However, if the template is already set on a Stripe object, it will continue to be applied on invoices generated by it.
        """
        ...

    @class_method_variant("_cls_archive")
    def archive(
        self, **params: Unpack["InvoiceRenderingTemplateArchiveParams"]
    ) -> "InvoiceRenderingTemplate":
        """
        Updates the status of an invoice rendering template to ‘archived' so no new Stripe objects (customers, invoices, etc.) can reference it. The template can also no longer be updated. However, if the template is already set on a Stripe object, it will continue to be applied on invoices generated by it.
        """
        return cast(
            "InvoiceRenderingTemplate",
            self._request(
                "post",
                "/v1/invoice_rendering_templates/{template}/archive".format(
                    template=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_archive_async(
        cls,
        template: str,
        /,
        **params: Unpack["InvoiceRenderingTemplateArchiveParams"],
    ) -> "InvoiceRenderingTemplate":
        """
        Updates the status of an invoice rendering template to ‘archived' so no new Stripe objects (customers, invoices, etc.) can reference it. The template can also no longer be updated. However, if the template is already set on a Stripe object, it will continue to be applied on invoices generated by it.
        """
        return cast(
            "InvoiceRenderingTemplate",
            await cls._static_request_async(
                "post",
                "/v1/invoice_rendering_templates/{template}/archive".format(
                    template=sanitize_id(template)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def archive_async(
        template: str,
        /,
        **params: Unpack["InvoiceRenderingTemplateArchiveParams"],
    ) -> "InvoiceRenderingTemplate":
        """
        Updates the status of an invoice rendering template to ‘archived' so no new Stripe objects (customers, invoices, etc.) can reference it. The template can also no longer be updated. However, if the template is already set on a Stripe object, it will continue to be applied on invoices generated by it.
        """
        ...

    @overload
    async def archive_async(
        self, **params: Unpack["InvoiceRenderingTemplateArchiveParams"]
    ) -> "InvoiceRenderingTemplate":
        """
        Updates the status of an invoice rendering template to ‘archived' so no new Stripe objects (customers, invoices, etc.) can reference it. The template can also no longer be updated. However, if the template is already set on a Stripe object, it will continue to be applied on invoices generated by it.
        """
        ...

    @class_method_variant("_cls_archive_async")
    async def archive_async(
        self, **params: Unpack["InvoiceRenderingTemplateArchiveParams"]
    ) -> "InvoiceRenderingTemplate":
        """
        Updates the status of an invoice rendering template to ‘archived' so no new Stripe objects (customers, invoices, etc.) can reference it. The template can also no longer be updated. However, if the template is already set on a Stripe object, it will continue to be applied on invoices generated by it.
        """
        return cast(
            "InvoiceRenderingTemplate",
            await self._request_async(
                "post",
                "/v1/invoice_rendering_templates/{template}/archive".format(
                    template=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def create(
        cls, **params: Unpack["InvoiceRenderingTemplateCreateParams"]
    ) -> "InvoiceRenderingTemplate":
        """
        Creates an invoice rendering template.
        """
        return cast(
            "InvoiceRenderingTemplate",
            cls._static_request(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    @classmethod
    async def create_async(
        cls, **params: Unpack["InvoiceRenderingTemplateCreateParams"]
    ) -> "InvoiceRenderingTemplate":
        """
        Creates an invoice rendering template.
        """
        return cast(
            "InvoiceRenderingTemplate",
            await cls._static_request_async(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    @classmethod
    def list(
        cls, **params: Unpack["InvoiceRenderingTemplateListParams"]
    ) -> ListObject["InvoiceRenderingTemplate"]:
        """
        List all templates, ordered by creation date, with the most recently created template appearing first.
        """
        result = cls._static_request(
            "get",
            cls.class_url(),
            params=params,
        )
        if not isinstance(result, ListObject):
            raise TypeError(
                "Expected list object from API, got %s"
                % (type(result).__name__)
            )

        return result

    @classmethod
    async def list_async(
        cls, **params: Unpack["InvoiceRenderingTemplateListParams"]
    ) -> ListObject["InvoiceRenderingTemplate"]:
        """
        List all templates, ordered by creation date, with the most recently created template appearing first.
        """
        result = await cls._static_request_async(
            "get",
            cls.class_url(),
            params=params,
        )
        if not isinstance(result, ListObject):
            raise TypeError(
                "Expected list object from API, got %s"
                % (type(result).__name__)
            )

        return result

    @classmethod
    def modify(
        cls,
        id: str,
        /,
        **params: Unpack["InvoiceRenderingTemplateModifyParams"],
    ) -> "InvoiceRenderingTemplate":
        """
        Updates an existing invoice rendering template.
        """
        url = "%s/%s" % (cls.class_url(), sanitize_id(id))
        return cast(
            "InvoiceRenderingTemplate",
            cls._static_request(
                "post",
                url,
                params=params,
            ),
        )

    @classmethod
    async def modify_async(
        cls,
        id: str,
        /,
        **params: Unpack["InvoiceRenderingTemplateModifyParams"],
    ) -> "InvoiceRenderingTemplate":
        """
        Updates an existing invoice rendering template.
        """
        url = "%s/%s" % (cls.class_url(), sanitize_id(id))
        return cast(
            "InvoiceRenderingTemplate",
            await cls._static_request_async(
                "post",
                url,
                params=params,
            ),
        )

    @classmethod
    def retrieve(
        cls,
        id: str,
        **params: Unpack["InvoiceRenderingTemplateRetrieveParams"],
    ) -> "InvoiceRenderingTemplate":
        """
        Retrieves an invoice rendering template with the given ID. It by default returns the latest version of the template. Optionally, specify a version to see previous versions.
        """
        instance = cls(id, **params)
        instance.refresh()
        return instance

    @classmethod
    async def retrieve_async(
        cls,
        id: str,
        **params: Unpack["InvoiceRenderingTemplateRetrieveParams"],
    ) -> "InvoiceRenderingTemplate":
        """
        Retrieves an invoice rendering template with the given ID. It by default returns the latest version of the template. Optionally, specify a version to see previous versions.
        """
        instance = cls(id, **params)
        await instance.refresh_async()
        return instance

    @classmethod
    def _cls_unarchive(
        cls,
        template: str,
        /,
        **params: Unpack["InvoiceRenderingTemplateUnarchiveParams"],
    ) -> "InvoiceRenderingTemplate":
        """
        Unarchive an invoice rendering template so it can be used on new Stripe objects again.
        """
        return cast(
            "InvoiceRenderingTemplate",
            cls._static_request(
                "post",
                "/v1/invoice_rendering_templates/{template}/unarchive".format(
                    template=sanitize_id(template)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def unarchive(
        template: str,
        /,
        **params: Unpack["InvoiceRenderingTemplateUnarchiveParams"],
    ) -> "InvoiceRenderingTemplate":
        """
        Unarchive an invoice rendering template so it can be used on new Stripe objects again.
        """
        ...

    @overload
    def unarchive(
        self, **params: Unpack["InvoiceRenderingTemplateUnarchiveParams"]
    ) -> "InvoiceRenderingTemplate":
        """
        Unarchive an invoice rendering template so it can be used on new Stripe objects again.
        """
        ...

    @class_method_variant("_cls_unarchive")
    def unarchive(
        self, **params: Unpack["InvoiceRenderingTemplateUnarchiveParams"]
    ) -> "InvoiceRenderingTemplate":
        """
        Unarchive an invoice rendering template so it can be used on new Stripe objects again.
        """
        return cast(
            "InvoiceRenderingTemplate",
            self._request(
                "post",
                "/v1/invoice_rendering_templates/{template}/unarchive".format(
                    template=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_unarchive_async(
        cls,
        template: str,
        /,
        **params: Unpack["InvoiceRenderingTemplateUnarchiveParams"],
    ) -> "InvoiceRenderingTemplate":
        """
        Unarchive an invoice rendering template so it can be used on new Stripe objects again.
        """
        return cast(
            "InvoiceRenderingTemplate",
            await cls._static_request_async(
                "post",
                "/v1/invoice_rendering_templates/{template}/unarchive".format(
                    template=sanitize_id(template)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def unarchive_async(
        template: str,
        /,
        **params: Unpack["InvoiceRenderingTemplateUnarchiveParams"],
    ) -> "InvoiceRenderingTemplate":
        """
        Unarchive an invoice rendering template so it can be used on new Stripe objects again.
        """
        ...

    @overload
    async def unarchive_async(
        self, **params: Unpack["InvoiceRenderingTemplateUnarchiveParams"]
    ) -> "InvoiceRenderingTemplate":
        """
        Unarchive an invoice rendering template so it can be used on new Stripe objects again.
        """
        ...

    @class_method_variant("_cls_unarchive_async")
    async def unarchive_async(
        self, **params: Unpack["InvoiceRenderingTemplateUnarchiveParams"]
    ) -> "InvoiceRenderingTemplate":
        """
        Unarchive an invoice rendering template so it can be used on new Stripe objects again.
        """
        return cast(
            "InvoiceRenderingTemplate",
            await self._request_async(
                "post",
                "/v1/invoice_rendering_templates/{template}/unarchive".format(
                    template=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    _inner_class_types = {
        "line_item_policy": LineItemPolicy,
        "rendering_settings": RenderingSettings,
        "summary_item_policies": SummaryItemPolicy,
    }

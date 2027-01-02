# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._request_options import RequestOptions
from stripe._stripe_object import UntypedStripeObject
from typing import Dict, List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class InvoiceRenderingTemplateCreateParams(RequestOptions):
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """
    line_item_policy: NotRequired[
        "InvoiceRenderingTemplateCreateParamsLineItemPolicy"
    ]
    """
    Deprecated: use rendering_settings.line_items.hidden_if_zero. Controls how individual line items are displayed on the invoice, visible to customers.
    """
    metadata: NotRequired["Dict[str, str]|UntypedStripeObject[str]"]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an object. This can be useful for storing additional information about the object in a structured format.
    """
    nickname: NotRequired[str]
    """
    Nickname for the template that is hidden from customers
    """
    rendering_settings: NotRequired[
        "InvoiceRenderingTemplateCreateParamsRenderingSettings"
    ]
    """
    Rendering settings for invoices using this template.
    """
    summary_item_policies: NotRequired[
        List["InvoiceRenderingTemplateCreateParamsSummaryItemPolicy"]
    ]
    """
    Deprecated: use rendering_settings.line_items.summary_items. Controls the grouping of line items into summary items which are displayed on the invoice, visible to customers. The policies are applied in order - only ungrouped line items from the previous policy are considered by the following policies.
    """


class InvoiceRenderingTemplateCreateParamsLineItemPolicy(TypedDict):
    display: NotRequired[str]
    """
    A CEL expression that takes a line item and returns a boolean indicating whether to display it on the invoice.
    """


class InvoiceRenderingTemplateCreateParamsRenderingSettings(TypedDict):
    invoice_pdf: NotRequired[
        "InvoiceRenderingTemplateCreateParamsRenderingSettingsInvoicePdf"
    ]
    """
    Rendering settings for the invoice PDF.
    """
    line_items: NotRequired[
        "InvoiceRenderingTemplateCreateParamsRenderingSettingsLineItems"
    ]
    """
    Rendering settings for invoice line items.
    """


class InvoiceRenderingTemplateCreateParamsRenderingSettingsInvoicePdf(
    TypedDict,
):
    blocks: NotRequired[
        "Literal['']|List[InvoiceRenderingTemplateCreateParamsRenderingSettingsInvoicePdfBlock]"
    ]
    """
    Ordered invoice PDF blocks, at most 20. Include every default type exactly once; custom text blocks may repeat.
    """


class InvoiceRenderingTemplateCreateParamsRenderingSettingsInvoicePdfBlock(
    TypedDict,
):
    custom_html_cel: NotRequired[
        "InvoiceRenderingTemplateCreateParamsRenderingSettingsInvoicePdfBlockCustomHtmlCel"
    ]
    """
    Configuration for a repeatable block whose HTML comes from a CEL expression. Omit this hash on a keyed update to retain the saved expression; supply it to replace the expression.
    """
    custom_plain_text: NotRequired[
        "InvoiceRenderingTemplateCreateParamsRenderingSettingsInvoicePdfBlockCustomPlainText"
    ]
    """
    Configuration for a repeatable literal text block. Omit this hash on a keyed update to retain saved text; supply it to replace the text.
    """
    custom_plain_text_cel: NotRequired[
        "InvoiceRenderingTemplateCreateParamsRenderingSettingsInvoicePdfBlockCustomPlainTextCel"
    ]
    """
    Configuration for a custom CEL text block.
    """
    key: NotRequired[str]
    """
    A unique key within this template's blocks. Generated when omitted.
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
    The type of content block.
    """


class InvoiceRenderingTemplateCreateParamsRenderingSettingsInvoicePdfBlockCustomHtmlCel(
    TypedDict,
):
    code_snippet: NotRequired[str]
    """
    A CEL expression that returns an HTML string, at most 5,000 characters. Required when `type` is `code_snippet`; rejected otherwise.
    """
    file: NotRequired[str]
    """
    ID of a File containing one CEL expression that returns an HTML string, as UTF-8 text. Required when `type` is `file`; rejected otherwise.
    """
    type: Union[Literal["code_snippet", "file"], str]
    """
    How the CEL expression is supplied.
    """


class InvoiceRenderingTemplateCreateParamsRenderingSettingsInvoicePdfBlockCustomPlainText(
    TypedDict,
):
    plain_text: str
    """
    Literal text to render, preserving whitespace and newlines. Required, at most 10,000 characters; an empty string renders no text.
    """


class InvoiceRenderingTemplateCreateParamsRenderingSettingsInvoicePdfBlockCustomPlainTextCel(
    TypedDict,
):
    cel_expression: str
    """
    A CEL expression that returns text using the invoice context.
    """


class InvoiceRenderingTemplateCreateParamsRenderingSettingsLineItems(
    TypedDict
):
    columns: NotRequired[
        List[
            "InvoiceRenderingTemplateCreateParamsRenderingSettingsLineItemsColumn"
        ]
    ]
    """
    An ordered list of up to ten columns, including description, quantity, unit_price, tax, and amount exactly once each. Omit for the default table. Empty strings and empty lists are rejected.
    """
    hidden_if_zero: NotRequired[str]
    """
    A boolean CEL expression. Hide a line when its amount is zero and the expression is true. Maximum 1,024 characters.
    """
    summary_items: NotRequired[
        List[
            "InvoiceRenderingTemplateCreateParamsRenderingSettingsLineItemsSummaryItem"
        ]
    ]
    """
    Summary policies applied in order to ungrouped lines. At most ten entries.
    """


class InvoiceRenderingTemplateCreateParamsRenderingSettingsLineItemsColumn(
    TypedDict,
):
    custom_plain_text_cel: NotRequired[
        "InvoiceRenderingTemplateCreateParamsRenderingSettingsLineItemsColumnCustomPlainTextCel"
    ]
    """
    Configuration for a custom column. Rejected for standard columns.
    """
    key: NotRequired[str]
    """
    A unique key within this template's columns. Generated when omitted. Maximum 100 ASCII letters, digits, underscores, or hyphens.
    """
    label: NotRequired[str]
    """
    The column heading. Standard columns use the localized default heading when empty. Omission preserves an existing column's label. Custom columns require a nonempty label.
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
    The standard column to display, or custom_plain_text_cel for a CEL column.
    """
    visibility: NotRequired["Literal['auto', 'hidden', 'visible']|str"]
    """
    Tax defaults to auto, following invoice tax-display rules, and can be overridden with visible or hidden. Other columns default to visible and support visible or hidden. Omission preserves an existing column's visibility.
    """


class InvoiceRenderingTemplateCreateParamsRenderingSettingsLineItemsColumnCustomPlainTextCel(
    TypedDict,
):
    cel_expression: str
    """
    A CEL expression that takes an invoice line item and returns a string. Maximum 1,024 characters. Required for a new custom column.
    """


class InvoiceRenderingTemplateCreateParamsRenderingSettingsLineItemsSummaryItem(
    TypedDict,
):
    display_items: NotRequired["Literal['all', 'none']|str"]
    """
    Controls how each summary group is rendered on the invoice. `all` displays the summary line item, its constituent line items, and a group subtotal. `none` displays only the summary line item. Defaults to `all`.
    """
    filter: NotRequired[str]
    """
    A CEL expression that takes a line item and returns a boolean indicating whether to include it in this grouping policy. If omitted, includes all ungrouped line items.
    """
    group_by: NotRequired[str]
    """
    A CEL expression that takes a line item and returns a string. Line items with the same result are grouped into a summary item, using that result as its group title.
    """


class InvoiceRenderingTemplateCreateParamsSummaryItemPolicy(TypedDict):
    display_items: NotRequired["Literal['all', 'none']|str"]
    """
    Controls how each summary group is rendered on the invoice. `all` displays the summary line item, its constituent line items, and a group subtotal. `none` displays only the summary line item. Defaults to `all`.
    """
    filter: NotRequired[str]
    """
    A CEL expression that takes a line item and returns a boolean indicating whether to include it in this grouping policy. If omitted, includes all ungrouped line items.
    """
    group_by: NotRequired[str]
    """
    A CEL expression that takes a line item and returns a string. Line items with the same result are grouped into a summary item, using that result as its group title.
    """

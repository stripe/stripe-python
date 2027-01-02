# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._request_options import RequestOptions
from stripe._stripe_object import UntypedStripeObject
from typing import Dict, List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class InvoiceRenderingTemplateModifyParams(RequestOptions):
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """
    line_item_policy: NotRequired[
        "Literal['']|InvoiceRenderingTemplateModifyParamsLineItemPolicy"
    ]
    """
    Deprecated: use rendering_settings.line_items.hidden_if_zero. Controls how individual line items are displayed on the invoice, visible to customers.
    """
    metadata: NotRequired[
        "Literal['']|Dict[str, str]|UntypedStripeObject[str]"
    ]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an object. This can be useful for storing additional information about the object in a structured format.
    """
    nickname: NotRequired[str]
    """
    Nickname for the template that is hidden from customers
    """
    rendering_settings: NotRequired[
        "InvoiceRenderingTemplateModifyParamsRenderingSettings"
    ]
    """
    Rendering settings for invoices using this template.
    """
    summary_item_policies: NotRequired[
        "Literal['']|List[InvoiceRenderingTemplateModifyParamsSummaryItemPolicy]"
    ]
    """
    Deprecated: use rendering_settings.line_items.summary_items. Controls the grouping of line items into summary items which are displayed on the invoice, visible to customers. The policies are applied in order - only ungrouped line items from the previous policy are considered by the following policies.
    """


class InvoiceRenderingTemplateModifyParamsLineItemPolicy(TypedDict):
    display: NotRequired[str]
    """
    A CEL expression that takes a line item and returns a boolean indicating whether to display it on the invoice.
    """


class InvoiceRenderingTemplateModifyParamsRenderingSettings(TypedDict):
    invoice_pdf: NotRequired[
        "InvoiceRenderingTemplateModifyParamsRenderingSettingsInvoicePdf"
    ]
    """
    Rendering settings for the invoice PDF.
    """
    line_items: NotRequired[
        "Literal['']|InvoiceRenderingTemplateModifyParamsRenderingSettingsLineItems"
    ]
    """
    Rendering settings for invoice line items.
    """


class InvoiceRenderingTemplateModifyParamsRenderingSettingsInvoicePdf(
    TypedDict,
):
    blocks: NotRequired[
        "Literal['']|List[InvoiceRenderingTemplateModifyParamsRenderingSettingsInvoicePdfBlock]"
    ]
    """
    The complete replacement order of at most 20 invoice PDF blocks. Keys retain saved configuration when its hash is omitted. Omitted custom blocks are removed; include every default type exactly once. Omit blocks to preserve settings, or supply an empty string to reset to defaults.
    """


class InvoiceRenderingTemplateModifyParamsRenderingSettingsInvoicePdfBlock(
    TypedDict,
):
    custom_html_cel: NotRequired[
        "InvoiceRenderingTemplateModifyParamsRenderingSettingsInvoicePdfBlockCustomHtmlCel"
    ]
    """
    Configuration for a repeatable block whose HTML comes from a CEL expression. Omit this hash on a keyed update to retain the saved expression; supply it to replace the expression.
    """
    custom_plain_text: NotRequired[
        "InvoiceRenderingTemplateModifyParamsRenderingSettingsInvoicePdfBlockCustomPlainText"
    ]
    """
    Configuration for a repeatable literal text block. Omit this hash on a keyed update to retain saved text; supply it to replace the text.
    """
    custom_plain_text_cel: NotRequired[
        "InvoiceRenderingTemplateModifyParamsRenderingSettingsInvoicePdfBlockCustomPlainTextCel"
    ]
    """
    Configuration for a custom CEL text block.
    """
    key: NotRequired[str]
    """
    A unique key within this template's blocks. Generated when omitted.
    """
    type: NotRequired[
        "Literal['custom_html_cel', 'custom_plain_text', 'custom_plain_text_cel', 'footer_content', 'invoice_details', 'line_items', 'parties', 'payment_remittance_instructions', 'qr_code', 'status_and_memo', 'tax_footnotes', 'title_and_logo']|str"
    ]
    """
    The type of content block. Required when updating a block without a key matching an existing block in the current template version. For a matching key, omit type to retain the existing type; if supplied, it must match.
    """


class InvoiceRenderingTemplateModifyParamsRenderingSettingsInvoicePdfBlockCustomHtmlCel(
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


class InvoiceRenderingTemplateModifyParamsRenderingSettingsInvoicePdfBlockCustomPlainText(
    TypedDict,
):
    plain_text: str
    """
    Literal text to render, preserving whitespace and newlines. Required, at most 10,000 characters; an empty string renders no text.
    """


class InvoiceRenderingTemplateModifyParamsRenderingSettingsInvoicePdfBlockCustomPlainTextCel(
    TypedDict,
):
    cel_expression: str
    """
    A CEL expression that returns text using the invoice context.
    """


class InvoiceRenderingTemplateModifyParamsRenderingSettingsLineItems(
    TypedDict
):
    columns: NotRequired[
        "Literal['']|List[InvoiceRenderingTemplateModifyParamsRenderingSettingsLineItemsColumn]"
    ]
    """
    The complete ordered column list, up to ten columns including description, quantity, unit_price, tax, and amount exactly once each. Match existing columns by key; omitted custom columns are removed. Omit to preserve settings, or pass an empty string to restore the default table. Empty lists are rejected.
    """
    hidden_if_zero: NotRequired[str]
    """
    A boolean CEL expression. Hide a line when its amount is zero and the expression is true. Maximum 1,024 characters. Omit to preserve; send an empty string to clear.
    """
    summary_items: NotRequired[
        "Literal['']|List[InvoiceRenderingTemplateModifyParamsRenderingSettingsLineItemsSummaryItem]"
    ]
    """
    Summary policies applied in order to ungrouped lines. At most ten entries. Omit to preserve; send an empty string to remove all policies.
    """


class InvoiceRenderingTemplateModifyParamsRenderingSettingsLineItemsColumn(
    TypedDict,
):
    custom_plain_text_cel: NotRequired[
        "InvoiceRenderingTemplateModifyParamsRenderingSettingsLineItemsColumnCustomPlainTextCel"
    ]
    """
    Configuration for a custom column. Rejected for standard columns.
    """
    key: NotRequired[str]
    """
    A unique key within this template's columns. Generated when omitted. Maximum 100 ASCII letters, digits, underscores, or hyphens.
    """
    label: NotRequired["Literal['']|str"]
    """
    The column heading. Standard columns use the localized default heading when empty. Omission preserves an existing column's label. Custom columns require a nonempty label.
    """
    type: NotRequired[
        "Literal['amount', 'custom_plain_text_cel', 'description', 'quantity', 'tax', 'unit_price']|str"
    ]
    """
    The column type. Required for a new key; immutable for an existing key. Omit to retain the existing type.
    """
    visibility: NotRequired["Literal['auto', 'hidden', 'visible']|str"]
    """
    Tax defaults to auto, following invoice tax-display rules, and can be overridden with visible or hidden. Other columns default to visible and support visible or hidden. Omission preserves an existing column's visibility.
    """


class InvoiceRenderingTemplateModifyParamsRenderingSettingsLineItemsColumnCustomPlainTextCel(
    TypedDict,
):
    cel_expression: NotRequired[str]
    """
    A CEL expression that takes an invoice line item and returns a string. Maximum 1,024 characters. Required for a new custom column; omission preserves an existing column's expression.
    """


class InvoiceRenderingTemplateModifyParamsRenderingSettingsLineItemsSummaryItem(
    TypedDict,
):
    display_items: NotRequired["Literal['']|Literal['all', 'none']|str"]
    """
    Display underlying lines with all, or only the summary with none. Defaults to all. Send an empty string to clear.
    """
    filter: NotRequired[str]
    """
    A boolean CEL expression selecting eligible lines. Send an empty string to clear. Maximum 1,024 characters.
    """
    group_by: NotRequired[str]
    """
    A string CEL expression defining group titles. Send an empty string to clear. Maximum 1,024 characters.
    """


class InvoiceRenderingTemplateModifyParamsSummaryItemPolicy(TypedDict):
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

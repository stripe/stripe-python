# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from decimal import Decimal
from stripe._request_options import RequestOptions
from stripe._stripe_object import UntypedStripeObject
from typing import Dict, List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class InvoiceCreatePreviewParams(RequestOptions):
    automatic_tax: NotRequired["InvoiceCreatePreviewParamsAutomaticTax"]
    """
    Settings for automatic tax lookup for this invoice preview.
    """
    billing_group: NotRequired[str]
    """
    The identifier of the billing group for which you'd like to retrieve the upcoming invoice. Cannot be provided when `subscription`, `schedule`, `subscription_details` or `schedule_details` are provided.
    """
    contract: NotRequired[str]
    """
    The identifier of the contract for which you'd like to retrieve the upcoming invoice. Cannot be provided when `subscription`, `schedule`, `subscription_details`, `schedule_details`, or `billing_group` are provided.
    """
    currency: NotRequired[str]
    """
    The currency to preview this invoice in. Defaults to that of `customer` if not specified.
    """
    customer: NotRequired[str]
    """
    The identifier of the customer whose upcoming invoice you're retrieving. If `automatic_tax` is enabled then one of `customer`, `customer_details`, `subscription`, or `schedule` must be set.
    """
    customer_account: NotRequired[str]
    """
    The identifier of the account representing the customer whose upcoming invoice you're retrieving. If `automatic_tax` is enabled then one of `customer`, `customer_account`, `customer_details`, `subscription`, or `schedule` must be set.
    """
    customer_details: NotRequired["InvoiceCreatePreviewParamsCustomerDetails"]
    """
    Details about the customer you want to invoice or overrides for an existing customer. If `automatic_tax` is enabled then one of `customer`, `customer_details`, `subscription`, or `schedule` must be set.
    """
    discounts: NotRequired[
        "Literal['']|List[InvoiceCreatePreviewParamsDiscount]"
    ]
    """
    The coupons to redeem into discounts for the invoice preview. If not specified, inherits the discount from the subscription or customer. This works for both coupons directly applied to an invoice and coupons applied to a subscription. Pass an empty string to avoid inheriting any discounts.
    """
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """
    invoice_items: NotRequired[List["InvoiceCreatePreviewParamsInvoiceItem"]]
    """
    List of invoice items to add or update in the upcoming invoice preview (up to 250).
    """
    issuer: NotRequired["InvoiceCreatePreviewParamsIssuer"]
    """
    The connected account that issues the invoice. The invoice is presented with the branding and support information of the specified account.
    """
    on_behalf_of: NotRequired["Literal['']|str"]
    """
    The account (if any) for which the funds of the invoice payment are intended. If set, the invoice will be presented with the branding and support information of the specified account. See the [Invoices with Connect](https://docs.stripe.com/billing/invoices/connect) documentation for details.
    """
    preview_mode: NotRequired["Literal['next', 'recurring']|str"]
    """
    Customizes the types of values to include when calculating the invoice. Defaults to `next` if unspecified.
    """
    pricing_token: NotRequired[str]
    """
    A pricing token whose presentment currency and exchange rate are used to convert the amounts on the previewed invoice into the customer-facing presentment currency. When omitted, amounts are returned in the settlement currency.
    """
    schedule: NotRequired[str]
    """
    The identifier of the schedule whose upcoming invoice you'd like to retrieve. Cannot be used with subscription or subscription fields.
    """
    schedule_details: NotRequired["InvoiceCreatePreviewParamsScheduleDetails"]
    """
    The schedule creation or modification params to apply as a preview. Cannot be used with `subscription` or `subscription_` prefixed fields.
    """
    subscription: NotRequired[str]
    """
    The identifier of the subscription for which you'd like to retrieve the upcoming invoice. If not provided, but a `subscription_details.items` is provided, you will preview creating a subscription with those items. If neither `subscription` nor `subscription_details.items` is provided, you will retrieve the next upcoming invoice from among the customer's subscriptions.
    """
    subscription_details: NotRequired[
        "InvoiceCreatePreviewParamsSubscriptionDetails"
    ]
    """
    The subscription creation or modification params to apply as a preview. Cannot be used with `schedule` or `schedule_details` fields.
    """


class InvoiceCreatePreviewParamsAutomaticTax(TypedDict):
    enabled: bool
    """
    Whether Stripe automatically computes tax on this invoice. Note that incompatible invoice items (invoice items with manually specified [tax rates](https://docs.stripe.com/api/tax_rates), negative amounts, or `tax_behavior=unspecified`) cannot be added to automatic tax invoices.
    """
    liability: NotRequired["InvoiceCreatePreviewParamsAutomaticTaxLiability"]
    """
    The account that's liable for tax. If set, the business address and tax registrations required to perform the tax calculation are loaded from this account. The tax transaction is returned in the report of the connected account.
    """


class InvoiceCreatePreviewParamsAutomaticTaxLiability(TypedDict):
    account: NotRequired[str]
    """
    The connected account being referenced when `type` is `account`.
    """
    type: Union[Literal["account", "application", "self"], str]
    """
    Type of the account referenced in the request.
    """


class InvoiceCreatePreviewParamsCustomerDetails(TypedDict):
    address: NotRequired[
        "Literal['']|InvoiceCreatePreviewParamsCustomerDetailsAddress"
    ]
    """
    The customer's address. Learn about [country-specific requirements for calculating tax](https://docs.stripe.com/invoicing/taxes?dashboard-or-api=dashboard#set-up-customer).
    """
    shipping: NotRequired[
        "Literal['']|InvoiceCreatePreviewParamsCustomerDetailsShipping"
    ]
    """
    The customer's shipping information. Appears on invoices emailed to this customer.
    """
    tax: NotRequired["InvoiceCreatePreviewParamsCustomerDetailsTax"]
    """
    Tax details about the customer.
    """
    tax_exempt: NotRequired[
        "Literal['']|Literal['exempt', 'none', 'reverse']|str"
    ]
    """
    The customer's tax exemption. One of `none`, `exempt`, or `reverse`.
    """
    tax_ids: NotRequired[
        List["InvoiceCreatePreviewParamsCustomerDetailsTaxId"]
    ]
    """
    The customer's tax IDs.
    """


class InvoiceCreatePreviewParamsCustomerDetailsAddress(TypedDict):
    city: NotRequired[str]
    """
    City, district, suburb, town, or village.
    """
    country: NotRequired[str]
    """
    Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
    """
    line1: NotRequired[str]
    """
    Address line 1, such as the street, PO Box, or company name.
    """
    line2: NotRequired[str]
    """
    Address line 2, such as the apartment, suite, unit, or building.
    """
    postal_code: NotRequired[str]
    """
    ZIP or postal code.
    """
    state: NotRequired[str]
    """
    State, county, province, or region ([ISO 3166-2](https://en.wikipedia.org/wiki/ISO_3166-2)).
    """


class InvoiceCreatePreviewParamsCustomerDetailsShipping(TypedDict):
    address: "InvoiceCreatePreviewParamsCustomerDetailsShippingAddress"
    """
    Customer shipping address.
    """
    name: str
    """
    Customer name.
    """
    phone: NotRequired[str]
    """
    Customer phone (including extension).
    """


class InvoiceCreatePreviewParamsCustomerDetailsShippingAddress(TypedDict):
    city: NotRequired[str]
    """
    City, district, suburb, town, or village.
    """
    country: NotRequired[str]
    """
    A freeform text field for the country. However, in order to activate some tax features, the format should be a two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
    """
    line1: NotRequired[str]
    """
    Address line 1, such as the street, PO Box, or company name.
    """
    line2: NotRequired[str]
    """
    Address line 2, such as the apartment, suite, unit, or building.
    """
    postal_code: NotRequired[str]
    """
    ZIP or postal code.
    """
    state: NotRequired[str]
    """
    State, county, province, or region ([ISO 3166-2](https://en.wikipedia.org/wiki/ISO_3166-2)).
    """


class InvoiceCreatePreviewParamsCustomerDetailsTax(TypedDict):
    ip_address: NotRequired["Literal['']|str"]
    """
    A recent IP address of the customer used for tax reporting and tax location inference. Stripe recommends updating the IP address when a new PaymentMethod is attached or the address field on the customer is updated. We recommend against updating this field more frequently since it could result in unexpected tax location/reporting outcomes.
    """


class InvoiceCreatePreviewParamsCustomerDetailsTaxId(TypedDict):
    type: Union[
        Literal[
            "ad_nrt",
            "ae_trn",
            "al_tin",
            "am_tin",
            "ao_tin",
            "ar_cuit",
            "au_abn",
            "au_acn",
            "au_arn",
            "au_wpn",
            "aw_tin",
            "az_tin",
            "ba_tin",
            "bb_tin",
            "bd_bin",
            "bf_ifu",
            "bg_uic",
            "bh_vat",
            "bj_ifu",
            "bo_tin",
            "br_cnpj",
            "br_cpf",
            "bs_tin",
            "bw_vat",
            "by_tin",
            "ca_bn",
            "ca_gst_hst",
            "ca_pst_bc",
            "ca_pst_mb",
            "ca_pst_sk",
            "ca_qst",
            "cd_nif",
            "ch_uid",
            "ch_vat",
            "ci_vat",
            "cl_tin",
            "cm_niu",
            "cn_tin",
            "co_nit",
            "cr_tin",
            "cv_nif",
            "cz_dic",
            "de_stn",
            "do_rcn",
            "ec_ruc",
            "eg_tin",
            "es_cif",
            "et_tin",
            "eu_oss_vat",
            "eu_vat",
            "fo_vat",
            "fr_siren",
            "fr_siret",
            "fr_spi",
            "gb_vat",
            "ge_vat",
            "gh_tin",
            "gi_tin",
            "gn_nif",
            "hk_br",
            "hr_oib",
            "hu_tin",
            "ic_nif",
            "id_npwp",
            "il_vat",
            "in_gst",
            "is_kt",
            "is_vat",
            "it_cf",
            "jp_cn",
            "jp_rn",
            "jp_trn",
            "ke_pin",
            "kg_tin",
            "kh_tin",
            "kr_brn",
            "kz_bin",
            "la_tin",
            "li_uid",
            "li_vat",
            "lk_vat",
            "ma_vat",
            "md_cf",
            "md_vat",
            "me_pib",
            "mk_vat",
            "mr_nif",
            "mu_vat",
            "mx_rfc",
            "my_frp",
            "my_itn",
            "my_sst",
            "mz_nuit",
            "ng_tin",
            "no_vat",
            "no_voec",
            "np_pan",
            "nz_bn",
            "nz_gst",
            "om_vat",
            "pe_ruc",
            "ph_tin",
            "pl_nip",
            "pt_nif",
            "py_ruc",
            "ro_tin",
            "rs_pib",
            "ru_inn",
            "ru_kpp",
            "sa_vat",
            "sg_gst",
            "sg_uen",
            "si_tin",
            "sm_coe",
            "sn_ninea",
            "sr_fin",
            "sv_nit",
            "th_vat",
            "tj_tin",
            "tr_tin",
            "tt_bir",
            "tt_vat",
            "tw_vat",
            "tz_vat",
            "ua_vat",
            "ug_tin",
            "us_ein",
            "uy_ruc",
            "uz_tin",
            "uz_vat",
            "ve_rif",
            "vn_tin",
            "za_vat",
            "zm_tin",
            "zw_tin",
        ],
        str,
    ]
    """
    Type of the tax ID, one of `ad_nrt`, `ae_trn`, `al_tin`, `am_tin`, `ao_tin`, `ar_cuit`, `au_abn`, `au_acn`, `au_arn`, `au_wpn`, `aw_tin`, `az_tin`, `ba_tin`, `bb_tin`, `bd_bin`, `bf_ifu`, `bg_uic`, `bh_vat`, `bj_ifu`, `bo_tin`, `br_cnpj`, `br_cpf`, `bs_tin`, `bw_vat`, `by_tin`, `ca_bn`, `ca_gst_hst`, `ca_pst_bc`, `ca_pst_mb`, `ca_pst_sk`, `ca_qst`, `cd_nif`, `ch_uid`, `ch_vat`, `ci_vat`, `cl_tin`, `cm_niu`, `cn_tin`, `co_nit`, `cr_tin`, `cv_nif`, `cz_dic`, `de_stn`, `do_rcn`, `ec_ruc`, `eg_tin`, `es_cif`, `et_tin`, `eu_oss_vat`, `eu_vat`, `fo_vat`, `fr_siren`, `fr_siret`, `fr_spi`, `gb_vat`, `ge_vat`, `gh_tin`, `gi_tin`, `gn_nif`, `hk_br`, `hr_oib`, `hu_tin`, `ic_nif`, `id_npwp`, `il_vat`, `in_gst`, `is_kt`, `is_vat`, `it_cf`, `jp_cn`, `jp_rn`, `jp_trn`, `ke_pin`, `kg_tin`, `kh_tin`, `kr_brn`, `kz_bin`, `la_tin`, `li_uid`, `li_vat`, `lk_vat`, `ma_vat`, `md_cf`, `md_vat`, `me_pib`, `mk_vat`, `mr_nif`, `mu_vat`, `mx_rfc`, `my_frp`, `my_itn`, `my_sst`, `mz_nuit`, `ng_tin`, `no_vat`, `no_voec`, `np_pan`, `nz_bn`, `nz_gst`, `om_vat`, `pe_ruc`, `ph_tin`, `pl_nip`, `pt_nif`, `py_ruc`, `ro_tin`, `rs_pib`, `ru_inn`, `ru_kpp`, `sa_vat`, `sg_gst`, `sg_uen`, `si_tin`, `sm_coe`, `sn_ninea`, `sr_fin`, `sv_nit`, `th_vat`, `tj_tin`, `tr_tin`, `tt_bir`, `tt_vat`, `tw_vat`, `tz_vat`, `ua_vat`, `ug_tin`, `us_ein`, `uy_ruc`, `uz_tin`, `uz_vat`, `ve_rif`, `vn_tin`, `za_vat`, `zm_tin`, or `zw_tin`
    """
    value: str
    """
    Value of the tax ID.
    """


class InvoiceCreatePreviewParamsDiscount(TypedDict):
    coupon: NotRequired[str]
    """
    ID of the coupon to create a new discount for.
    """
    discount: NotRequired[str]
    """
    ID of an existing discount on the object (or one of its ancestors) to reuse.
    """
    discount_end: NotRequired["InvoiceCreatePreviewParamsDiscountDiscountEnd"]
    """
    Details to determine how long the discount should be applied for.
    """
    promotion_code: NotRequired[str]
    """
    ID of the promotion code to create a new discount for.
    """
    settings: NotRequired["InvoiceCreatePreviewParamsDiscountSettings"]
    """
    Settings for discount application including service period anchoring.
    """


class InvoiceCreatePreviewParamsDiscountDiscountEnd(TypedDict):
    duration: NotRequired[
        "InvoiceCreatePreviewParamsDiscountDiscountEndDuration"
    ]
    """
    Time span for the redeemed discount.
    """
    timestamp: NotRequired[int]
    """
    A precise Unix timestamp for the discount to end. Must be in the future.
    """
    type: Union[Literal["duration", "timestamp"], str]
    """
    The type of calculation made to determine when the discount ends.
    """


class InvoiceCreatePreviewParamsDiscountDiscountEndDuration(TypedDict):
    interval: Union[Literal["day", "month", "week", "year"], str]
    """
    Specifies a type of interval unit. Either `day`, `week`, `month` or `year`.
    """
    interval_count: int
    """
    The number of intervals, as an whole number greater than 0. Stripe multiplies this by the interval type to get the overall duration.
    """


class InvoiceCreatePreviewParamsDiscountSettings(TypedDict):
    service_period_anchor_config: NotRequired[
        "InvoiceCreatePreviewParamsDiscountSettingsServicePeriodAnchorConfig"
    ]
    """
    Configures service period cycle anchoring.
    """
    start_date: NotRequired[
        "Literal['current_period_end', 'current_period_start', 'now']|str"
    ]
    """
    The start date of the discount's service period when applying a coupon or promotion code with a service period duration. Defaults to `now` if omitted.
    """


class InvoiceCreatePreviewParamsDiscountSettingsServicePeriodAnchorConfig(
    TypedDict,
):
    custom: NotRequired[
        "InvoiceCreatePreviewParamsDiscountSettingsServicePeriodAnchorConfigCustom"
    ]
    """
    Anchor the service period to a custom date. Type must be `custom` to specify.
    """
    type: NotRequired[
        "Literal['custom', 'subscription_service_cycle_anchor']|str"
    ]
    """
    The type of service period anchor config. Defaults to `subscription_service_cycle_anchor` if omitted.
    """


class InvoiceCreatePreviewParamsDiscountSettingsServicePeriodAnchorConfigCustom(
    TypedDict,
):
    day_of_month: int
    """
    The day of the month the anchor should be. Ranges from 1 to 31.
    """
    hour: NotRequired[int]
    """
    The hour of the day the anchor should be. Ranges from 0 to 23.
    """
    minute: NotRequired[int]
    """
    The minute of the hour the anchor should be. Ranges from 0 to 59.
    """
    month: NotRequired[int]
    """
    The month to start full cycle periods. Ranges from 1 to 12.
    """
    second: NotRequired[int]
    """
    The second of the minute the anchor should be. Ranges from 0 to 59.
    """


class InvoiceCreatePreviewParamsInvoiceItem(TypedDict):
    amount: NotRequired[int]
    """
    The integer amount in cents (or local equivalent) of previewed invoice item.
    """
    currency: NotRequired[str]
    """
    Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies). Only applicable to new invoice items.
    """
    description: NotRequired[str]
    """
    An arbitrary string which you can attach to the invoice item. The description is displayed in the invoice for easy tracking.
    """
    discountable: NotRequired[bool]
    """
    Explicitly controls whether discounts apply to this invoice item. Defaults to true, except for negative invoice items.
    """
    discounts: NotRequired[
        "Literal['']|List[InvoiceCreatePreviewParamsInvoiceItemDiscount]"
    ]
    """
    The coupons to redeem into discounts for the invoice item in the preview.
    """
    invoiceitem: NotRequired[str]
    """
    The ID of the invoice item to update in preview. If not specified, a new invoice item will be added to the preview of the upcoming invoice.
    """
    metadata: NotRequired[
        "Literal['']|Dict[str, str]|UntypedStripeObject[str]"
    ]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.
    """
    period: NotRequired["InvoiceCreatePreviewParamsInvoiceItemPeriod"]
    """
    The period associated with this invoice item. When set to different values, the period will be rendered on the invoice. If you have [Stripe Revenue Recognition](https://docs.stripe.com/revenue-recognition) enabled, the period will be used to recognize and defer revenue. See the [Revenue Recognition documentation](https://docs.stripe.com/revenue-recognition/methodology/subscriptions-and-invoicing) for details.
    """
    price: NotRequired[str]
    """
    The ID of the price object.
    """
    price_data: NotRequired["InvoiceCreatePreviewParamsInvoiceItemPriceData"]
    """
    Data used to generate a new [Price](https://docs.stripe.com/api/prices) object inline.
    """
    quantity: NotRequired[int]
    """
    Non-negative integer. The quantity of units for the invoice item. Use `quantity_decimal` instead to provide decimal precision. This field will be deprecated in favor of `quantity_decimal` in a future version.
    """
    quantity_decimal: NotRequired[Decimal]
    """
    Non-negative decimal with at most 12 decimal places. The quantity of units for the invoice item.
    """
    tax_behavior: NotRequired[
        "Literal['exclusive', 'inclusive', 'unspecified']|str"
    ]
    """
    Only required if a [default tax behavior](https://docs.stripe.com/tax/products-prices-tax-codes-tax-behavior#set-default-tax-behavior) was not provided in the Stripe Tax settings. Specifies whether the price is considered inclusive of taxes or exclusive of taxes. One of `inclusive`, `exclusive`, or `unspecified`. Once specified as either `inclusive` or `exclusive`, it cannot be changed.
    """
    tax_code: NotRequired["Literal['']|str"]
    """
    A [tax code](https://docs.stripe.com/tax/tax-categories) ID.
    """
    tax_rates: NotRequired["Literal['']|List[str]"]
    """
    The tax rates that apply to the item. When set, any `default_tax_rates` do not apply to this item.
    """
    unit_amount: NotRequired[int]
    """
    The integer unit amount in cents (or local equivalent) of the charge to be applied to the upcoming invoice. This unit_amount will be multiplied by the quantity to get the full amount. If you want to apply a credit to the customer's account, pass a negative unit_amount.
    """
    unit_amount_decimal: NotRequired[Decimal]
    """
    Same as `unit_amount`, but accepts a decimal value in cents (or local equivalent) with at most 12 decimal places. Only one of `unit_amount` and `unit_amount_decimal` can be set.
    """


class InvoiceCreatePreviewParamsInvoiceItemDiscount(TypedDict):
    coupon: NotRequired[str]
    """
    ID of the coupon to create a new discount for.
    """
    discount: NotRequired[str]
    """
    ID of an existing discount on the object (or one of its ancestors) to reuse.
    """
    discount_end: NotRequired[
        "InvoiceCreatePreviewParamsInvoiceItemDiscountDiscountEnd"
    ]
    """
    Details to determine how long the discount should be applied for.
    """
    promotion_code: NotRequired[str]
    """
    ID of the promotion code to create a new discount for.
    """


class InvoiceCreatePreviewParamsInvoiceItemDiscountDiscountEnd(TypedDict):
    duration: NotRequired[
        "InvoiceCreatePreviewParamsInvoiceItemDiscountDiscountEndDuration"
    ]
    """
    Time span for the redeemed discount.
    """
    timestamp: NotRequired[int]
    """
    A precise Unix timestamp for the discount to end. Must be in the future.
    """
    type: Union[Literal["duration", "timestamp"], str]
    """
    The type of calculation made to determine when the discount ends.
    """


class InvoiceCreatePreviewParamsInvoiceItemDiscountDiscountEndDuration(
    TypedDict,
):
    interval: Union[Literal["day", "month", "week", "year"], str]
    """
    Specifies a type of interval unit. Either `day`, `week`, `month` or `year`.
    """
    interval_count: int
    """
    The number of intervals, as an whole number greater than 0. Stripe multiplies this by the interval type to get the overall duration.
    """


class InvoiceCreatePreviewParamsInvoiceItemPeriod(TypedDict):
    end: int
    """
    The end of the period, which must be greater than or equal to the start. This value is inclusive.
    """
    start: int
    """
    The start of the period. This value is inclusive.
    """


class InvoiceCreatePreviewParamsInvoiceItemPriceData(TypedDict):
    currency: str
    """
    Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
    """
    product: str
    """
    The ID of the [Product](https://docs.stripe.com/api/products) that this [Price](https://docs.stripe.com/api/prices) will belong to.
    """
    tax_behavior: NotRequired[
        "Literal['exclusive', 'inclusive', 'unspecified']|str"
    ]
    """
    Only required if a [default tax behavior](https://docs.stripe.com/tax/products-prices-tax-codes-tax-behavior#set-default-tax-behavior) was not provided in the Stripe Tax settings. Specifies whether the price is considered inclusive of taxes or exclusive of taxes. One of `inclusive`, `exclusive`, or `unspecified`. Once specified as either `inclusive` or `exclusive`, it cannot be changed.
    """
    unit_amount: NotRequired[int]
    """
    A positive integer in cents (or local equivalent) (or 0 for a free price) representing how much to charge.
    """
    unit_amount_decimal: NotRequired[Decimal]
    """
    Same as `unit_amount`, but accepts a decimal value in cents (or local equivalent) with at most 12 decimal places. Only one of `unit_amount` and `unit_amount_decimal` can be set.
    """


class InvoiceCreatePreviewParamsIssuer(TypedDict):
    account: NotRequired[str]
    """
    The connected account being referenced when `type` is `account`.
    """
    type: Union[Literal["account", "application", "self"], str]
    """
    Type of the account referenced in the request.
    """


class InvoiceCreatePreviewParamsScheduleDetails(TypedDict):
    amendments: NotRequired[
        List["InvoiceCreatePreviewParamsScheduleDetailsAmendment"]
    ]
    """
    Changes to apply to the phases of the subscription schedule, in the order provided.
    """
    billing_behavior: NotRequired[
        "Literal['prorate_on_next_phase', 'prorate_up_front']|str"
    ]
    """
    Configures when the subscription schedule generates prorations for phase transitions. Possible values are `prorate_on_next_phase` or `prorate_up_front` with the default being `prorate_on_next_phase`. `prorate_on_next_phase` will apply phase changes and generate prorations at transition time. `prorate_up_front` will bill for all phases within the current billing cycle up front.
    """
    billing_mode: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsBillingMode"
    ]
    """
    Controls how prorations and invoices for subscriptions are calculated and orchestrated.
    """
    billing_schedules: NotRequired[
        "Literal['']|List[InvoiceCreatePreviewParamsScheduleDetailsBillingSchedule]"
    ]
    """
    Sets the billing schedules for the subscription schedule.
    """
    default_settings: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsDefaultSettings"
    ]
    """
    Object representing the subscription schedule's default settings.
    """
    end_behavior: NotRequired["Literal['cancel', 'release']|str"]
    """
    Behavior of the subscription schedule and underlying subscription when it ends. Possible values are `release` or `cancel` with the default being `release`. `release` will end the subscription schedule and keep the underlying subscription running. `cancel` will end the subscription schedule and cancel the underlying subscription.
    """
    pause_schedules: NotRequired[
        "Literal['']|List[InvoiceCreatePreviewParamsScheduleDetailsPauseSchedule]"
    ]
    """
    The subscription's pause behavior and optional resume behavior. You can provide one entry. Include its `key` to update an existing pause schedule. Omit `pause_schedules` to leave the existing schedule unchanged, or pass an empty string (`""`) to clear it.
    """
    phases: NotRequired[List["InvoiceCreatePreviewParamsScheduleDetailsPhase"]]
    """
    List representing phases of the subscription schedule. Each phase can be customized to have different durations, plans, and coupons. If there are multiple phases, the `end_date` of one phase will always equal the `start_date` of the next phase.
    """
    prebilling: NotRequired[
        "Literal['']|List[InvoiceCreatePreviewParamsScheduleDetailsPrebilling]"
    ]
    """
    Provide any time periods to bill in advance.
    """
    proration_behavior: NotRequired[
        "Literal['always_invoice', 'create_prorations', 'none']|str"
    ]
    """
    In cases where the `schedule_details` params update the currently active phase, specifies if and how to prorate at the time of the request.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendment(TypedDict):
    amendment_end: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentAmendmentEnd"
    ]
    """
    Details to identify the end of the time range modified by the proposed change. If not supplied, the amendment is considered a point-in-time operation that only affects the exact timestamp at `amendment_start`, and a restricted set of attributes is supported on the amendment.
    """
    amendment_start: (
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentAmendmentStart"
    )
    """
    Details to identify the earliest timestamp where the proposed change should take effect.
    """
    billing_cycle_anchor: NotRequired[
        "Literal['amendment_start', 'automatic']|str"
    ]
    """
    For point-in-time amendments (having no `amendment_end`), this attribute lets you set or remove whether the subscription's billing cycle anchor is reset at the `amendment_start` timestamp. For time-span based amendments (having both `amendment_start` and `amendment_end`), the only value valid is `automatic`, which removes any previously configured billing cycle anchor resets scheduled to occur during the window of time spanned by the amendment.
    """
    billing_schedules_actions: NotRequired[
        List[
            "InvoiceCreatePreviewParamsScheduleDetailsAmendmentBillingSchedulesAction"
        ]
    ]
    """
    Actions to apply to the billing schedules.
    """
    discount_actions: NotRequired[
        List[
            "InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountAction"
        ]
    ]
    """
    Changes to the coupons being redeemed or discounts being applied during the amendment time span.
    """
    effective_at: NotRequired[
        "Literal['amendment_start', 'billing_period_start']|str"
    ]
    """
    Configures how the subscription schedule handles billing for phase transitions.
    """
    item_actions: NotRequired[
        List["InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemAction"]
    ]
    """
    Changes to the subscription items during the amendment time span.
    """
    metadata_actions: NotRequired[
        List[
            "InvoiceCreatePreviewParamsScheduleDetailsAmendmentMetadataAction"
        ]
    ]
    """
    Instructions for how to modify phase metadata
    """
    proration_behavior: NotRequired[
        "Literal['always_invoice', 'create_prorations', 'none']|str"
    ]
    """
    Changes to how Stripe handles prorations during the amendment time span. Affects if and how prorations are created when a future phase starts. In cases where the amendment changes the currently active phase, it is used to determine whether or how to prorate now, at the time of the request. Also supported as a point-in-time operation when `amendment_end` is `null`.
    """
    set_pause_collection: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentSetPauseCollection"
    ]
    """
    Defines how to pause collection for the underlying subscription throughout the duration of the amendment.
    """
    set_schedule_end: NotRequired[
        "Literal['amendment_end', 'amendment_start']|str"
    ]
    """
    Ends the subscription schedule early as dictated by either the accompanying amendment's start or end.
    """
    trial_settings: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentTrialSettings"
    ]
    """
    Settings related to subscription trials.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentAmendmentEnd(
    TypedDict
):
    discount_end: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentAmendmentEndDiscountEnd"
    ]
    """
    Use the `end` time of a given discount.
    """
    duration: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentAmendmentEndDuration"
    ]
    """
    Time span for the amendment starting from the `amendment_start`.
    """
    timestamp: NotRequired[int]
    """
    A precise Unix timestamp for the amendment to end. Must be after the `amendment_start`.
    """
    type: Union[
        Literal[
            "discount_end",
            "duration",
            "schedule_end",
            "timestamp",
            "trial_end",
            "trial_start",
            "upcoming_invoice",
        ],
        str,
    ]
    """
    Select one of three ways to pass the `amendment_end`.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentAmendmentEndDiscountEnd(
    TypedDict,
):
    discount: str
    """
    The ID of a specific discount.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentAmendmentEndDuration(
    TypedDict,
):
    interval: Union[Literal["day", "month", "week", "year"], str]
    """
    Specifies a type of interval unit. Either `day`, `week`, `month` or `year`.
    """
    interval_count: int
    """
    The number of intervals, as an whole number greater than 0. Stripe multiplies this by the interval type to get the overall duration.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentAmendmentStart(
    TypedDict,
):
    amendment_end: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentAmendmentStartAmendmentEnd"
    ]
    """
    Details of another amendment in the same array, immediately after which this amendment should begin.
    """
    discount_end: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentAmendmentStartDiscountEnd"
    ]
    """
    Use the `end` time of a given discount.
    """
    timestamp: NotRequired[int]
    """
    A precise Unix timestamp for the amendment to start.
    """
    type: Union[
        Literal[
            "amendment_end",
            "discount_end",
            "now",
            "schedule_end",
            "timestamp",
            "trial_end",
            "trial_start",
            "upcoming_invoice",
        ],
        str,
    ]
    """
    Select one of three ways to pass the `amendment_start`.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentAmendmentStartAmendmentEnd(
    TypedDict,
):
    index: int
    """
    The position of the previous amendment in the `amendments` array after which this amendment should begin. Indexes start from 0 and must be less than the index of the current amendment in the array.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentAmendmentStartDiscountEnd(
    TypedDict,
):
    discount: str
    """
    The ID of a specific discount.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentBillingSchedulesAction(
    TypedDict,
):
    applies_to: NotRequired[
        List[
            "InvoiceCreatePreviewParamsScheduleDetailsAmendmentBillingSchedulesActionAppliesTo"
        ]
    ]
    """
    Specify which subscription items the billing schedule applies to.
    """
    type: Union[Literal["remove", "set"], str]
    """
    Select the action.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentBillingSchedulesActionAppliesTo(
    TypedDict,
):
    price: NotRequired[str]
    """
    The ID of the price object.
    """
    type: Literal["price"]
    """
    Controls which subscription items the billing schedule applies to.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountAction(
    TypedDict,
):
    add: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionAdd"
    ]
    """
    Details of the discount to add.
    """
    remove: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionRemove"
    ]
    """
    Details of the discount to remove.
    """
    set: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionSet"
    ]
    """
    Details of the discount to replace the existing discounts with.
    """
    type: Union[Literal["add", "remove", "set"], str]
    """
    Determines the type of discount action.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionAdd(
    TypedDict,
):
    coupon: NotRequired[str]
    """
    The coupon code to redeem.
    """
    discount: NotRequired[str]
    """
    An ID of an existing discount for a coupon that was already redeemed.
    """
    discount_end: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionAddDiscountEnd"
    ]
    """
    Details to determine how long the discount should be applied for.
    """
    index: NotRequired[int]
    """
    The index, starting at 0, at which to position the new discount. When not supplied, Stripe defaults to appending the discount to the end of the `discounts` array.
    """
    promotion_code: NotRequired[str]
    """
    The promotion code to redeem.
    """
    settings: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionAddSettings"
    ]
    """
    Settings for discount application including service period anchoring.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionAddDiscountEnd(
    TypedDict,
):
    type: Literal["amendment_end"]
    """
    The type of calculation made to determine when the discount ends.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionAddSettings(
    TypedDict,
):
    service_period_anchor_config: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionAddSettingsServicePeriodAnchorConfig"
    ]
    """
    Configures service period cycle anchoring.
    """
    start_date: NotRequired[
        "Literal['amendment_start', 'current_period_end', 'current_period_start']|str"
    ]
    """
    The start date of the discount's service period when applying a coupon or promotion code with a service period duration. Defaults to `amendment_start` if omitted.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionAddSettingsServicePeriodAnchorConfig(
    TypedDict,
):
    custom: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionAddSettingsServicePeriodAnchorConfigCustom"
    ]
    """
    Anchor the service period to a custom date. Type must be `custom` to specify.
    """
    type: NotRequired["Literal['custom', 'inherit']|str"]
    """
    The type of service period anchor config. Defaults to `inherit` if omitted.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionAddSettingsServicePeriodAnchorConfigCustom(
    TypedDict,
):
    day_of_month: int
    """
    The day of the month the anchor should be. Ranges from 1 to 31.
    """
    hour: NotRequired[int]
    """
    The hour of the day the anchor should be. Ranges from 0 to 23.
    """
    minute: NotRequired[int]
    """
    The minute of the hour the anchor should be. Ranges from 0 to 59.
    """
    month: NotRequired[int]
    """
    The month to start full cycle periods. Ranges from 1 to 12.
    """
    second: NotRequired[int]
    """
    The second of the minute the anchor should be. Ranges from 0 to 59.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionRemove(
    TypedDict,
):
    coupon: NotRequired[str]
    """
    The coupon code to remove from the `discounts` array.
    """
    discount: NotRequired[str]
    """
    The ID of a discount to remove from the `discounts` array.
    """
    promotion_code: NotRequired[str]
    """
    The ID of a promotion code to remove from the `discounts` array.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionSet(
    TypedDict,
):
    coupon: NotRequired[str]
    """
    The coupon code to replace the `discounts` array with.
    """
    discount: NotRequired[str]
    """
    An ID of an existing discount to replace the `discounts` array with.
    """
    promotion_code: NotRequired[str]
    """
    An ID of an existing promotion code to replace the `discounts` array with.
    """
    settings: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionSetSettings"
    ]
    """
    Settings for discount application including service period anchoring.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionSetSettings(
    TypedDict,
):
    service_period_anchor_config: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionSetSettingsServicePeriodAnchorConfig"
    ]
    """
    Configures service period cycle anchoring.
    """
    start_date: NotRequired[
        "Literal['amendment_start', 'current_period_end', 'current_period_start']|str"
    ]
    """
    The start date of the discount's service period when applying a coupon or promotion code with a service period duration. Defaults to `amendment_start` if omitted.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionSetSettingsServicePeriodAnchorConfig(
    TypedDict,
):
    custom: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionSetSettingsServicePeriodAnchorConfigCustom"
    ]
    """
    Anchor the service period to a custom date. Type must be `custom` to specify.
    """
    type: NotRequired["Literal['custom', 'inherit']|str"]
    """
    The type of service period anchor config. Defaults to `inherit` if omitted.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentDiscountActionSetSettingsServicePeriodAnchorConfigCustom(
    TypedDict,
):
    day_of_month: int
    """
    The day of the month the anchor should be. Ranges from 1 to 31.
    """
    hour: NotRequired[int]
    """
    The hour of the day the anchor should be. Ranges from 0 to 23.
    """
    minute: NotRequired[int]
    """
    The minute of the hour the anchor should be. Ranges from 0 to 59.
    """
    month: NotRequired[int]
    """
    The month to start full cycle periods. Ranges from 1 to 12.
    """
    second: NotRequired[int]
    """
    The second of the minute the anchor should be. Ranges from 0 to 59.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemAction(TypedDict):
    add: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionAdd"
    ]
    """
    Details of the subscription item to add. If an item with the same `price` exists, it will be replaced by this new item. Otherwise, it adds the new item.
    """
    remove: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionRemove"
    ]
    """
    Details of the subscription item to remove.
    """
    set: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionSet"
    ]
    """
    Details of the subscription item to replace the existing items with. If an item with the `set[price]` already exists, the `items` array is not cleared. Instead, all of the other `set` properties that are passed in this request will replace the existing values for the configuration item.
    """
    type: Union[Literal["add", "remove", "set"], str]
    """
    Determines the type of item action.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionAdd(
    TypedDict,
):
    discounts: NotRequired[
        List[
            "InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionAddDiscount"
        ]
    ]
    """
    The discounts applied to the item. Subscription item discounts are applied before subscription discounts.
    """
    metadata: NotRequired["Dict[str, str]|UntypedStripeObject[str]"]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.
    """
    price: str
    """
    The ID of the price object.
    """
    quantity: NotRequired[int]
    """
    Quantity for this item.
    """
    tax_rates: NotRequired[List[str]]
    """
    The tax rates that apply to this subscription item. When set, the `default_tax_rates` on the subscription do not apply to this `subscription_item`.
    """
    trial: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionAddTrial"
    ]
    """
    Options that configure the trial on the subscription item.
    """
    trial_offer: NotRequired[str]
    """
    The ID of the trial offer to apply to the configuration item.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionAddDiscount(
    TypedDict,
):
    coupon: NotRequired[str]
    """
    ID of the coupon to create a new discount for.
    """
    discount: NotRequired[str]
    """
    ID of an existing discount on the object (or one of its ancestors) to reuse.
    """
    discount_end: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionAddDiscountDiscountEnd"
    ]
    """
    Details to determine how long the discount should be applied for.
    """
    promotion_code: NotRequired[str]
    """
    ID of the promotion code to create a new discount for.
    """
    settings: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionAddDiscountSettings"
    ]
    """
    Settings for discount application including service period anchoring.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionAddDiscountDiscountEnd(
    TypedDict,
):
    duration: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionAddDiscountDiscountEndDuration"
    ]
    """
    Time span for the redeemed discount.
    """
    timestamp: NotRequired[int]
    """
    A precise Unix timestamp for the discount to end. Must be in the future.
    """
    type: Union[Literal["duration", "timestamp"], str]
    """
    The type of calculation made to determine when the discount ends.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionAddDiscountDiscountEndDuration(
    TypedDict,
):
    interval: Union[Literal["day", "month", "week", "year"], str]
    """
    Specifies a type of interval unit. Either `day`, `week`, `month` or `year`.
    """
    interval_count: int
    """
    The number of intervals, as an whole number greater than 0. Stripe multiplies this by the interval type to get the overall duration.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionAddDiscountSettings(
    TypedDict,
):
    service_period_anchor_config: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionAddDiscountSettingsServicePeriodAnchorConfig"
    ]
    """
    Configures service period cycle anchoring.
    """
    start_date: NotRequired[
        "Literal['amendment_start', 'current_period_end', 'current_period_start']|str"
    ]
    """
    The start date of the discount's service period when applying a coupon or promotion code with a service period duration. Defaults to `amendment_start` if omitted.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionAddDiscountSettingsServicePeriodAnchorConfig(
    TypedDict,
):
    custom: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionAddDiscountSettingsServicePeriodAnchorConfigCustom"
    ]
    """
    Anchor the service period to a custom date. Type must be `custom` to specify.
    """
    type: NotRequired["Literal['custom', 'inherit']|str"]
    """
    The type of service period anchor config. Defaults to `inherit` if omitted.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionAddDiscountSettingsServicePeriodAnchorConfigCustom(
    TypedDict,
):
    day_of_month: int
    """
    The day of the month the anchor should be. Ranges from 1 to 31.
    """
    hour: NotRequired[int]
    """
    The hour of the day the anchor should be. Ranges from 0 to 23.
    """
    minute: NotRequired[int]
    """
    The minute of the hour the anchor should be. Ranges from 0 to 59.
    """
    month: NotRequired[int]
    """
    The month to start full cycle periods. Ranges from 1 to 12.
    """
    second: NotRequired[int]
    """
    The second of the minute the anchor should be. Ranges from 0 to 59.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionAddTrial(
    TypedDict,
):
    converts_to: NotRequired[List[str]]
    """
    List of price IDs which, if present on the subscription following a paid trial, constitute opting-in to the paid trial. Currently only supports at most 1 price ID.
    """
    type: Union[Literal["free", "paid"], str]
    """
    Determines the type of trial for this item.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionRemove(
    TypedDict,
):
    price: str
    """
    ID of a price to remove.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionSet(
    TypedDict,
):
    discounts: NotRequired[
        List[
            "InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionSetDiscount"
        ]
    ]
    """
    If an item with the `price` already exists, passing this will override the `discounts` array on the subscription item that matches that price. Otherwise, the `items` array is cleared and a single new item is added with the supplied `discounts`.
    """
    metadata: NotRequired["Dict[str, str]|UntypedStripeObject[str]"]
    """
    If an item with the `price` already exists, passing this will override the `metadata` on the subscription item that matches that price. Otherwise, the `items` array is cleared and a single new item is added with the supplied `metadata`.
    """
    price: str
    """
    The ID of the price object.
    """
    quantity: NotRequired[int]
    """
    If an item with the `price` already exists, passing this will override the quantity on the subscription item that matches that price. Otherwise, the `items` array is cleared and a single new item is added with the supplied `quantity`.
    """
    tax_rates: NotRequired[List[str]]
    """
    If an item with the `price` already exists, passing this will override the `tax_rates` array on the subscription item that matches that price. Otherwise, the `items` array is cleared and a single new item is added with the supplied `tax_rates`.
    """
    trial: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionSetTrial"
    ]
    """
    If an item with the `price` already exists, passing this will override the `trial` configuration on the subscription item that matches that price. Otherwise, the `items` array is cleared and a single new item is added with the supplied `trial`.
    """
    trial_offer: NotRequired[str]
    """
    The ID of the trial offer to apply to the configuration item.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionSetDiscount(
    TypedDict,
):
    coupon: NotRequired[str]
    """
    ID of the coupon to create a new discount for.
    """
    discount: NotRequired[str]
    """
    ID of an existing discount on the object (or one of its ancestors) to reuse.
    """
    discount_end: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionSetDiscountDiscountEnd"
    ]
    """
    Details to determine how long the discount should be applied for.
    """
    promotion_code: NotRequired[str]
    """
    ID of the promotion code to create a new discount for.
    """
    settings: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionSetDiscountSettings"
    ]
    """
    Settings for discount application including service period anchoring.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionSetDiscountDiscountEnd(
    TypedDict,
):
    duration: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionSetDiscountDiscountEndDuration"
    ]
    """
    Time span for the redeemed discount.
    """
    timestamp: NotRequired[int]
    """
    A precise Unix timestamp for the discount to end. Must be in the future.
    """
    type: Union[Literal["duration", "timestamp"], str]
    """
    The type of calculation made to determine when the discount ends.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionSetDiscountDiscountEndDuration(
    TypedDict,
):
    interval: Union[Literal["day", "month", "week", "year"], str]
    """
    Specifies a type of interval unit. Either `day`, `week`, `month` or `year`.
    """
    interval_count: int
    """
    The number of intervals, as an whole number greater than 0. Stripe multiplies this by the interval type to get the overall duration.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionSetDiscountSettings(
    TypedDict,
):
    service_period_anchor_config: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionSetDiscountSettingsServicePeriodAnchorConfig"
    ]
    """
    Configures service period cycle anchoring.
    """
    start_date: NotRequired[
        "Literal['amendment_start', 'current_period_end', 'current_period_start']|str"
    ]
    """
    The start date of the discount's service period when applying a coupon or promotion code with a service period duration. Defaults to `amendment_start` if omitted.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionSetDiscountSettingsServicePeriodAnchorConfig(
    TypedDict,
):
    custom: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionSetDiscountSettingsServicePeriodAnchorConfigCustom"
    ]
    """
    Anchor the service period to a custom date. Type must be `custom` to specify.
    """
    type: NotRequired["Literal['custom', 'inherit']|str"]
    """
    The type of service period anchor config. Defaults to `inherit` if omitted.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionSetDiscountSettingsServicePeriodAnchorConfigCustom(
    TypedDict,
):
    day_of_month: int
    """
    The day of the month the anchor should be. Ranges from 1 to 31.
    """
    hour: NotRequired[int]
    """
    The hour of the day the anchor should be. Ranges from 0 to 23.
    """
    minute: NotRequired[int]
    """
    The minute of the hour the anchor should be. Ranges from 0 to 59.
    """
    month: NotRequired[int]
    """
    The month to start full cycle periods. Ranges from 1 to 12.
    """
    second: NotRequired[int]
    """
    The second of the minute the anchor should be. Ranges from 0 to 59.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentItemActionSetTrial(
    TypedDict,
):
    converts_to: NotRequired[List[str]]
    """
    List of price IDs which, if present on the subscription following a paid trial, constitute opting-in to the paid trial. Currently only supports at most 1 price ID.
    """
    type: Union[Literal["free", "paid"], str]
    """
    Determines the type of trial for this item.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentMetadataAction(
    TypedDict,
):
    add: NotRequired["Dict[str, str]|UntypedStripeObject[str]"]
    """
    Key-value pairs to add to schedule phase metadata. These values will merge with existing schedule phase metadata.
    """
    remove: NotRequired[List[str]]
    """
    Keys to remove from schedule phase metadata.
    """
    set: NotRequired["Literal['']|Dict[str, str]|UntypedStripeObject[str]"]
    """
    Key-value pairs to set as schedule phase metadata. Existing schedule phase metadata will be overwritten.
    """
    type: Union[Literal["add", "remove", "set"], str]
    """
    Select one of three ways to update phase-level `metadata` on subscription schedules.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentSetPauseCollection(
    TypedDict,
):
    set: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentSetPauseCollectionSet"
    ]
    """
    Details of the pause_collection behavior to apply to the amendment.
    """
    type: Union[Literal["remove", "set"], str]
    """
    Determines the type of the pause_collection amendment.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentSetPauseCollectionSet(
    TypedDict,
):
    behavior: Union[
        Literal["keep_as_draft", "mark_uncollectible", "void"], str
    ]
    """
    The payment collection behavior for this subscription while paused.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentTrialSettings(
    TypedDict,
):
    end_behavior: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsAmendmentTrialSettingsEndBehavior"
    ]
    """
    Defines how the subscription should behave when a trial ends.
    """


class InvoiceCreatePreviewParamsScheduleDetailsAmendmentTrialSettingsEndBehavior(
    TypedDict,
):
    prorate_up_front: NotRequired["Literal['defer', 'include']|str"]
    """
    Configure how an opt-in following a paid trial is billed when using `billing_behavior: prorate_up_front`.
    """


class InvoiceCreatePreviewParamsScheduleDetailsBillingMode(TypedDict):
    flexible: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsBillingModeFlexible"
    ]
    """
    Configure behavior for flexible billing mode.
    """
    type: Union[Literal["classic", "flexible"], str]
    """
    Controls the calculation and orchestration of prorations and invoices for subscriptions. If no value is passed, the default is `flexible`.
    """


class InvoiceCreatePreviewParamsScheduleDetailsBillingModeFlexible(TypedDict):
    proration_discounts: NotRequired["Literal['included', 'itemized']|str"]
    """
    Controls how invoices and invoice items display proration amounts and discount amounts.
    """


class InvoiceCreatePreviewParamsScheduleDetailsBillingSchedule(TypedDict):
    applies_to: NotRequired[
        List[
            "InvoiceCreatePreviewParamsScheduleDetailsBillingScheduleAppliesTo"
        ]
    ]
    """
    Configure billing schedule differently for individual subscription items.
    """
    bill_until: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsBillingScheduleBillUntil"
    ]
    """
    The end date for the billing schedule. You must not set this earlier than current period end for every applicable subscription item.
    """
    key: NotRequired[str]
    """
    Specify a key for the billing schedule. Must be unique to this field, alphanumeric, and up to 200 characters. If not provided, a unique key will be generated.
    """


class InvoiceCreatePreviewParamsScheduleDetailsBillingScheduleAppliesTo(
    TypedDict,
):
    price: NotRequired[str]
    """
    The ID of the price object.
    """
    type: Literal["price"]
    """
    Controls which subscription items the billing schedule applies to.
    """


class InvoiceCreatePreviewParamsScheduleDetailsBillingScheduleBillUntil(
    TypedDict,
):
    duration: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsBillingScheduleBillUntilDuration"
    ]
    """
    Specifies the billing period.
    """
    timestamp: NotRequired[int]
    """
    The end date of the billing schedule.
    """
    type: Union[Literal["duration", "timestamp"], str]
    """
    Describes how the billing schedule will determine the end date. Either `duration` or `timestamp`.
    """


class InvoiceCreatePreviewParamsScheduleDetailsBillingScheduleBillUntilDuration(
    TypedDict,
):
    interval: Union[Literal["day", "month", "week", "year"], str]
    """
    Specifies billing duration. Either `day`, `week`, `month` or `year`.
    """
    interval_count: NotRequired[int]
    """
    The multiplier applied to the interval.
    """


class InvoiceCreatePreviewParamsScheduleDetailsDefaultSettings(TypedDict):
    phase_effective_at: NotRequired[
        "Literal['billing_period_start', 'phase_start']|str"
    ]
    """
    Configures how the subscription schedule handles billing for phase transitions.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPauseSchedule(TypedDict):
    key: NotRequired[str]
    """
    A unique identifier for this pause schedule entry.
    """
    pause: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPauseSchedulePause"
    ]
    """
    Configuration for when and how the subscription pauses.
    """
    resume: NotRequired[
        "Literal['']|InvoiceCreatePreviewParamsScheduleDetailsPauseScheduleResume"
    ]
    """
    Configuration for when and how the subscription resumes.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPauseSchedulePause(TypedDict):
    pause_at: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPauseSchedulePausePauseAt"
    ]
    """
    When to pause the subscription.
    """
    settings: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPauseSchedulePauseSettings"
    ]
    """
    Settings controlling billing behavior during the pause.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPauseSchedulePausePauseAt(
    TypedDict,
):
    timestamp: NotRequired[int]
    """
    The Unix timestamp at which to pause the subscription. Required when `type` is `timestamp`.
    """
    type: Union[Literal["now", "timestamp"], str]
    """
    When to pause the subscription. Use `now` to pause immediately or `timestamp` to pause at a specific time.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPauseSchedulePauseSettings(
    TypedDict,
):
    bill_for: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPauseSchedulePauseSettingsBillFor"
    ]
    """
    Controls what to bill for when pausing the subscription.
    """
    invoicing_behavior: NotRequired[
        "Literal['invoice', 'pending_invoice_item']|str"
    ]
    """
    Determines whether to generate an invoice for outstanding amounts when pausing. When adding a pause schedule, defaults to `pending_invoice_item`. On updates, the existing value is preserved if not provided.
    """
    type: NotRequired["Literal['subscription']|str"]
    """
    The pause type. Currently only `subscription` is supported.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPauseSchedulePauseSettingsBillFor(
    TypedDict,
):
    outstanding_usage_through: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPauseSchedulePauseSettingsBillForOutstandingUsageThrough"
    ]
    """
    Controls whether to collect metered usage accrued up to the pause date.
    """
    unused_time_from: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPauseSchedulePauseSettingsBillForUnusedTimeFrom"
    ]
    """
    Controls how unused time on subscription items is credited when pausing.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPauseSchedulePauseSettingsBillForOutstandingUsageThrough(
    TypedDict,
):
    type: NotRequired["Literal['none', 'pause_at']|str"]
    """
    Determines whether to collect metered usage accrued up to the pause date. When adding a pause schedule, defaults to `pause_at`. On updates, the existing value is preserved if not provided.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPauseSchedulePauseSettingsBillForUnusedTimeFrom(
    TypedDict,
):
    type: NotRequired[
        "Literal['item_current_period_start', 'none', 'pause_at']|str"
    ]
    """
    Determines which point in the billing period unused time is credited from. When adding a pause schedule, defaults to `pause_at`. On updates, the existing value is preserved if not provided.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPauseScheduleResume(TypedDict):
    resume_at: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPauseScheduleResumeResumeAt"
    ]
    """
    When to resume the subscription.
    """
    settings: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPauseScheduleResumeSettings"
    ]
    """
    Settings controlling how the subscription resumes.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPauseScheduleResumeResumeAt(
    TypedDict,
):
    duration: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPauseScheduleResumeResumeAtDuration"
    ]
    """
    The duration after which to resume the subscription. Required when `type` is `duration`.
    """
    timestamp: NotRequired[int]
    """
    The Unix timestamp at which to resume the subscription. Required when `type` is `timestamp`.
    """
    type: Union[Literal["duration", "now", "timestamp"], str]
    """
    When to resume the subscription. Use `now` to resume immediately, `duration` to resume after a set duration, or `timestamp` to resume at a specific time.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPauseScheduleResumeResumeAtDuration(
    TypedDict,
):
    interval: Union[Literal["day", "month", "week", "year"], str]
    """
    The time unit for the resume duration. One of `day`, `week`, `month`, or `year`.
    """
    interval_count: NotRequired[int]
    """
    The number of intervals after which the subscription resumes.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPauseScheduleResumeSettings(
    TypedDict,
):
    billing_cycle_anchor: NotRequired["Literal['resume_at', 'unchanged']|str"]
    """
    Controls the billing cycle anchor when the subscription resumes. When adding a pause schedule, defaults to `resume_at`. On updates, the existing value is preserved if not provided.
    """
    payment_behavior: NotRequired[
        "Literal['resume_on_payment_attempt', 'resume_on_payment_success']|str"
    ]
    """
    Controls whether Stripe attempts payment on the resumption invoice and how payment affects the subscription's status. When adding a pause schedule, defaults to `resume_on_payment_success`. On updates, the existing value is preserved if not provided.
    """
    proration_behavior: NotRequired[
        "Literal['always_invoice', 'create_prorations', 'none']|str"
    ]
    """
    Determines how to handle prorations when the subscription resumes. When adding a pause schedule, defaults to `create_prorations`. On updates, the existing value is preserved if not provided.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhase(TypedDict):
    add_invoice_items: NotRequired[
        List["InvoiceCreatePreviewParamsScheduleDetailsPhaseAddInvoiceItem"]
    ]
    """
    A list of prices and quantities that will generate invoice items appended to the next invoice for this phase. You may pass up to 20 items.
    """
    application_fee_percent: NotRequired[float]
    """
    A non-negative decimal between 0 and 100, with at most two decimal places. This represents the percentage of the subscription invoice total that will be transferred to the application owner's Stripe account. The request must be made by a platform account on a connected account in order to set an application fee percentage. For more information, see the application fees [documentation](https://docs.stripe.com/connect/subscriptions#collect-fees).
    """
    automatic_tax: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseAutomaticTax"
    ]
    """
    Automatic tax settings for this phase.
    """
    billing_cycle_anchor: NotRequired[
        "Literal['automatic', 'phase_start']|str"
    ]
    """
    Can be set to `phase_start` to set the anchor to the start of the phase or `automatic` to automatically change it if needed. Cannot be set to `phase_start` if this phase specifies a trial. For more information, see the billing cycle [documentation](https://docs.stripe.com/billing/subscriptions/billing-cycle).
    """
    billing_thresholds: NotRequired[
        "Literal['']|InvoiceCreatePreviewParamsScheduleDetailsPhaseBillingThresholds"
    ]
    """
    Define thresholds at which an invoice will be sent, and the subscription advanced to a new billing period. Pass an empty string to remove previously-defined thresholds.
    """
    collection_method: NotRequired[
        "Literal['charge_automatically', 'send_invoice']|str"
    ]
    """
    Either `charge_automatically`, or `send_invoice`. When charging automatically, Stripe will attempt to pay the underlying subscription at the end of each billing cycle using the default source attached to the customer. When sending an invoice, Stripe will email your customer an invoice with payment instructions and mark the subscription as `active`. Defaults to `charge_automatically` on creation.
    """
    currency: NotRequired[str]
    """
    Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
    """
    default_payment_method: NotRequired[str]
    """
    ID of the default payment method for the subscription schedule. It must belong to the customer associated with the subscription schedule. If not set, invoices will use the default payment method in the customer's invoice settings.
    """
    default_tax_rates: NotRequired["Literal['']|List[str]"]
    """
    A list of [Tax Rate](https://docs.stripe.com/api/tax_rates) ids. These Tax Rates will set the Subscription's [`default_tax_rates`](https://docs.stripe.com/api/subscriptions/create#create_subscription-default_tax_rates), which means they will be the Invoice's [`default_tax_rates`](https://docs.stripe.com/api/invoices/create#create-default_tax_rates) for any Invoices issued by the Subscription during this Phase.
    """
    description: NotRequired["Literal['']|str"]
    """
    Subscription description, meant to be displayable to the customer. Use this field to optionally store an explanation of the subscription for rendering in Stripe surfaces and certain local payment methods UIs.
    """
    discounts: NotRequired[
        "Literal['']|List[InvoiceCreatePreviewParamsScheduleDetailsPhaseDiscount]"
    ]
    """
    The coupons to redeem into discounts for the schedule phase. If not specified, inherits the discount from the subscription's customer. Pass an empty string to avoid inheriting any discounts.
    """
    duration: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseDuration"
    ]
    """
    The number of intervals the phase should last. If set, `end_date` must not be set.
    """
    effective_at: NotRequired[
        "Literal['billing_period_start', 'phase_start']|str"
    ]
    """
    Configures how the subscription schedule handles billing for phase transitions.
    """
    end_date: NotRequired["int|Literal['now']"]
    """
    The date at which this phase of the subscription schedule ends. If set, `duration` must not be set.
    """
    invoice_settings: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseInvoiceSettings"
    ]
    """
    All invoices will be billed using the specified settings.
    """
    items: List["InvoiceCreatePreviewParamsScheduleDetailsPhaseItem"]
    """
    List of configuration items, each with an attached price, to apply during this phase of the subscription schedule.
    """
    metadata: NotRequired["Dict[str, str]|UntypedStripeObject[str]"]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to a phase. Metadata on a schedule's phase will update the underlying subscription's `metadata` when the phase is entered, adding new keys and replacing existing keys in the subscription's `metadata`. Individual keys in the subscription's `metadata` can be unset by posting an empty value to them in the phase's `metadata`. To unset all keys in the subscription's `metadata`, update the subscription directly or unset every key individually from the phase's `metadata`.
    """
    on_behalf_of: NotRequired[str]
    """
    The account on behalf of which to charge, for each of the associated subscription's invoices.
    """
    pause_collection: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhasePauseCollection"
    ]
    """
    If specified, payment collection for this subscription will be paused. Note that the subscription status will be unchanged and will not be updated to `paused`. Learn more about [pausing collection](https://docs.stripe.com/billing/subscriptions/pause-payment).
    """
    proration_behavior: NotRequired[
        "Literal['always_invoice', 'create_prorations', 'none']|str"
    ]
    """
    Controls whether the subscription schedule should create [prorations](https://docs.stripe.com/billing/subscriptions/prorations) when transitioning to this phase if there is a difference in billing configuration. It's different from the request-level [proration_behavior](https://docs.stripe.com/api/subscription_schedules/update#update_subscription_schedule-proration_behavior) parameter which controls what happens if the update request affects the billing configuration (item price, quantity, etc.) of the current phase.
    """
    start_date: NotRequired["int|Literal['now']"]
    """
    The date at which this phase of the subscription schedule starts or `now`. Must be set on the first phase. Prefer to specify `now` over an explicit timestamp when appropriate to avoid unexpected behavior due to request delays or clock skew resulting in the phase being slightly backdated or postdated.
    """
    transfer_data: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseTransferData"
    ]
    """
    The data with which to automatically create a Transfer for each of the associated subscription's invoices.
    """
    trial: NotRequired[bool]
    """
    If set to true the entire phase is counted as a trial and the customer will not be charged for any fees.
    """
    trial_continuation: NotRequired["Literal['continue', 'none']|str"]
    """
    Specify trial behavior when crossing phase boundaries
    """
    trial_end: NotRequired["int|Literal['now']"]
    """
    Sets the phase to trialing from the start date to this date. Must be within the phase. When previewing an update, if combined with `trial=true`, it must match the phase end date.
    """
    trial_settings: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseTrialSettings"
    ]
    """
    Settings related to subscription trials.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseAddInvoiceItem(TypedDict):
    discountable: NotRequired[bool]
    """
    Controls whether discounts apply to this invoice item. Defaults to true if no value is provided.
    """
    discounts: NotRequired[
        List[
            "InvoiceCreatePreviewParamsScheduleDetailsPhaseAddInvoiceItemDiscount"
        ]
    ]
    """
    The coupons to redeem into discounts for the item.
    """
    metadata: NotRequired["Dict[str, str]|UntypedStripeObject[str]"]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.
    """
    period: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseAddInvoiceItemPeriod"
    ]
    """
    The period associated with this invoice item. If not set, `period.start.type` defaults to `max_item_period_start` and `period.end.type` defaults to `min_item_period_end`.
    """
    price: NotRequired[str]
    """
    The ID of the price object. One of `price` or `price_data` is required.
    """
    price_data: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseAddInvoiceItemPriceData"
    ]
    """
    Data used to generate a new [Price](https://docs.stripe.com/api/prices) object inline. One of `price` or `price_data` is required.
    """
    quantity: NotRequired[int]
    """
    Quantity for this item. Defaults to 1.
    """
    tax_rates: NotRequired["Literal['']|List[str]"]
    """
    The tax rates which apply to the item. When set, the `default_tax_rates` do not apply to this item.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseAddInvoiceItemDiscount(
    TypedDict,
):
    coupon: NotRequired[str]
    """
    ID of the coupon to create a new discount for.
    """
    discount: NotRequired[str]
    """
    ID of an existing discount on the object (or one of its ancestors) to reuse.
    """
    discount_end: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseAddInvoiceItemDiscountDiscountEnd"
    ]
    """
    Details to determine how long the discount should be applied for.
    """
    promotion_code: NotRequired[str]
    """
    ID of the promotion code to create a new discount for.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseAddInvoiceItemDiscountDiscountEnd(
    TypedDict,
):
    duration: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseAddInvoiceItemDiscountDiscountEndDuration"
    ]
    """
    Time span for the redeemed discount.
    """
    timestamp: NotRequired[int]
    """
    A precise Unix timestamp for the discount to end. Must be in the future.
    """
    type: Union[Literal["duration", "timestamp"], str]
    """
    The type of calculation made to determine when the discount ends.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseAddInvoiceItemDiscountDiscountEndDuration(
    TypedDict,
):
    interval: Union[Literal["day", "month", "week", "year"], str]
    """
    Specifies a type of interval unit. Either `day`, `week`, `month` or `year`.
    """
    interval_count: int
    """
    The number of intervals, as an whole number greater than 0. Stripe multiplies this by the interval type to get the overall duration.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseAddInvoiceItemPeriod(
    TypedDict,
):
    end: (
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseAddInvoiceItemPeriodEnd"
    )
    """
    End of the invoice item period.
    """
    start: "InvoiceCreatePreviewParamsScheduleDetailsPhaseAddInvoiceItemPeriodStart"
    """
    Start of the invoice item period.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseAddInvoiceItemPeriodEnd(
    TypedDict,
):
    timestamp: NotRequired[int]
    """
    A precise Unix timestamp for the end of the invoice item period. Must be greater than or equal to `period.start`.
    """
    type: Union[Literal["min_item_period_end", "phase_end", "timestamp"], str]
    """
    Select how to calculate the end of the invoice item period.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseAddInvoiceItemPeriodStart(
    TypedDict,
):
    timestamp: NotRequired[int]
    """
    A precise Unix timestamp for the start of the invoice item period. Must be less than or equal to `period.end`.
    """
    type: Union[
        Literal["max_item_period_start", "phase_start", "timestamp"], str
    ]
    """
    Select how to calculate the start of the invoice item period.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseAddInvoiceItemPriceData(
    TypedDict,
):
    currency: str
    """
    Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
    """
    product: str
    """
    The ID of the [Product](https://docs.stripe.com/api/products) that this [Price](https://docs.stripe.com/api/prices) will belong to.
    """
    tax_behavior: NotRequired[
        "Literal['exclusive', 'inclusive', 'unspecified']|str"
    ]
    """
    Only required if a [default tax behavior](https://docs.stripe.com/tax/products-prices-tax-codes-tax-behavior#set-default-tax-behavior) was not provided in the Stripe Tax settings. Specifies whether the price is considered inclusive of taxes or exclusive of taxes. One of `inclusive`, `exclusive`, or `unspecified`. Once specified as either `inclusive` or `exclusive`, it cannot be changed.
    """
    unit_amount: NotRequired[int]
    """
    A positive integer in cents (or local equivalent) (or 0 for a free price) representing how much to charge or a negative integer representing the amount to credit to the customer.
    """
    unit_amount_decimal: NotRequired[Decimal]
    """
    Same as `unit_amount`, but accepts a decimal value in cents (or local equivalent) with at most 12 decimal places. Only one of `unit_amount` and `unit_amount_decimal` can be set.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseAutomaticTax(TypedDict):
    enabled: bool
    """
    Enabled automatic tax calculation which will automatically compute tax rates on all invoices generated by the subscription.
    """
    liability: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseAutomaticTaxLiability"
    ]
    """
    The account that's liable for tax. If set, the business address and tax registrations required to perform the tax calculation are loaded from this account. The tax transaction is returned in the report of the connected account.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseAutomaticTaxLiability(
    TypedDict,
):
    account: NotRequired[str]
    """
    The connected account being referenced when `type` is `account`.
    """
    type: Union[Literal["account", "application", "self"], str]
    """
    Type of the account referenced in the request.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseBillingThresholds(
    TypedDict,
):
    amount_gte: NotRequired[int]
    """
    Monetary threshold that triggers the subscription to advance to a new billing period
    """
    reset_billing_cycle_anchor: NotRequired[bool]
    """
    Indicates if the `billing_cycle_anchor` should be reset when a threshold is reached. If true, `billing_cycle_anchor` will be updated to the date/time the threshold was last reached; otherwise, the value will remain unchanged.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseDiscount(TypedDict):
    coupon: NotRequired[str]
    """
    ID of the coupon to create a new discount for.
    """
    discount: NotRequired[str]
    """
    ID of an existing discount on the object (or one of its ancestors) to reuse.
    """
    discount_end: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseDiscountDiscountEnd"
    ]
    """
    Details to determine how long the discount should be applied for.
    """
    promotion_code: NotRequired[str]
    """
    ID of the promotion code to create a new discount for.
    """
    settings: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseDiscountSettings"
    ]
    """
    Settings for discount application including service period anchoring.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseDiscountDiscountEnd(
    TypedDict,
):
    duration: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseDiscountDiscountEndDuration"
    ]
    """
    Time span for the redeemed discount.
    """
    timestamp: NotRequired[int]
    """
    A precise Unix timestamp for the discount to end. Must be in the future.
    """
    type: Union[Literal["duration", "timestamp"], str]
    """
    The type of calculation made to determine when the discount ends.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseDiscountDiscountEndDuration(
    TypedDict,
):
    interval: Union[Literal["day", "month", "week", "year"], str]
    """
    Specifies a type of interval unit. Either `day`, `week`, `month` or `year`.
    """
    interval_count: int
    """
    The number of intervals, as an whole number greater than 0. Stripe multiplies this by the interval type to get the overall duration.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseDiscountSettings(
    TypedDict
):
    service_period_anchor_config: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseDiscountSettingsServicePeriodAnchorConfig"
    ]
    """
    Configures service period cycle anchoring.
    """
    start_date: NotRequired[
        "Literal['current_period_end', 'current_period_start', 'phase_start']|str"
    ]
    """
    The start date of the discount's service period when applying a coupon or promotion code with a service period duration. Defaults to `phase_start` if omitted.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseDiscountSettingsServicePeriodAnchorConfig(
    TypedDict,
):
    custom: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseDiscountSettingsServicePeriodAnchorConfigCustom"
    ]
    """
    Anchor the service period to a custom date. Type must be `custom` to specify.
    """
    type: NotRequired["Literal['custom', 'inherit']|str"]
    """
    The type of service period anchor config. Defaults to `inherit` if omitted.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseDiscountSettingsServicePeriodAnchorConfigCustom(
    TypedDict,
):
    day_of_month: int
    """
    The day of the month the anchor should be. Ranges from 1 to 31.
    """
    hour: NotRequired[int]
    """
    The hour of the day the anchor should be. Ranges from 0 to 23.
    """
    minute: NotRequired[int]
    """
    The minute of the hour the anchor should be. Ranges from 0 to 59.
    """
    month: NotRequired[int]
    """
    The month to start full cycle periods. Ranges from 1 to 12.
    """
    second: NotRequired[int]
    """
    The second of the minute the anchor should be. Ranges from 0 to 59.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseDuration(TypedDict):
    interval: Union[Literal["day", "month", "week", "year"], str]
    """
    Specifies phase duration. Either `day`, `week`, `month` or `year`.
    """
    interval_count: NotRequired[int]
    """
    The multiplier applied to the interval.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseInvoiceSettings(TypedDict):
    account_tax_ids: NotRequired["Literal['']|List[str]"]
    """
    The account tax IDs associated with this phase of the subscription schedule. Will be set on invoices generated by this phase of the subscription schedule.
    """
    days_until_due: NotRequired[int]
    """
    Number of days within which a customer must pay invoices generated by this subscription schedule. This value will be `null` for subscription schedules where `collection_method=charge_automatically`.
    """
    issuer: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseInvoiceSettingsIssuer"
    ]
    """
    The connected account that issues the invoice. The invoice is presented with the branding and support information of the specified account.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseInvoiceSettingsIssuer(
    TypedDict,
):
    account: NotRequired[str]
    """
    The connected account being referenced when `type` is `account`.
    """
    type: Union[Literal["account", "application", "self"], str]
    """
    Type of the account referenced in the request.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseItem(TypedDict):
    billing_thresholds: NotRequired[
        "Literal['']|InvoiceCreatePreviewParamsScheduleDetailsPhaseItemBillingThresholds"
    ]
    """
    Define thresholds at which an invoice will be sent, and the subscription advanced to a new billing period. Pass an empty string to remove previously-defined thresholds.
    """
    discounts: NotRequired[
        "Literal['']|List[InvoiceCreatePreviewParamsScheduleDetailsPhaseItemDiscount]"
    ]
    """
    The coupons to redeem into discounts for the subscription item.
    """
    metadata: NotRequired["Dict[str, str]|UntypedStripeObject[str]"]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to a configuration item. Metadata on a configuration item will update the underlying subscription item's `metadata` when the phase is entered, adding new keys and replacing existing keys. Individual keys in the subscription item's `metadata` can be unset by posting an empty value to them in the configuration item's `metadata`. To unset all keys in the subscription item's `metadata`, update the subscription item directly or unset every key individually from the configuration item's `metadata`.
    """
    plan: NotRequired[str]
    """
    The plan ID to subscribe to. You may specify the same ID in `plan` and `price`.
    """
    price: NotRequired[str]
    """
    The ID of the price object.
    """
    price_data: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseItemPriceData"
    ]
    """
    Data used to generate a new [Price](https://docs.stripe.com/api/prices) object inline.
    """
    quantity: NotRequired[int]
    """
    Quantity for the given price. Can be set only if the price's `usage_type` is `licensed` and not `metered`.
    """
    tax_rates: NotRequired["Literal['']|List[str]"]
    """
    A list of [Tax Rate](https://docs.stripe.com/api/tax_rates) ids. These Tax Rates will override the [`default_tax_rates`](https://docs.stripe.com/api/subscriptions/create#create_subscription-default_tax_rates) on the Subscription. When updating, pass an empty string to remove previously-defined tax rates.
    """
    trial: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseItemTrial"
    ]
    """
    Options that configure the trial on the subscription item.
    """
    trial_offer: NotRequired[str]
    """
    The ID of the trial offer to apply to the configuration item.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseItemBillingThresholds(
    TypedDict,
):
    usage_gte: int
    """
    Number of units that meets the billing threshold to advance the subscription to a new billing period (e.g., it takes 10 $5 units to meet a $50 [monetary threshold](https://docs.stripe.com/api/subscriptions/update#update_subscription-billing_thresholds-amount_gte))
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseItemDiscount(TypedDict):
    coupon: NotRequired[str]
    """
    ID of the coupon to create a new discount for.
    """
    discount: NotRequired[str]
    """
    ID of an existing discount on the object (or one of its ancestors) to reuse.
    """
    discount_end: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseItemDiscountDiscountEnd"
    ]
    """
    Details to determine how long the discount should be applied for.
    """
    promotion_code: NotRequired[str]
    """
    ID of the promotion code to create a new discount for.
    """
    settings: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseItemDiscountSettings"
    ]
    """
    Settings for discount application including service period anchoring.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseItemDiscountDiscountEnd(
    TypedDict,
):
    duration: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseItemDiscountDiscountEndDuration"
    ]
    """
    Time span for the redeemed discount.
    """
    timestamp: NotRequired[int]
    """
    A precise Unix timestamp for the discount to end. Must be in the future.
    """
    type: Union[Literal["duration", "timestamp"], str]
    """
    The type of calculation made to determine when the discount ends.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseItemDiscountDiscountEndDuration(
    TypedDict,
):
    interval: Union[Literal["day", "month", "week", "year"], str]
    """
    Specifies a type of interval unit. Either `day`, `week`, `month` or `year`.
    """
    interval_count: int
    """
    The number of intervals, as an whole number greater than 0. Stripe multiplies this by the interval type to get the overall duration.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseItemDiscountSettings(
    TypedDict,
):
    service_period_anchor_config: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseItemDiscountSettingsServicePeriodAnchorConfig"
    ]
    """
    Configures service period cycle anchoring.
    """
    start_date: NotRequired[
        "Literal['current_period_end', 'current_period_start', 'phase_start']|str"
    ]
    """
    The start date of the discount's service period when applying a coupon or promotion code with a service period duration. Defaults to `phase_start` if omitted.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseItemDiscountSettingsServicePeriodAnchorConfig(
    TypedDict,
):
    custom: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseItemDiscountSettingsServicePeriodAnchorConfigCustom"
    ]
    """
    Anchor the service period to a custom date. Type must be `custom` to specify.
    """
    type: NotRequired["Literal['custom', 'inherit']|str"]
    """
    The type of service period anchor config. Defaults to `inherit` if omitted.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseItemDiscountSettingsServicePeriodAnchorConfigCustom(
    TypedDict,
):
    day_of_month: int
    """
    The day of the month the anchor should be. Ranges from 1 to 31.
    """
    hour: NotRequired[int]
    """
    The hour of the day the anchor should be. Ranges from 0 to 23.
    """
    minute: NotRequired[int]
    """
    The minute of the hour the anchor should be. Ranges from 0 to 59.
    """
    month: NotRequired[int]
    """
    The month to start full cycle periods. Ranges from 1 to 12.
    """
    second: NotRequired[int]
    """
    The second of the minute the anchor should be. Ranges from 0 to 59.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseItemPriceData(TypedDict):
    currency: str
    """
    Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
    """
    product: str
    """
    The ID of the [Product](https://docs.stripe.com/api/products) that this [Price](https://docs.stripe.com/api/prices) will belong to.
    """
    recurring: (
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseItemPriceDataRecurring"
    )
    """
    The recurring components of a price such as `interval` and `interval_count`.
    """
    tax_behavior: NotRequired[
        "Literal['exclusive', 'inclusive', 'unspecified']|str"
    ]
    """
    Only required if a [default tax behavior](https://docs.stripe.com/tax/products-prices-tax-codes-tax-behavior#set-default-tax-behavior) was not provided in the Stripe Tax settings. Specifies whether the price is considered inclusive of taxes or exclusive of taxes. One of `inclusive`, `exclusive`, or `unspecified`. Once specified as either `inclusive` or `exclusive`, it cannot be changed.
    """
    unit_amount: NotRequired[int]
    """
    A positive integer in cents (or local equivalent) (or 0 for a free price) representing how much to charge.
    """
    unit_amount_decimal: NotRequired[Decimal]
    """
    Same as `unit_amount`, but accepts a decimal value in cents (or local equivalent) with at most 12 decimal places. Only one of `unit_amount` and `unit_amount_decimal` can be set.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseItemPriceDataRecurring(
    TypedDict,
):
    interval: Union[Literal["day", "month", "week", "year"], str]
    """
    Specifies billing frequency. Either `day`, `week`, `month` or `year`.
    """
    interval_count: NotRequired[int]
    """
    The number of intervals between subscription billings. For example, `interval=month` and `interval_count=3` bills every 3 months. Maximum of three years interval allowed (3 years, 36 months, or 156 weeks).
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseItemTrial(TypedDict):
    converts_to: NotRequired[List[str]]
    """
    List of price IDs which, if present on the subscription following a paid trial, constitute opting-in to the paid trial. Currently only supports at most 1 price ID.
    """
    type: Union[Literal["free", "paid"], str]
    """
    Determines the type of trial for this item.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhasePauseCollection(TypedDict):
    behavior: Union[
        Literal["keep_as_draft", "mark_uncollectible", "void"], str
    ]
    """
    The payment collection behavior for this subscription while paused.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseTransferData(TypedDict):
    amount_percent: NotRequired[float]
    """
    A non-negative decimal between 0 and 100, with at most two decimal places. This represents the percentage of the subscription invoice total that will be transferred to the destination account. By default, the entire amount is transferred to the destination.
    """
    destination: str
    """
    ID of an existing, connected Stripe account.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseTrialSettings(TypedDict):
    end_behavior: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPhaseTrialSettingsEndBehavior"
    ]
    """
    Defines how the subscription should behave when a trial ends.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPhaseTrialSettingsEndBehavior(
    TypedDict,
):
    prorate_up_front: NotRequired["Literal['defer', 'include']|str"]
    """
    Configure how an opt-in following a paid trial is billed when using `billing_behavior: prorate_up_front`.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPrebilling(TypedDict):
    bill_until: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPrebillingBillUntil"
    ]
    """
    The end of the prebilled time period.
    """
    iterations: NotRequired[int]
    """
    This is used to determine the number of billing cycles to prebill.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPrebillingBillUntil(TypedDict):
    amendment_end: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPrebillingBillUntilAmendmentEnd"
    ]
    """
    End the prebilled period when a specified amendment ends.
    """
    duration: NotRequired[
        "InvoiceCreatePreviewParamsScheduleDetailsPrebillingBillUntilDuration"
    ]
    """
    Time span for prebilling, starting from `bill_from`.
    """
    timestamp: NotRequired[int]
    """
    End the prebilled period at a precise integer timestamp, starting from the Unix epoch.
    """
    type: Union[
        Literal["amendment_end", "duration", "schedule_end", "timestamp"], str
    ]
    """
    Select one of several ways to pass the `bill_until` value.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPrebillingBillUntilAmendmentEnd(
    TypedDict,
):
    index: int
    """
    The position of the amendment in the `amendments` array at which prebilling should end. Indexes start from 0 and must be less than the total number of supplied amendments.
    """


class InvoiceCreatePreviewParamsScheduleDetailsPrebillingBillUntilDuration(
    TypedDict,
):
    interval: Union[Literal["day", "month", "week", "year"], str]
    """
    Specifies a type of interval unit. Either `day`, `week`, `month` or `year`.
    """
    interval_count: int
    """
    The number of intervals, as an whole number greater than 0. Stripe multiplies this by the interval type to get the overall duration.
    """


class InvoiceCreatePreviewParamsSubscriptionDetails(TypedDict):
    billing_cycle_anchor: NotRequired[
        "InvoiceCreatePreviewParamsSubscriptionDetailsBillingCycleAnchor"
    ]
    """
    For new subscriptions, a future timestamp to anchor the subscription's [billing cycle](https://docs.stripe.com/subscriptions/billing-cycle). This is used to determine the date of the first full invoice, and, for plans with `month` or `year` intervals, the day of the month for subsequent invoices. For existing subscriptions, the value can only be set to `now` or `unchanged`.
    """
    billing_mode: NotRequired[
        "InvoiceCreatePreviewParamsSubscriptionDetailsBillingMode"
    ]
    """
    Controls how prorations and invoices for subscriptions are calculated and orchestrated.
    """
    billing_schedules: NotRequired[
        "Literal['']|List[InvoiceCreatePreviewParamsSubscriptionDetailsBillingSchedule]"
    ]
    """
    Sets the billing schedules for the subscription.
    """
    cancel_at: NotRequired[
        "Literal['']|int|Literal['max_billed_until', 'max_period_end', 'min_period_end']|str"
    ]
    """
    A timestamp at which the subscription should cancel. If set to a date before the current period ends, this will cause a proration if prorations have been enabled using `proration_behavior`. If set during a future period, this will always cause a proration for that period.
    """
    cancel_at_period_end: NotRequired[bool]
    """
    Indicate whether this subscription should cancel at the end of the current period (`current_period_end`). Defaults to `false`.
    """
    cancel_now: NotRequired[bool]
    """
    This simulates the subscription being canceled or expired immediately.
    """
    default_tax_rates: NotRequired["Literal['']|List[str]"]
    """
    If provided, the invoice returned will preview updating or creating a subscription with these default tax rates. The default tax rates will apply to any line item that does not have `tax_rates` set.
    """
    items: NotRequired[
        List["InvoiceCreatePreviewParamsSubscriptionDetailsItem"]
    ]
    """
    A list of up to 20 subscription items, each with an attached price.
    """
    metadata: NotRequired[
        "Literal['']|Dict[str, str]|UntypedStripeObject[str]"
    ]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.
    """
    pause: NotRequired["InvoiceCreatePreviewParamsSubscriptionDetailsPause"]
    """
    Previews the invoice that would be generated when pausing the subscription. Passing an empty hash won't preview pausing and instead returns the next invoice.

    To receive a preview invoice, set `invoicing_behavior` to `invoice`. A preview isn't available if the `bill_for` options produce no billable amounts.

    `pending_invoice_item` never has a preview available because pausing wouldn't generate an invoice, and paused subscriptions don't generate invoices either.
    """
    prebilling: NotRequired[
        "InvoiceCreatePreviewParamsSubscriptionDetailsPrebilling"
    ]
    """
    The pre-billing to apply to the subscription as a preview.
    """
    proration_behavior: NotRequired[
        "Literal['always_invoice', 'create_prorations', 'none']|str"
    ]
    """
    Determines how to handle [prorations](https://docs.stripe.com/billing/subscriptions/prorations) when the billing cycle changes (e.g., when switching plans, resetting `billing_cycle_anchor=now`, or starting a trial), or if an item's `quantity` changes. The default value is `create_prorations`.
    """
    proration_date: NotRequired[int]
    """
    If previewing an update to a subscription, and doing proration, `subscription_details.proration_date` forces the proration to be calculated as though the update was done at the specified time. The time given must be within the current subscription period and within the current phase of the schedule backing this subscription, if the schedule exists. If set, `subscription`, and one of `subscription_details.items`, or `subscription_details.trial_end` are required. Also, `subscription_details.proration_behavior` cannot be set to 'none'.
    """
    resume_at: NotRequired[Literal["now"]]
    """
    For paused subscriptions, setting `subscription_details.resume_at` to `now` will preview the invoice that will be generated if the subscription is resumed.
    """
    start_date: NotRequired[int]
    """
    Date a subscription is intended to start (can be future or past).
    """
    trial_end: NotRequired["Literal['now']|int"]
    """
    If provided, the invoice returned will preview updating or creating a subscription with that trial end. If set, one of `subscription_details.items` or `subscription` is required.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsBillingCycleAnchor(
    TypedDict,
):
    timestamp: NotRequired[int]
    """
    A Unix timestamp to use as the subscription's billing cycle anchor in the preview. For a new subscription, the timestamp must be in the future. For an existing subscription, the timestamp must be within one price interval of the current time. If the existing subscription has multiple items, Stripe considers the smallest interval among the recurring prices in the preview. Only valid when `type` is `timestamp`.
    """
    type: Union[Literal["now", "timestamp", "unchanged"], str]
    """
    Determines how the subscription's billing cycle anchor behaves for the invoice preview.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsBillingMode(TypedDict):
    flexible: NotRequired[
        "InvoiceCreatePreviewParamsSubscriptionDetailsBillingModeFlexible"
    ]
    """
    Configure behavior for flexible billing mode.
    """
    type: Union[Literal["classic", "flexible"], str]
    """
    Controls the calculation and orchestration of prorations and invoices for subscriptions. If no value is passed, the default is `flexible`.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsBillingModeFlexible(
    TypedDict,
):
    proration_discounts: NotRequired["Literal['included', 'itemized']|str"]
    """
    Controls how invoices and invoice items display proration amounts and discount amounts.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsBillingSchedule(TypedDict):
    applies_to: NotRequired[
        List[
            "InvoiceCreatePreviewParamsSubscriptionDetailsBillingScheduleAppliesTo"
        ]
    ]
    """
    Configure billing schedule differently for individual subscription items.
    """
    bill_until: NotRequired[
        "InvoiceCreatePreviewParamsSubscriptionDetailsBillingScheduleBillUntil"
    ]
    """
    The end date for the billing schedule. You must not set this earlier than current period end for every applicable subscription item.
    """
    key: NotRequired[str]
    """
    Specify a key for the billing schedule. Must be unique to this field, alphanumeric, and up to 200 characters. If not provided, a unique key will be generated.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsBillingScheduleAppliesTo(
    TypedDict,
):
    price: NotRequired[str]
    """
    The ID of the price object.
    """
    type: Literal["price"]
    """
    Controls which subscription items the billing schedule applies to.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsBillingScheduleBillUntil(
    TypedDict,
):
    duration: NotRequired[
        "InvoiceCreatePreviewParamsSubscriptionDetailsBillingScheduleBillUntilDuration"
    ]
    """
    Specifies the billing period.
    """
    timestamp: NotRequired[int]
    """
    The end date of the billing schedule.
    """
    type: Union[Literal["duration", "timestamp"], str]
    """
    Describes how the billing schedule will determine the end date. Either `duration` or `timestamp`.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsBillingScheduleBillUntilDuration(
    TypedDict,
):
    interval: Union[Literal["day", "month", "week", "year"], str]
    """
    Specifies billing duration. Either `day`, `week`, `month` or `year`.
    """
    interval_count: NotRequired[int]
    """
    The multiplier applied to the interval.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsItem(TypedDict):
    billing_thresholds: NotRequired[
        "Literal['']|InvoiceCreatePreviewParamsSubscriptionDetailsItemBillingThresholds"
    ]
    """
    Define thresholds at which an invoice will be sent, and the subscription advanced to a new billing period. Pass an empty string to remove previously-defined thresholds.
    """
    clear_usage: NotRequired[bool]
    """
    Delete all usage for a given subscription item. You must pass this when deleting a usage records subscription item. `clear_usage` has no effect if the plan has a billing meter attached.
    """
    current_trial: NotRequired[
        "InvoiceCreatePreviewParamsSubscriptionDetailsItemCurrentTrial"
    ]
    """
    The trial offer to apply to this subscription item.
    """
    deleted: NotRequired[bool]
    """
    A flag that, if set to `true`, will delete the specified item.
    """
    discounts: NotRequired[
        "Literal['']|List[InvoiceCreatePreviewParamsSubscriptionDetailsItemDiscount]"
    ]
    """
    The coupons to redeem into discounts for the subscription item.
    """
    id: NotRequired[str]
    """
    Subscription item to update. If you omit `id`, the API adds a new subscription item rather than updating the existing one. See [Changing a subscription's price](https://docs.stripe.com/billing/subscriptions/change-price#changing).
    """
    metadata: NotRequired[
        "Literal['']|Dict[str, str]|UntypedStripeObject[str]"
    ]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.
    """
    plan: NotRequired[str]
    """
    Plan ID for this item, as a string.
    """
    price: NotRequired[str]
    """
    The ID of the price object. You can use either `price` or `price_data`, but not both, to set or change this item's price. If you're updating an existing item without changing its price, omit both. When changing a subscription item's price, `quantity` is set to 1 unless a `quantity` parameter is provided.
    """
    price_data: NotRequired[
        "InvoiceCreatePreviewParamsSubscriptionDetailsItemPriceData"
    ]
    """
    Data used to generate a new [Price](https://docs.stripe.com/api/prices) object inline. You can use either `price` or `price_data`, but not both, to set or change this item's price. If you're updating an existing item without changing its price, omit both.
    """
    quantity: NotRequired[int]
    """
    Quantity for this item.
    """
    tax_rates: NotRequired["Literal['']|List[str]"]
    """
    A list of [Tax Rate](https://docs.stripe.com/api/tax_rates) ids. These Tax Rates will override the [`default_tax_rates`](https://docs.stripe.com/api/subscriptions/create#create_subscription-default_tax_rates) on the Subscription. When updating, pass an empty string to remove previously-defined tax rates.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsItemBillingThresholds(
    TypedDict,
):
    usage_gte: int
    """
    Number of units that meets the billing threshold to advance the subscription to a new billing period (e.g., it takes 10 $5 units to meet a $50 [monetary threshold](https://docs.stripe.com/api/subscriptions/update#update_subscription-billing_thresholds-amount_gte))
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsItemCurrentTrial(TypedDict):
    trial_end: NotRequired[int]
    """
    Unix timestamp representing the end of the trial offer period. Required when the trial offer has `duration.type=timestamp`. Cannot be specified when `duration.type=relative`.
    """
    trial_offer: str
    """
    The ID of the trial offer to apply to the subscription item.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsItemDiscount(TypedDict):
    coupon: NotRequired[str]
    """
    ID of the coupon to create a new discount for.
    """
    discount: NotRequired[str]
    """
    ID of an existing discount on the object (or one of its ancestors) to reuse.
    """
    discount_end: NotRequired[
        "InvoiceCreatePreviewParamsSubscriptionDetailsItemDiscountDiscountEnd"
    ]
    """
    Details to determine how long the discount should be applied for.
    """
    promotion_code: NotRequired[str]
    """
    ID of the promotion code to create a new discount for.
    """
    settings: NotRequired[
        "InvoiceCreatePreviewParamsSubscriptionDetailsItemDiscountSettings"
    ]
    """
    Settings for discount application including service period anchoring.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsItemDiscountDiscountEnd(
    TypedDict,
):
    duration: NotRequired[
        "InvoiceCreatePreviewParamsSubscriptionDetailsItemDiscountDiscountEndDuration"
    ]
    """
    Time span for the redeemed discount.
    """
    timestamp: NotRequired[int]
    """
    A precise Unix timestamp for the discount to end. Must be in the future.
    """
    type: Union[Literal["duration", "timestamp"], str]
    """
    The type of calculation made to determine when the discount ends.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsItemDiscountDiscountEndDuration(
    TypedDict,
):
    interval: Union[Literal["day", "month", "week", "year"], str]
    """
    Specifies a type of interval unit. Either `day`, `week`, `month` or `year`.
    """
    interval_count: int
    """
    The number of intervals, as an whole number greater than 0. Stripe multiplies this by the interval type to get the overall duration.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsItemDiscountSettings(
    TypedDict,
):
    service_period_anchor_config: NotRequired[
        "InvoiceCreatePreviewParamsSubscriptionDetailsItemDiscountSettingsServicePeriodAnchorConfig"
    ]
    """
    Configures service period cycle anchoring.
    """
    start_date: NotRequired[
        "Literal['current_period_end', 'current_period_start', 'now']|str"
    ]
    """
    The start date of the discount's service period when applying a coupon or promotion code with a service period duration. Defaults to `now` if omitted.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsItemDiscountSettingsServicePeriodAnchorConfig(
    TypedDict,
):
    custom: NotRequired[
        "InvoiceCreatePreviewParamsSubscriptionDetailsItemDiscountSettingsServicePeriodAnchorConfigCustom"
    ]
    """
    Anchor the service period to a custom date. Type must be `custom` to specify.
    """
    type: NotRequired[
        "Literal['custom', 'subscription_service_cycle_anchor']|str"
    ]
    """
    The type of service period anchor config. Defaults to `subscription_service_cycle_anchor` if omitted.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsItemDiscountSettingsServicePeriodAnchorConfigCustom(
    TypedDict,
):
    day_of_month: int
    """
    The day of the month the anchor should be. Ranges from 1 to 31.
    """
    hour: NotRequired[int]
    """
    The hour of the day the anchor should be. Ranges from 0 to 23.
    """
    minute: NotRequired[int]
    """
    The minute of the hour the anchor should be. Ranges from 0 to 59.
    """
    month: NotRequired[int]
    """
    The month to start full cycle periods. Ranges from 1 to 12.
    """
    second: NotRequired[int]
    """
    The second of the minute the anchor should be. Ranges from 0 to 59.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsItemPriceData(TypedDict):
    currency: str
    """
    Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
    """
    product: str
    """
    The ID of the [Product](https://docs.stripe.com/api/products) that this [Price](https://docs.stripe.com/api/prices) will belong to.
    """
    recurring: (
        "InvoiceCreatePreviewParamsSubscriptionDetailsItemPriceDataRecurring"
    )
    """
    The recurring components of a price such as `interval` and `interval_count`.
    """
    tax_behavior: NotRequired[
        "Literal['exclusive', 'inclusive', 'unspecified']|str"
    ]
    """
    Only required if a [default tax behavior](https://docs.stripe.com/tax/products-prices-tax-codes-tax-behavior#set-default-tax-behavior) was not provided in the Stripe Tax settings. Specifies whether the price is considered inclusive of taxes or exclusive of taxes. One of `inclusive`, `exclusive`, or `unspecified`. Once specified as either `inclusive` or `exclusive`, it cannot be changed.
    """
    unit_amount: NotRequired[int]
    """
    A positive integer in cents (or local equivalent) (or 0 for a free price) representing how much to charge.
    """
    unit_amount_decimal: NotRequired[Decimal]
    """
    Same as `unit_amount`, but accepts a decimal value in cents (or local equivalent) with at most 12 decimal places. Only one of `unit_amount` and `unit_amount_decimal` can be set.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsItemPriceDataRecurring(
    TypedDict,
):
    interval: Union[Literal["day", "month", "week", "year"], str]
    """
    Specifies billing frequency. Either `day`, `week`, `month` or `year`.
    """
    interval_count: NotRequired[int]
    """
    The number of intervals between subscription billings. For example, `interval=month` and `interval_count=3` bills every 3 months. Maximum of three years interval allowed (3 years, 36 months, or 156 weeks).
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsPause(TypedDict):
    bill_for: NotRequired[
        "InvoiceCreatePreviewParamsSubscriptionDetailsPauseBillFor"
    ]
    """
    Controls what to bill for when pausing the subscription.
    """
    invoicing_behavior: NotRequired[
        "Literal['invoice', 'pending_invoice_item']|str"
    ]
    """
    Determines how to handle debits and credits when pausing. Defaults to `pending_invoice_item`.
    """
    type: NotRequired["Literal['subscription']|str"]
    """
    The type of pause to apply. Defaults to `subscription`.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsPauseBillFor(TypedDict):
    outstanding_usage_through: NotRequired[
        "InvoiceCreatePreviewParamsSubscriptionDetailsPauseBillForOutstandingUsageThrough"
    ]
    """
    Controls when to bill for metered usage in the current period. Defaults to `{ type: "now" }`.
    """
    unused_time_from: NotRequired[
        "InvoiceCreatePreviewParamsSubscriptionDetailsPauseBillForUnusedTimeFrom"
    ]
    """
    Controls when to credit for unused time on licensed items. Defaults to `{ type: "now" }`.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsPauseBillForOutstandingUsageThrough(
    TypedDict,
):
    type: Union[Literal["none", "now"], str]
    """
    When to bill metered usage in the current period.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsPauseBillForUnusedTimeFrom(
    TypedDict,
):
    type: Union[Literal["item_current_period_start", "none", "now"], str]
    """
    When to credit for unused time.
    """


class InvoiceCreatePreviewParamsSubscriptionDetailsPrebilling(TypedDict):
    iterations: int
    """
    This is used to determine the number of billing cycles to prebill.
    """

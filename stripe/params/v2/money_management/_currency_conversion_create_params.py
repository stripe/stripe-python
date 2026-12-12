# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2._amount import AmountParam
from typing_extensions import Literal, NotRequired, TypedDict

_CurrencyConversionCreateParamsBase = TypedDict(
    "CurrencyConversionCreateParams",
    {"from": "CurrencyConversionCreateParamsFrom"},
)


class CurrencyConversionCreateParams(_CurrencyConversionCreateParamsBase):
    balance_type: NotRequired[Literal["financial_account", "payments"]]
    """
    The type of balance to use for the conversion. Defaults to `financial_account`.
    """
    financial_account: NotRequired[str]
    """
    The ID of the Financial Account in which the Currency Conversion should be created. Required when `balance_type` is `financial_account` (the default). Must not be provided when `balance_type` is `payments`.
    """
    fx_quote: NotRequired[str]
    """
    The ID of the [FX Quote](https://docs.stripe.com/api/fx_quotes) to use to lock the exchange rate.
    """
    to: "CurrencyConversionCreateParamsTo"
    """
    The destination currency to credit, optionally including an amount.
    """


class CurrencyConversionCreateParamsFrom(TypedDict):
    amount: NotRequired[AmountParam]
    """
    An amount specified for conversion.
    """
    currency: NotRequired[str]
    """
    Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
    """


class CurrencyConversionCreateParamsTo(TypedDict):
    amount: NotRequired[AmountParam]
    """
    An amount specified for conversion.
    """
    currency: NotRequired[str]
    """
    Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
    """

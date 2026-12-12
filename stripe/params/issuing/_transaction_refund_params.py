# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._request_options import RequestOptions
from typing import List
from typing_extensions import NotRequired, TypedDict


class TransactionRefundParams(RequestOptions):
    atm_data: NotRequired["TransactionRefundParamsAtmData"]
    """
    Details about ATM activity to simulate on the refund Transaction. Omitted or null fields fall back to the original Transaction's `atm_data`. Only allowed when the original Transaction's `merchant_data.category` is `automated_cash_disburse`.
    """
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """
    refund_amount: NotRequired[int]
    """
    The total amount to attempt to refund. This amount is in the provided currency, or defaults to the cards currency, and in the [smallest currency unit](https://docs.stripe.com/currencies#zero-decimal).
    """


class TransactionRefundParamsAtmData(TypedDict):
    location_descriptor: NotRequired[str]
    """
    The ATM location to simulate, such as a street address or branch descriptor.
    """
    name_descriptor: NotRequired[str]
    """
    The ATM institution or operator name, label, or identifier to simulate.
    """

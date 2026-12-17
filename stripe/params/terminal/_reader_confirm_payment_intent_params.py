# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._request_options import RequestOptions
from typing import List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class ReaderConfirmPaymentIntentParams(RequestOptions):
    confirm_config: NotRequired[
        "ReaderConfirmPaymentIntentParamsConfirmConfig"
    ]
    """
    Configuration overrides for this confirmation, such as surcharge settings and return URL.
    """
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """
    payment_intent: str
    """
    The ID of the PaymentIntent to confirm.
    """


class ReaderConfirmPaymentIntentParamsConfirmConfig(TypedDict):
    amount_surcharge: NotRequired[int]
    """
    Surcharge amount to use when confirming the PaymentIntent. Use `confirm_config[surcharge][amount]` instead.
    """
    return_url: NotRequired[str]
    """
    The URL to redirect your customer back to after they authenticate or cancel their payment on the payment method's app or site. If you'd prefer to redirect to a mobile application, you can alternatively supply an application URI scheme.
    """
    surcharge: NotRequired[
        "ReaderConfirmPaymentIntentParamsConfirmConfigSurcharge"
    ]
    """
    Configure surcharge related parameters for the transaction.
    """


class ReaderConfirmPaymentIntentParamsConfirmConfigSurcharge(TypedDict):
    amount: int
    """
    The surcharge amount to apply to the transaction in cents.
    """
    consent: NotRequired[
        "ReaderConfirmPaymentIntentParamsConfirmConfigSurchargeConsent"
    ]
    """
    The consent information for the surcharge.
    """


class ReaderConfirmPaymentIntentParamsConfirmConfigSurchargeConsent(TypedDict):
    collection: Union[Literal["disabled", "enabled"], str]
    """
    Whether to collect consent for surcharging.
    """
    notice: NotRequired[str]
    """
    The notice to display to the customer when collecting consent for surcharging.
    """
    simulated_result: NotRequired[
        "Literal['accepted', 'declined', 'timeout']|str"
    ]
    """
    The simulated consent result. Only available for simulated readers in a sandbox with consent collection enabled.
    """

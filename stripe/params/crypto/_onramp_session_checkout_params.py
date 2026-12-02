# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._request_options import RequestOptions
from typing import List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class OnrampSessionCheckoutParams(RequestOptions):
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """
    mandate_data: NotRequired["OnrampSessionCheckoutParamsMandateData"]
    """
    This hash contains details about the mandate to create
    """
    payment_method_options: NotRequired[
        "OnrampSessionCheckoutParamsPaymentMethodOptions"
    ]
    """
    Payment method-specific configuration for this checkout.
    """


class OnrampSessionCheckoutParamsMandateData(TypedDict):
    customer_acceptance: (
        "OnrampSessionCheckoutParamsMandateDataCustomerAcceptance"
    )
    """
    This hash contains details about the customer acceptance of the Mandate.
    """


class OnrampSessionCheckoutParamsMandateDataCustomerAcceptance(TypedDict):
    accepted_at: NotRequired[int]
    """
    The time at which the customer accepted the Mandate.
    """
    offline: NotRequired[
        "OnrampSessionCheckoutParamsMandateDataCustomerAcceptanceOffline"
    ]
    """
    If this is a Mandate accepted offline, this hash contains details about the offline acceptance.
    """
    online: NotRequired[
        "OnrampSessionCheckoutParamsMandateDataCustomerAcceptanceOnline"
    ]
    """
    If this is a Mandate accepted online, this hash contains details about the online acceptance.
    """
    type: Union[Literal["offline", "online"], str]
    """
    The type of customer acceptance information included with the Mandate. One of `online` or `offline`.
    """


class OnrampSessionCheckoutParamsMandateDataCustomerAcceptanceOffline(
    TypedDict,
):
    pass


class OnrampSessionCheckoutParamsMandateDataCustomerAcceptanceOnline(
    TypedDict
):
    ip_address: str
    """
    The IP address from which the Mandate was accepted by the customer.
    """
    user_agent: str
    """
    The user agent of the browser from which the Mandate was accepted by the customer.
    """


class OnrampSessionCheckoutParamsPaymentMethodOptions(TypedDict):
    card: NotRequired["OnrampSessionCheckoutParamsPaymentMethodOptionsCard"]
    """
    Configuration for any card payments attempted during checkout.
    """


class OnrampSessionCheckoutParamsPaymentMethodOptionsCard(TypedDict):
    network_token: NotRequired[
        "OnrampSessionCheckoutParamsPaymentMethodOptionsCardNetworkToken"
    ]
    """
    Network token specific transaction options.
    """


class OnrampSessionCheckoutParamsPaymentMethodOptionsCardNetworkToken(
    TypedDict,
):
    cryptogram: str
    """
    The cryptogram, also known as the "token authentication verification value" (TAVV).
    This value is base64-encoded and is retrieved from your Token Service
    Provider. Provide a fresh cryptogram for each new authorization attempt.
    """
    electronic_commerce_indicator: NotRequired["Literal['05', '06', '07']|str"]
    """
    The Electronic Commerce Indicator (ECI) returned by your Token Service
    Provider along with the cryptogram for Visa network tokens. When used
    alongside 3-D Secure, provide the ECI returned by your Token Service
    Provider. Required for Visa network tokens. Omit for Mastercard network tokens.
    """

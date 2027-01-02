# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from typing import List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class OutboundRouteUpdateParams(TypedDict):
    content_type: NotRequired["Literal['FORM_URLENCODED', 'JSON', 'XML']|str"]
    """
    The request and response body format.
    """
    host: NotRequired[str]
    """
    The destination hostname, without a scheme, port, path, or query string.
    """
    name: NotRequired[str]
    """
    A name for the route.
    """
    operation: NotRequired["OutboundRouteUpdateParamsOperation"]
    """
    The HTTP operation permitted by the route.
    """
    request_handling: NotRequired["OutboundRouteUpdateParamsRequestHandling"]
    """
    Replaces the entire `request_handling` configuration.
    Pass an empty object to remove the existing configuration.
    """
    response_handling: NotRequired["OutboundRouteUpdateParamsResponseHandling"]
    """
    Replaces the entire `response_handling` configuration.
    Pass an empty object or an empty `redactions` list to remove the existing configuration.
    """


class OutboundRouteUpdateParamsOperation(TypedDict):
    type: Union[Literal["POST"], str]
    """
    The HTTP method.
    """


class OutboundRouteUpdateParamsRequestHandling(TypedDict):
    injections: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjections"
    ]
    """
    Injections for the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjections(TypedDict):
    card: NotRequired["OutboundRouteUpdateParamsRequestHandlingInjectionsCard"]
    """
    Card injections.
    """
    cvc: NotRequired["OutboundRouteUpdateParamsRequestHandlingInjectionsCvc"]
    """
    CVC token injections.
    """
    network_token: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkToken"
    ]
    """
    Network token injections.
    """
    three_d_secure: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecure"
    ]
    """
    Token injections for 3D Secure.
    """
    us_bank_account: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsUsBankAccount"
    ]
    """
    US bank account injections.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsCard(TypedDict):
    cvc: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsCardCvc"
    ]
    """
    The card's CVC.
    """
    expiry_month: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsCardExpiryMonth"
    ]
    """
    The card's zero-padded expiration month.
    """
    expiry_year: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsCardExpiryYear"
    ]
    """
    The card's zero-padded expiration year.
    """
    number: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsCardNumber"
    ]
    """
    The card number.
    """
    stripe_managed_network_token: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkToken"
    ]
    """
    Stripe-managed network token injections. These take precedence over card
    injections at the same location. Stripe falls back to card details when
    it skips token injections.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsCardCvc(TypedDict):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsCardExpiryMonth(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsCardExpiryYear(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsCardNumber(TypedDict):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkToken(
    TypedDict,
):
    cryptogram: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogram"
    ]
    """
    Network token cryptogram injections.
    """
    electronic_commerce_indicator: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenElectronicCommerceIndicator"
    ]
    """
    The electronic commerce indicator.
    """
    expiry_month: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryMonth"
    ]
    """
    The network token's zero-padded expiration month.
    """
    expiry_year: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryYear"
    ]
    """
    The network token's zero-padded expiration year.
    """
    number: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenNumber"
    ]
    """
    The network token number.
    """
    require_cryptogram: NotRequired["Literal['FALSE', 'TRUE']|str"]
    """
    Whether to require a valid cryptogram. Defaults to `TRUE`.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogram(
    TypedDict,
):
    dynamic_cvc: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramDynamicCvc"
    ]
    """
    The network token's dynamic CVC.
    """
    token_cryptogram: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramTokenCryptogram"
    ]
    """
    The full-length network token cryptogram.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramDynamicCvc(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramTokenCryptogram(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenElectronicCommerceIndicator(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryMonth(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryYear(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenNumber(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsCvc(TypedDict):
    value: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsCvcValue"
    ]
    """
    The CVC.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsCvcValue(TypedDict):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkToken(
    TypedDict
):
    cryptogram: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenCryptogram"
    ]
    """
    Network token cryptogram injections.
    """
    electronic_commerce_indicator: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenElectronicCommerceIndicator"
    ]
    """
    The electronic commerce indicator.
    """
    expiry_month: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenExpiryMonth"
    ]
    """
    The network token's zero-padded expiration month.
    """
    expiry_year: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenExpiryYear"
    ]
    """
    The network token's zero-padded expiration year.
    """
    number: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenNumber"
    ]
    """
    The network token number.
    """
    require_cryptogram: NotRequired["Literal['FALSE', 'TRUE']|str"]
    """
    Whether to require a valid cryptogram. Defaults to `TRUE`.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenCryptogram(
    TypedDict,
):
    dynamic_cvc: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenCryptogramDynamicCvc"
    ]
    """
    The network token's dynamic CVC.
    """
    token_cryptogram: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenCryptogramTokenCryptogram"
    ]
    """
    The full-length network token cryptogram.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenCryptogramDynamicCvc(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenCryptogramTokenCryptogram(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenElectronicCommerceIndicator(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenExpiryMonth(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenExpiryYear(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenNumber(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecure(
    TypedDict
):
    authentication_response: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureAuthenticationResponse"
    ]
    """
    The authentication response.
    """
    cryptogram: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureCryptogram"
    ]
    """
    The cryptogram.
    """
    cryptogram_algorithm: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureCryptogramAlgorithm"
    ]
    """
    The cryptogram algorithm.
    """
    directory_response: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureDirectoryResponse"
    ]
    """
    The directory response.
    """
    ds_transaction_id: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureDsTransactionId"
    ]
    """
    The directory server's transaction identifier.
    """
    electronic_commerce_indicator: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureElectronicCommerceIndicator"
    ]
    """
    The electronic commerce indicator.
    """
    protocol_version: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureProtocolVersion"
    ]
    """
    The protocol version.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureAuthenticationResponse(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureCryptogram(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureCryptogramAlgorithm(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureDirectoryResponse(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureDsTransactionId(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureElectronicCommerceIndicator(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureProtocolVersion(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsUsBankAccount(
    TypedDict,
):
    account_number: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsUsBankAccountAccountNumber"
    ]
    """
    The bank account number.
    """
    routing_number: NotRequired[
        "OutboundRouteUpdateParamsRequestHandlingInjectionsUsBankAccountRoutingNumber"
    ]
    """
    The bank routing number.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsUsBankAccountAccountNumber(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsRequestHandlingInjectionsUsBankAccountRoutingNumber(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteUpdateParamsResponseHandling(TypedDict):
    redactions: NotRequired[
        List["OutboundRouteUpdateParamsResponseHandlingRedaction"]
    ]
    """
    Response body redactions. Omit or pass an empty list to return the response unchanged.
    """


class OutboundRouteUpdateParamsResponseHandlingRedaction(TypedDict):
    location: str
    """
    Where to redact a value in the response body.
    """

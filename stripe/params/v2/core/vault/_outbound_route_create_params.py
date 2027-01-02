# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from typing import List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class OutboundRouteCreateParams(TypedDict):
    content_type: Union[Literal["FORM_URLENCODED", "JSON", "XML"], str]
    """
    The request and response body format.
    """
    host: str
    """
    The destination hostname, without a scheme, port, path, or query string.
    """
    name: str
    """
    A name for the route.
    """
    operation: "OutboundRouteCreateParamsOperation"
    """
    The HTTP operation permitted by the route.
    """
    request_handling: NotRequired["OutboundRouteCreateParamsRequestHandling"]
    """
    Optional configuration to transform the route's requests.
    """
    response_handling: NotRequired["OutboundRouteCreateParamsResponseHandling"]
    """
    Optional configuration to transform the destination's responses.
    """


class OutboundRouteCreateParamsOperation(TypedDict):
    type: Union[Literal["POST"], str]
    """
    The HTTP method.
    """


class OutboundRouteCreateParamsRequestHandling(TypedDict):
    injections: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjections"
    ]
    """
    Injections for the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjections(TypedDict):
    card: NotRequired["OutboundRouteCreateParamsRequestHandlingInjectionsCard"]
    """
    Card injections.
    """
    cvc: NotRequired["OutboundRouteCreateParamsRequestHandlingInjectionsCvc"]
    """
    CVC token injections.
    """
    network_token: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsNetworkToken"
    ]
    """
    Network token injections.
    """
    three_d_secure: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecure"
    ]
    """
    Token injections for 3D Secure.
    """
    us_bank_account: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsUsBankAccount"
    ]
    """
    US bank account injections.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsCard(TypedDict):
    cvc: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsCardCvc"
    ]
    """
    The card's CVC.
    """
    expiry_month: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsCardExpiryMonth"
    ]
    """
    The card's zero-padded expiration month.
    """
    expiry_year: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsCardExpiryYear"
    ]
    """
    The card's zero-padded expiration year.
    """
    number: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsCardNumber"
    ]
    """
    The card number.
    """
    stripe_managed_network_token: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkToken"
    ]
    """
    Stripe-managed network token injections. These take precedence over card
    injections at the same location. Stripe falls back to card details when
    it skips token injections.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsCardCvc(TypedDict):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsCardExpiryMonth(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsCardExpiryYear(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsCardNumber(TypedDict):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkToken(
    TypedDict,
):
    cryptogram: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogram"
    ]
    """
    Network token cryptogram injections.
    """
    electronic_commerce_indicator: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenElectronicCommerceIndicator"
    ]
    """
    The electronic commerce indicator.
    """
    expiry_month: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryMonth"
    ]
    """
    The network token's zero-padded expiration month.
    """
    expiry_year: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryYear"
    ]
    """
    The network token's zero-padded expiration year.
    """
    number: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenNumber"
    ]
    """
    The network token number.
    """
    require_cryptogram: NotRequired["Literal['FALSE', 'TRUE']|str"]
    """
    Whether to require a valid cryptogram. Defaults to `TRUE`.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogram(
    TypedDict,
):
    dynamic_cvc: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramDynamicCvc"
    ]
    """
    The network token's dynamic CVC.
    """
    token_cryptogram: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramTokenCryptogram"
    ]
    """
    The full-length network token cryptogram.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramDynamicCvc(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramTokenCryptogram(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenElectronicCommerceIndicator(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryMonth(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryYear(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenNumber(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsCvc(TypedDict):
    value: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsCvcValue"
    ]
    """
    The CVC.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsCvcValue(TypedDict):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsNetworkToken(
    TypedDict
):
    cryptogram: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenCryptogram"
    ]
    """
    Network token cryptogram injections.
    """
    electronic_commerce_indicator: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenElectronicCommerceIndicator"
    ]
    """
    The electronic commerce indicator.
    """
    expiry_month: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenExpiryMonth"
    ]
    """
    The network token's zero-padded expiration month.
    """
    expiry_year: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenExpiryYear"
    ]
    """
    The network token's zero-padded expiration year.
    """
    number: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenNumber"
    ]
    """
    The network token number.
    """
    require_cryptogram: NotRequired["Literal['FALSE', 'TRUE']|str"]
    """
    Whether to require a valid cryptogram. Defaults to `TRUE`.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenCryptogram(
    TypedDict,
):
    dynamic_cvc: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenCryptogramDynamicCvc"
    ]
    """
    The network token's dynamic CVC.
    """
    token_cryptogram: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenCryptogramTokenCryptogram"
    ]
    """
    The full-length network token cryptogram.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenCryptogramDynamicCvc(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenCryptogramTokenCryptogram(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenElectronicCommerceIndicator(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenExpiryMonth(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenExpiryYear(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenNumber(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecure(
    TypedDict
):
    authentication_response: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureAuthenticationResponse"
    ]
    """
    The authentication response.
    """
    cryptogram: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureCryptogram"
    ]
    """
    The cryptogram.
    """
    cryptogram_algorithm: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureCryptogramAlgorithm"
    ]
    """
    The cryptogram algorithm.
    """
    directory_response: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureDirectoryResponse"
    ]
    """
    The directory response.
    """
    ds_transaction_id: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureDsTransactionId"
    ]
    """
    The directory server's transaction identifier.
    """
    electronic_commerce_indicator: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureElectronicCommerceIndicator"
    ]
    """
    The electronic commerce indicator.
    """
    protocol_version: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureProtocolVersion"
    ]
    """
    The protocol version.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureAuthenticationResponse(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureCryptogram(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureCryptogramAlgorithm(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureDirectoryResponse(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureDsTransactionId(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureElectronicCommerceIndicator(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureProtocolVersion(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsUsBankAccount(
    TypedDict,
):
    account_number: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsUsBankAccountAccountNumber"
    ]
    """
    The bank account number.
    """
    routing_number: NotRequired[
        "OutboundRouteCreateParamsRequestHandlingInjectionsUsBankAccountRoutingNumber"
    ]
    """
    The bank routing number.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsUsBankAccountAccountNumber(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsRequestHandlingInjectionsUsBankAccountRoutingNumber(
    TypedDict,
):
    location: str
    """
    Where to inject the value in the request body.
    """


class OutboundRouteCreateParamsResponseHandling(TypedDict):
    redactions: NotRequired[
        List["OutboundRouteCreateParamsResponseHandlingRedaction"]
    ]
    """
    Response body redactions. Omit or pass an empty list to return the response unchanged.
    """


class OutboundRouteCreateParamsResponseHandlingRedaction(TypedDict):
    location: str
    """
    Where to redact a value in the response body.
    """

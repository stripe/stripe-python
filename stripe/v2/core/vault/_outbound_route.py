# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import StripeObject
from typing import ClassVar, List, Optional, Union
from typing_extensions import Literal


class OutboundRoute(StripeObject):
    """
    An OutboundRoute configures a destination for the [outbound proxy](https://docs.stripe.com/payments/outbound-proxy),
    including where Stripe injects vaulted credentials and redacts response fields.
    """

    OBJECT_NAME: ClassVar[Literal["v2.core.vault.outbound_route"]] = (
        "v2.core.vault.outbound_route"
    )

    class Operation(StripeObject):
        type: Union[Literal["POST"], str]
        """
        The HTTP method.
        """

    class RequestHandling(StripeObject):
        class Injections(StripeObject):
            class Card(StripeObject):
                class Cvc(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                class ExpiryMonth(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                class ExpiryYear(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                class Number(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                class StripeManagedNetworkToken(StripeObject):
                    class Cryptogram(StripeObject):
                        class DynamicCvc(StripeObject):
                            location: str
                            """
                            Where to inject the value in the request body.
                            """

                        class TokenCryptogram(StripeObject):
                            location: str
                            """
                            Where to inject the value in the request body.
                            """

                        dynamic_cvc: Optional[DynamicCvc]
                        """
                        The network token's dynamic CVC.
                        """
                        token_cryptogram: Optional[TokenCryptogram]
                        """
                        The full-length network token cryptogram.
                        """
                        _inner_class_types = {
                            "dynamic_cvc": DynamicCvc,
                            "token_cryptogram": TokenCryptogram,
                        }

                    class ElectronicCommerceIndicator(StripeObject):
                        location: str
                        """
                        Where to inject the value in the request body.
                        """

                    class ExpiryMonth(StripeObject):
                        location: str
                        """
                        Where to inject the value in the request body.
                        """

                    class ExpiryYear(StripeObject):
                        location: str
                        """
                        Where to inject the value in the request body.
                        """

                    class Number(StripeObject):
                        location: str
                        """
                        Where to inject the value in the request body.
                        """

                    cryptogram: Optional[Cryptogram]
                    """
                    Network token cryptogram injections.
                    """
                    electronic_commerce_indicator: Optional[
                        ElectronicCommerceIndicator
                    ]
                    """
                    The electronic commerce indicator.
                    """
                    expiry_month: Optional[ExpiryMonth]
                    """
                    The network token's zero-padded expiration month.
                    """
                    expiry_year: Optional[ExpiryYear]
                    """
                    The network token's zero-padded expiration year.
                    """
                    number: Optional[Number]
                    """
                    The network token number.
                    """
                    require_cryptogram: Optional[
                        Union[Literal["FALSE", "TRUE"], str]
                    ]
                    """
                    Whether to require a valid cryptogram. Defaults to `TRUE`.
                    """
                    _inner_class_types = {
                        "cryptogram": Cryptogram,
                        "electronic_commerce_indicator": ElectronicCommerceIndicator,
                        "expiry_month": ExpiryMonth,
                        "expiry_year": ExpiryYear,
                        "number": Number,
                    }

                cvc: Optional[Cvc]
                """
                The card's CVC.
                """
                expiry_month: Optional[ExpiryMonth]
                """
                The card's zero-padded expiration month.
                """
                expiry_year: Optional[ExpiryYear]
                """
                The card's zero-padded expiration year.
                """
                number: Optional[Number]
                """
                The card number.
                """
                stripe_managed_network_token: Optional[
                    StripeManagedNetworkToken
                ]
                """
                Stripe-managed network token injections. These take precedence over card
                injections at the same location. Stripe falls back to card details when
                it skips token injections.
                """
                _inner_class_types = {
                    "cvc": Cvc,
                    "expiry_month": ExpiryMonth,
                    "expiry_year": ExpiryYear,
                    "number": Number,
                    "stripe_managed_network_token": StripeManagedNetworkToken,
                }

            class Cvc(StripeObject):
                class Value(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                value: Optional[Value]
                """
                The CVC.
                """
                _inner_class_types = {"value": Value}

            class NetworkToken(StripeObject):
                class Cryptogram(StripeObject):
                    class DynamicCvc(StripeObject):
                        location: str
                        """
                        Where to inject the value in the request body.
                        """

                    class TokenCryptogram(StripeObject):
                        location: str
                        """
                        Where to inject the value in the request body.
                        """

                    dynamic_cvc: Optional[DynamicCvc]
                    """
                    The network token's dynamic CVC.
                    """
                    token_cryptogram: Optional[TokenCryptogram]
                    """
                    The full-length network token cryptogram.
                    """
                    _inner_class_types = {
                        "dynamic_cvc": DynamicCvc,
                        "token_cryptogram": TokenCryptogram,
                    }

                class ElectronicCommerceIndicator(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                class ExpiryMonth(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                class ExpiryYear(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                class Number(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                cryptogram: Optional[Cryptogram]
                """
                Network token cryptogram injections.
                """
                electronic_commerce_indicator: Optional[
                    ElectronicCommerceIndicator
                ]
                """
                The electronic commerce indicator.
                """
                expiry_month: Optional[ExpiryMonth]
                """
                The network token's zero-padded expiration month.
                """
                expiry_year: Optional[ExpiryYear]
                """
                The network token's zero-padded expiration year.
                """
                number: Optional[Number]
                """
                The network token number.
                """
                require_cryptogram: Optional[
                    Union[Literal["FALSE", "TRUE"], str]
                ]
                """
                Whether to require a valid cryptogram. Defaults to `TRUE`.
                """
                _inner_class_types = {
                    "cryptogram": Cryptogram,
                    "electronic_commerce_indicator": ElectronicCommerceIndicator,
                    "expiry_month": ExpiryMonth,
                    "expiry_year": ExpiryYear,
                    "number": Number,
                }

            class ThreeDSecure(StripeObject):
                class AuthenticationResponse(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                class Cryptogram(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                class CryptogramAlgorithm(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                class DirectoryResponse(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                class DsTransactionId(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                class ElectronicCommerceIndicator(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                class ProtocolVersion(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                authentication_response: Optional[AuthenticationResponse]
                """
                The authentication response.
                """
                cryptogram: Optional[Cryptogram]
                """
                The cryptogram.
                """
                cryptogram_algorithm: Optional[CryptogramAlgorithm]
                """
                The cryptogram algorithm.
                """
                directory_response: Optional[DirectoryResponse]
                """
                The directory response.
                """
                ds_transaction_id: Optional[DsTransactionId]
                """
                The directory server's transaction identifier.
                """
                electronic_commerce_indicator: Optional[
                    ElectronicCommerceIndicator
                ]
                """
                The electronic commerce indicator.
                """
                protocol_version: Optional[ProtocolVersion]
                """
                The protocol version.
                """
                _inner_class_types = {
                    "authentication_response": AuthenticationResponse,
                    "cryptogram": Cryptogram,
                    "cryptogram_algorithm": CryptogramAlgorithm,
                    "directory_response": DirectoryResponse,
                    "ds_transaction_id": DsTransactionId,
                    "electronic_commerce_indicator": ElectronicCommerceIndicator,
                    "protocol_version": ProtocolVersion,
                }

            class UsBankAccount(StripeObject):
                class AccountNumber(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                class RoutingNumber(StripeObject):
                    location: str
                    """
                    Where to inject the value in the request body.
                    """

                account_number: Optional[AccountNumber]
                """
                The bank account number.
                """
                routing_number: Optional[RoutingNumber]
                """
                The bank routing number.
                """
                _inner_class_types = {
                    "account_number": AccountNumber,
                    "routing_number": RoutingNumber,
                }

            card: Optional[Card]
            """
            Card injections.
            """
            cvc: Optional[Cvc]
            """
            CVC token injections.
            """
            network_token: Optional[NetworkToken]
            """
            Network token injections.
            """
            three_d_secure: Optional[ThreeDSecure]
            """
            Token injections for 3D Secure.
            """
            us_bank_account: Optional[UsBankAccount]
            """
            US bank account injections.
            """
            _inner_class_types = {
                "card": Card,
                "cvc": Cvc,
                "network_token": NetworkToken,
                "three_d_secure": ThreeDSecure,
                "us_bank_account": UsBankAccount,
            }

        injections: Optional[Injections]
        """
        Injections for the request body.
        """
        _inner_class_types = {"injections": Injections}

    class ResponseHandling(StripeObject):
        class Redaction(StripeObject):
            location: str
            """
            Where to redact a value in the response body.
            """

        redactions: Optional[List[Redaction]]
        """
        Response body redactions. Omit or pass an empty list to return the response unchanged.
        """
        _inner_class_types = {"redactions": Redaction}

    content_type: Union[Literal["FORM_URLENCODED", "JSON", "XML"], str]
    """
    The request and response body format.
    """
    created: str
    """
    Created timestamp.
    """
    host: str
    """
    The destination hostname, without a scheme, port, path, or query string.
    """
    id: str
    """
    Unique identifier for the route.
    """
    livemode: bool
    """
    Has the value `true` if the object exists in live mode or the value `false` if the object exists in test mode.
    """
    name: str
    """
    A name for the route.
    """
    object: Literal["v2.core.vault.outbound_route"]
    """
    String representing the object's type. Objects of the same type share the same value of the object field.
    """
    operation: Operation
    """
    The HTTP operation permitted by the route.
    """
    proxy_url: str
    """
    The Stripe-generated URL for making outbound requests through this route.
    """
    request_handling: Optional[RequestHandling]
    """
    Optional configuration to transform the route's requests.
    """
    response_handling: Optional[ResponseHandling]
    """
    Optional configuration to transform the destination's responses.
    """
    _inner_class_types = {
        "operation": Operation,
        "request_handling": RequestHandling,
        "response_handling": ResponseHandling,
    }

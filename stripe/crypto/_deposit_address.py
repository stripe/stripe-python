# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._createable_api_resource import CreateableAPIResource
from stripe._list_object import ListObject
from stripe._listable_api_resource import ListableAPIResource
from stripe._stripe_object import StripeObject, UntypedStripeObject
from typing import ClassVar, List, Optional, Union, cast
from typing_extensions import Literal, Unpack, TYPE_CHECKING

if TYPE_CHECKING:
    from stripe.params.crypto._deposit_address_create_params import (
        DepositAddressCreateParams,
    )
    from stripe.params.crypto._deposit_address_list_params import (
        DepositAddressListParams,
    )
    from stripe.params.crypto._deposit_address_retrieve_params import (
        DepositAddressRetrieveParams,
    )


class DepositAddress(
    CreateableAPIResource["DepositAddress"],
    ListableAPIResource["DepositAddress"],
):
    """
    A crypto deposit address is a blockchain address that can be used by a merchant for deposit mode crypto payments.

    Related guide: [Machine payments](https://docs.stripe.com/payments/machine)
    """

    OBJECT_NAME: ClassVar[Literal["crypto.deposit_address"]] = (
        "crypto.deposit_address"
    )

    class SupportedToken(StripeObject):
        token_contract_address: str
        """
        The on-chain contract address for the supported token currency on this specific network.
        """
        token_currency: Union[Literal["ousd", "phantom_cash", "usdc"], str]
        """
        The supported token currency. Supported token currencies include: `usdc`.
        """

    address: str
    """
    The on-chain address where funds can be received.
    """
    created: int
    """
    Time at which the object was created. Measured in seconds since the Unix epoch.
    """
    customer: Optional[str]
    """
    If set, this deposit address is scoped to a [Customer](https://docs.stripe.com/api/customers/object) and can only receive funds from that customer. Otherwise, this deposit address can receive funds from any customer.
    """
    id: str
    """
    Unique identifier for the object.
    """
    livemode: bool
    """
    If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.
    """
    metadata: UntypedStripeObject[str]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an object. This can be useful for storing additional information about the object in a structured format.
    """
    network: Literal["base", "solana", "tempo"]
    """
    The blockchain network where this address can accept funds.
    """
    object: Literal["crypto.deposit_address"]
    """
    String representing the object's type. Objects of the same type share the same value.
    """
    supported_tokens: List[SupportedToken]
    """
    The tokens that can be sent to this deposit address on its network.
    """

    @classmethod
    def create(
        cls, **params: Unpack["DepositAddressCreateParams"]
    ) -> "DepositAddress":
        """
        Creates a new crypto deposit address for the authenticated merchant on the specified network.
        The returned address can be used across multiple PaymentIntents.
        """
        return cast(
            "DepositAddress",
            cls._static_request(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    @classmethod
    async def create_async(
        cls, **params: Unpack["DepositAddressCreateParams"]
    ) -> "DepositAddress":
        """
        Creates a new crypto deposit address for the authenticated merchant on the specified network.
        The returned address can be used across multiple PaymentIntents.
        """
        return cast(
            "DepositAddress",
            await cls._static_request_async(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    @classmethod
    def list(
        cls, **params: Unpack["DepositAddressListParams"]
    ) -> ListObject["DepositAddress"]:
        """
        Lists crypto deposit addresses for the authenticated merchant.
        Supports cursor-based pagination and optional filtering by customer, network, or on-chain address.
        """
        result = cls._static_request(
            "get",
            cls.class_url(),
            params=params,
        )
        if not isinstance(result, ListObject):
            raise TypeError(
                "Expected list object from API, got %s"
                % (type(result).__name__)
            )

        return result

    @classmethod
    async def list_async(
        cls, **params: Unpack["DepositAddressListParams"]
    ) -> ListObject["DepositAddress"]:
        """
        Lists crypto deposit addresses for the authenticated merchant.
        Supports cursor-based pagination and optional filtering by customer, network, or on-chain address.
        """
        result = await cls._static_request_async(
            "get",
            cls.class_url(),
            params=params,
        )
        if not isinstance(result, ListObject):
            raise TypeError(
                "Expected list object from API, got %s"
                % (type(result).__name__)
            )

        return result

    @classmethod
    def retrieve(
        cls, id: str, **params: Unpack["DepositAddressRetrieveParams"]
    ) -> "DepositAddress":
        """
        Retrieves the details of an existing crypto deposit address by ID.
        """
        instance = cls(id, **params)
        instance.refresh()
        return instance

    @classmethod
    async def retrieve_async(
        cls, id: str, **params: Unpack["DepositAddressRetrieveParams"]
    ) -> "DepositAddress":
        """
        Retrieves the details of an existing crypto deposit address by ID.
        """
        instance = cls(id, **params)
        await instance.refresh_async()
        return instance

    @classmethod
    def class_url(cls):
        return "/v1/crypto/deposit_addresses"

    _inner_class_types = {"supported_tokens": SupportedToken}

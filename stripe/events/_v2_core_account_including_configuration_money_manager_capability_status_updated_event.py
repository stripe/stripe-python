# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._api_mode import ApiMode
from stripe._stripe_object import StripeObject
from stripe._stripe_response import StripeResponse
from stripe._util import get_api_mode
from stripe.v2.core._event import Event, EventNotification, RelatedObject
from typing import Any, Dict, Optional, Union, cast
from typing_extensions import Literal, TYPE_CHECKING, override

if TYPE_CHECKING:
    from stripe._api_requestor import _APIRequestor
    from stripe._stripe_client import StripeClient
    from stripe.v2.core._account import Account


class V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEventNotification(
    EventNotification,
):
    LOOKUP_TYPE = "v2.core.account[configuration.money_manager].capability_status_updated"
    type: Literal[
        "v2.core.account[configuration.money_manager].capability_status_updated"
    ]
    related_object: RelatedObject

    def __init__(
        self, parsed_body: Dict[str, Any], client: "StripeClient"
    ) -> None:
        super().__init__(
            parsed_body,
            client,
        )
        self.related_object = RelatedObject(parsed_body["related_object"])

    @override
    def fetch_event(
        self,
    ) -> "V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEvent":
        return cast(
            "V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEvent",
            super().fetch_event(),
        )

    def fetch_related_object(self) -> "Account":
        response = self._client.raw_request(
            "get",
            self.related_object.url,
            stripe_context=self.context,
            headers={"Stripe-Request-Trigger": f"event={self.id}"},
            usage=["fetch_related_object"],
        )
        return cast(
            "Account",
            self._client.deserialize(
                response,
                api_mode=get_api_mode(self.related_object.url),
            ),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEvent":
        return cast(
            "V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEvent",
            await super().fetch_event_async(),
        )

    async def fetch_related_object_async(self) -> "Account":
        response = await self._client.raw_request_async(
            "get",
            self.related_object.url,
            stripe_context=self.context,
            headers={"Stripe-Request-Trigger": f"event={self.id}"},
            usage=["fetch_related_object"],
        )
        return cast(
            "Account",
            self._client.deserialize(
                response,
                api_mode=get_api_mode(self.related_object.url),
            ),
        )


class V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEvent(
    Event,
):
    LOOKUP_TYPE = "v2.core.account[configuration.money_manager].capability_status_updated"
    type: Literal[
        "v2.core.account[configuration.money_manager].capability_status_updated"
    ]

    class V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEventData(
        StripeObject,
    ):
        updated_capability: Union[
            Literal[
                "business_custodial_storage.inbound.ousd",
                "business_custodial_storage.inbound.usdc",
                "business_custodial_storage.outbound.ousd",
                "business_custodial_storage.outbound.usdc",
                "business_demand_deposit_account_fifth_third_storage.inbound.usd",
                "business_demand_deposit_account_fifth_third_storage.outbound.usd",
                "business_storage.inbound.cad",
                "business_storage.inbound.chf",
                "business_storage.inbound.czk",
                "business_storage.inbound.eur",
                "business_storage.inbound.gbp",
                "business_storage.inbound.hkd",
                "business_storage.inbound.huf",
                "business_storage.inbound.jpy",
                "business_storage.inbound.nok",
                "business_storage.inbound.ousd",
                "business_storage.inbound.pln",
                "business_storage.inbound.ron",
                "business_storage.inbound.sek",
                "business_storage.inbound.usd",
                "business_storage.inbound.usdc",
                "business_storage.inbound.zar",
                "business_storage.outbound.cad",
                "business_storage.outbound.chf",
                "business_storage.outbound.czk",
                "business_storage.outbound.eur",
                "business_storage.outbound.gbp",
                "business_storage.outbound.hkd",
                "business_storage.outbound.huf",
                "business_storage.outbound.jpy",
                "business_storage.outbound.nok",
                "business_storage.outbound.ousd",
                "business_storage.outbound.pln",
                "business_storage.outbound.ron",
                "business_storage.outbound.sek",
                "business_storage.outbound.usd",
                "business_storage.outbound.usdc",
                "business_storage.outbound.zar",
                "consumer_storage.inbound.eur",
                "consumer_storage.inbound.gbp",
                "consumer_storage.inbound.usd",
                "consumer_storage.inbound.usdc",
                "consumer_storage.outbound.eur",
                "consumer_storage.outbound.gbp",
                "consumer_storage.outbound.usd",
                "consumer_storage.outbound.usdc",
                "inbound_fundings.paper_checks",
                "inbound_transfers.bank_accounts",
                "outbound_payments.bank_accounts",
                "outbound_payments.cards",
                "outbound_payments.crypto_wallets",
                "outbound_payments.financial_accounts",
                "outbound_payments.offramp.bank_accounts.brl",
                "outbound_payments.offramp.bank_accounts.cop",
                "outbound_payments.offramp.bank_accounts.eur",
                "outbound_payments.offramp.bank_accounts.gbp",
                "outbound_payments.offramp.bank_accounts.mxn",
                "outbound_payments.offramp.bank_accounts.usd",
                "outbound_payments.onramp.crypto_wallets.brl",
                "outbound_payments.onramp.crypto_wallets.cop",
                "outbound_payments.onramp.crypto_wallets.eur",
                "outbound_payments.onramp.crypto_wallets.gbp",
                "outbound_payments.onramp.crypto_wallets.mxn",
                "outbound_payments.onramp.crypto_wallets.usd",
                "outbound_payments.paper_checks",
                "outbound_transfers.bank_accounts",
                "outbound_transfers.crypto_wallets",
                "outbound_transfers.financial_accounts",
                "outbound_transfers.offramp.bank_accounts.brl",
                "outbound_transfers.offramp.bank_accounts.cop",
                "outbound_transfers.offramp.bank_accounts.eur",
                "outbound_transfers.offramp.bank_accounts.gbp",
                "outbound_transfers.offramp.bank_accounts.mxn",
                "outbound_transfers.offramp.bank_accounts.usd",
                "outbound_transfers.onramp.crypto_wallets.brl",
                "outbound_transfers.onramp.crypto_wallets.cop",
                "outbound_transfers.onramp.crypto_wallets.eur",
                "outbound_transfers.onramp.crypto_wallets.gbp",
                "outbound_transfers.onramp.crypto_wallets.mxn",
                "outbound_transfers.onramp.crypto_wallets.usd",
                "received_credits.bank_accounts",
                "received_credits.crypto_wallets",
                "received_credits.offramp.bank_accounts.brl",
                "received_credits.offramp.bank_accounts.cop",
                "received_credits.offramp.bank_accounts.eur",
                "received_credits.offramp.bank_accounts.gbp",
                "received_credits.offramp.bank_accounts.mxn",
                "received_credits.offramp.bank_accounts.usd",
                "received_credits.onramp.crypto_wallets.brl",
                "received_credits.onramp.crypto_wallets.cop",
                "received_credits.onramp.crypto_wallets.eur",
                "received_credits.onramp.crypto_wallets.gbp",
                "received_credits.onramp.crypto_wallets.mxn",
                "received_credits.onramp.crypto_wallets.usd",
                "received_debits.bank_accounts",
            ],
            str,
        ]
        """
        Open Enum. The capability which had its status updated.
        """

    data: V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEventData
    """
    Data for the v2.core.account[configuration.money_manager].capability_status_updated event
    """

    @classmethod
    def _construct_from(
        cls,
        *,
        values: Dict[str, Any],
        last_response: Optional[StripeResponse] = None,
        requestor: "_APIRequestor",
        api_mode: ApiMode,
    ) -> "V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEvent":
        evt = super()._construct_from(
            values=values,
            last_response=last_response,
            requestor=requestor,
            api_mode=api_mode,
        )
        if hasattr(evt, "data"):
            evt.data = V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEvent.V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEventData._construct_from(
                values=evt.data,
                last_response=last_response,
                requestor=requestor,
                api_mode=api_mode,
            )
        return evt

    class RelatedObject(StripeObject):
        id: str
        """
        Unique identifier for the object relevant to the event.
        """
        type: str
        """
        Type of the object relevant to the event.
        """
        url: str
        """
        URL to retrieve the resource.
        """

    related_object: RelatedObject
    """
    Object containing the reference to API resource relevant to the event
    """

    def fetch_related_object(self) -> "Account":
        """
        Retrieves the related object from the API. Makes an API request on every call.
        """
        return cast(
            "Account",
            self._requestor.request(
                "get",
                self.related_object.url,
                base_address="api",
                options={
                    "stripe_context": self.context,
                    "headers": {"Stripe-Request-Trigger": f"event={self.id}"},
                },
            ),
        )

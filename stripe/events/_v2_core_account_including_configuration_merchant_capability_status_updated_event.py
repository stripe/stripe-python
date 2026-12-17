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


class V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEventNotification(
    EventNotification,
):
    LOOKUP_TYPE = (
        "v2.core.account[configuration.merchant].capability_status_updated"
    )
    type: Literal[
        "v2.core.account[configuration.merchant].capability_status_updated"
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
    ) -> "V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent":
        return cast(
            "V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent",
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
    ) -> "V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent":
        return cast(
            "V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent",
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


class V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent(
    Event,
):
    LOOKUP_TYPE = (
        "v2.core.account[configuration.merchant].capability_status_updated"
    )
    type: Literal[
        "v2.core.account[configuration.merchant].capability_status_updated"
    ]

    class V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEventData(
        StripeObject,
    ):
        updated_capability: Union[
            Literal[
                "ach_debit_payments",
                "acss_debit_payments",
                "affirm_payments",
                "afterpay_clearpay_payments",
                "alipay_payments",
                "alma_payments",
                "amazon_pay_payments",
                "au_becs_debit_payments",
                "bacs_debit_payments",
                "bancontact_payments",
                "billie_payments",
                "blik_payments",
                "blik_recurring_payments",
                "boleto_payments",
                "card_payments",
                "cartes_bancaires_payments",
                "cashapp_payments",
                "eps_payments",
                "fpx_payments",
                "gb_bank_transfer_payments",
                "grabpay_payments",
                "ideal_payments",
                "jcb_payments",
                "jp_bank_transfer_payments",
                "kakao_pay_payments",
                "klarna_payments",
                "konbini_payments",
                "kr_card_payments",
                "link_payments",
                "mb_way_payments",
                "mobilepay_payments",
                "momo_payments",
                "multibanco_payments",
                "mx_bank_transfer_payments",
                "naver_pay_payments",
                "nz_bank_account_becs_debit_payments",
                "oxxo_payments",
                "p24_payments",
                "payco_payments",
                "payment_instruction",
                "paynow_payments",
                "stripe_balance.payouts",
                "paypay_payments",
                "pay_by_bank_payments",
                "pix_payments",
                "promptpay_payments",
                "revolut_pay_payments",
                "samsung_pay_payments",
                "satispay_payments",
                "scalapay_payments",
                "sepa_bank_transfer_payments",
                "sepa_debit_payments",
                "sequra_payments",
                "sunbit_payments",
                "swish_payments",
                "touch_n_go_payments",
                "truemoney_payments",
                "twint_payments",
                "upi_payments",
                "us_bank_transfer_payments",
                "vipps_payments",
                "wechat_pay_mobile_web_payments",
                "wechat_pay_payments",
                "wero_payments",
                "zip_payments",
            ],
            str,
        ]
        """
        Open Enum. The capability which had its status updated.
        """

    data: V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEventData
    """
    Data for the v2.core.account[configuration.merchant].capability_status_updated event
    """

    @classmethod
    def _construct_from(
        cls,
        *,
        values: Dict[str, Any],
        last_response: Optional[StripeResponse] = None,
        requestor: "_APIRequestor",
        api_mode: ApiMode,
    ) -> "V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent":
        evt = super()._construct_from(
            values=values,
            last_response=last_response,
            requestor=requestor,
            api_mode=api_mode,
        )
        if hasattr(evt, "data"):
            evt.data = V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent.V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEventData._construct_from(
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

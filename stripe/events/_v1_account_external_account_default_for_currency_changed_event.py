# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1AccountExternalAccountDefaultForCurrencyChangedEventNotification(
    EventNotification,
):
    LOOKUP_TYPE = "v1.account.external_account.default_for_currency_changed"
    type: Literal["v1.account.external_account.default_for_currency_changed"]

    @override
    def fetch_event(
        self,
    ) -> "V1AccountExternalAccountDefaultForCurrencyChangedEvent":
        return cast(
            "V1AccountExternalAccountDefaultForCurrencyChangedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1AccountExternalAccountDefaultForCurrencyChangedEvent":
        return cast(
            "V1AccountExternalAccountDefaultForCurrencyChangedEvent",
            await super().fetch_event_async(),
        )


class V1AccountExternalAccountDefaultForCurrencyChangedEvent(Event):
    LOOKUP_TYPE = "v1.account.external_account.default_for_currency_changed"
    type: Literal["v1.account.external_account.default_for_currency_changed"]

# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1AccountExternalAccountPayoutMethodAddedEventNotification(
    EventNotification,
):
    LOOKUP_TYPE = "v1.account.external_account.payout_method_added"
    type: Literal["v1.account.external_account.payout_method_added"]

    @override
    def fetch_event(self) -> "V1AccountExternalAccountPayoutMethodAddedEvent":
        return cast(
            "V1AccountExternalAccountPayoutMethodAddedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1AccountExternalAccountPayoutMethodAddedEvent":
        return cast(
            "V1AccountExternalAccountPayoutMethodAddedEvent",
            await super().fetch_event_async(),
        )


class V1AccountExternalAccountPayoutMethodAddedEvent(Event):
    LOOKUP_TYPE = "v1.account.external_account.payout_method_added"
    type: Literal["v1.account.external_account.payout_method_added"]

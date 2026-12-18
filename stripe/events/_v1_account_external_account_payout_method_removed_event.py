# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1AccountExternalAccountPayoutMethodRemovedEventNotification(
    EventNotification,
):
    LOOKUP_TYPE = "v1.account.external_account.payout_method_removed"
    type: Literal["v1.account.external_account.payout_method_removed"]

    @override
    def fetch_event(
        self,
    ) -> "V1AccountExternalAccountPayoutMethodRemovedEvent":
        return cast(
            "V1AccountExternalAccountPayoutMethodRemovedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1AccountExternalAccountPayoutMethodRemovedEvent":
        return cast(
            "V1AccountExternalAccountPayoutMethodRemovedEvent",
            await super().fetch_event_async(),
        )


class V1AccountExternalAccountPayoutMethodRemovedEvent(Event):
    LOOKUP_TYPE = "v1.account.external_account.payout_method_removed"
    type: Literal["v1.account.external_account.payout_method_removed"]

# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1AccountExternalAccountErroredEventNotification(EventNotification):
    LOOKUP_TYPE = "v1.account.external_account.errored"
    type: Literal["v1.account.external_account.errored"]

    @override
    def fetch_event(self) -> "V1AccountExternalAccountErroredEvent":
        return cast(
            "V1AccountExternalAccountErroredEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1AccountExternalAccountErroredEvent":
        return cast(
            "V1AccountExternalAccountErroredEvent",
            await super().fetch_event_async(),
        )


class V1AccountExternalAccountErroredEvent(Event):
    LOOKUP_TYPE = "v1.account.external_account.errored"
    type: Literal["v1.account.external_account.errored"]

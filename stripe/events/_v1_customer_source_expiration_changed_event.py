# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1CustomerSourceExpirationChangedEventNotification(EventNotification):
    LOOKUP_TYPE = "v1.customer.source.expiration_changed"
    type: Literal["v1.customer.source.expiration_changed"]

    @override
    def fetch_event(self) -> "V1CustomerSourceExpirationChangedEvent":
        return cast(
            "V1CustomerSourceExpirationChangedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1CustomerSourceExpirationChangedEvent":
        return cast(
            "V1CustomerSourceExpirationChangedEvent",
            await super().fetch_event_async(),
        )


class V1CustomerSourceExpirationChangedEvent(Event):
    LOOKUP_TYPE = "v1.customer.source.expiration_changed"
    type: Literal["v1.customer.source.expiration_changed"]

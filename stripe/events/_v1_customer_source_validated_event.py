# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1CustomerSourceValidatedEventNotification(EventNotification):
    LOOKUP_TYPE = "v1.customer.source.validated"
    type: Literal["v1.customer.source.validated"]

    @override
    def fetch_event(self) -> "V1CustomerSourceValidatedEvent":
        return cast(
            "V1CustomerSourceValidatedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(self) -> "V1CustomerSourceValidatedEvent":
        return cast(
            "V1CustomerSourceValidatedEvent",
            await super().fetch_event_async(),
        )


class V1CustomerSourceValidatedEvent(Event):
    LOOKUP_TYPE = "v1.customer.source.validated"
    type: Literal["v1.customer.source.validated"]

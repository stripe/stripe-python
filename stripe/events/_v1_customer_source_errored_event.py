# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1CustomerSourceErroredEventNotification(EventNotification):
    LOOKUP_TYPE = "v1.customer.source.errored"
    type: Literal["v1.customer.source.errored"]

    @override
    def fetch_event(self) -> "V1CustomerSourceErroredEvent":
        return cast(
            "V1CustomerSourceErroredEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(self) -> "V1CustomerSourceErroredEvent":
        return cast(
            "V1CustomerSourceErroredEvent",
            await super().fetch_event_async(),
        )


class V1CustomerSourceErroredEvent(Event):
    LOOKUP_TYPE = "v1.customer.source.errored"
    type: Literal["v1.customer.source.errored"]

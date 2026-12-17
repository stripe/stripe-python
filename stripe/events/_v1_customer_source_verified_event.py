# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1CustomerSourceVerifiedEventNotification(EventNotification):
    LOOKUP_TYPE = "v1.customer.source.verified"
    type: Literal["v1.customer.source.verified"]

    @override
    def fetch_event(self) -> "V1CustomerSourceVerifiedEvent":
        return cast(
            "V1CustomerSourceVerifiedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(self) -> "V1CustomerSourceVerifiedEvent":
        return cast(
            "V1CustomerSourceVerifiedEvent",
            await super().fetch_event_async(),
        )


class V1CustomerSourceVerifiedEvent(Event):
    LOOKUP_TYPE = "v1.customer.source.verified"
    type: Literal["v1.customer.source.verified"]

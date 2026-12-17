# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1CustomerSourceVerificationFailedEventNotification(EventNotification):
    LOOKUP_TYPE = "v1.customer.source.verification_failed"
    type: Literal["v1.customer.source.verification_failed"]

    @override
    def fetch_event(self) -> "V1CustomerSourceVerificationFailedEvent":
        return cast(
            "V1CustomerSourceVerificationFailedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1CustomerSourceVerificationFailedEvent":
        return cast(
            "V1CustomerSourceVerificationFailedEvent",
            await super().fetch_event_async(),
        )


class V1CustomerSourceVerificationFailedEvent(Event):
    LOOKUP_TYPE = "v1.customer.source.verification_failed"
    type: Literal["v1.customer.source.verification_failed"]

# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1SourceTransactionPendingEventNotification(EventNotification):
    LOOKUP_TYPE = "v1.source.transaction.pending"
    type: Literal["v1.source.transaction.pending"]

    @override
    def fetch_event(self) -> "V1SourceTransactionPendingEvent":
        return cast(
            "V1SourceTransactionPendingEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(self) -> "V1SourceTransactionPendingEvent":
        return cast(
            "V1SourceTransactionPendingEvent",
            await super().fetch_event_async(),
        )


class V1SourceTransactionPendingEvent(Event):
    LOOKUP_TYPE = "v1.source.transaction.pending"
    type: Literal["v1.source.transaction.pending"]

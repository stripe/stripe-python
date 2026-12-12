# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1SourceTransactionFailedEventNotification(EventNotification):
    LOOKUP_TYPE = "v1.source.transaction.failed"
    type: Literal["v1.source.transaction.failed"]

    @override
    def fetch_event(self) -> "V1SourceTransactionFailedEvent":
        return cast(
            "V1SourceTransactionFailedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(self) -> "V1SourceTransactionFailedEvent":
        return cast(
            "V1SourceTransactionFailedEvent",
            await super().fetch_event_async(),
        )


class V1SourceTransactionFailedEvent(Event):
    LOOKUP_TYPE = "v1.source.transaction.failed"
    type: Literal["v1.source.transaction.failed"]

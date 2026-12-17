# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1SourceTransactionSucceededEventNotification(EventNotification):
    LOOKUP_TYPE = "v1.source.transaction.succeeded"
    type: Literal["v1.source.transaction.succeeded"]

    @override
    def fetch_event(self) -> "V1SourceTransactionSucceededEvent":
        return cast(
            "V1SourceTransactionSucceededEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(self) -> "V1SourceTransactionSucceededEvent":
        return cast(
            "V1SourceTransactionSucceededEvent",
            await super().fetch_event_async(),
        )


class V1SourceTransactionSucceededEvent(Event):
    LOOKUP_TYPE = "v1.source.transaction.succeeded"
    type: Literal["v1.source.transaction.succeeded"]

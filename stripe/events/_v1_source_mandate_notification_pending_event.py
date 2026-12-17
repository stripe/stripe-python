# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1SourceMandateNotificationPendingEventNotification(EventNotification):
    LOOKUP_TYPE = "v1.source.mandate_notification.pending"
    type: Literal["v1.source.mandate_notification.pending"]

    @override
    def fetch_event(self) -> "V1SourceMandateNotificationPendingEvent":
        return cast(
            "V1SourceMandateNotificationPendingEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1SourceMandateNotificationPendingEvent":
        return cast(
            "V1SourceMandateNotificationPendingEvent",
            await super().fetch_event_async(),
        )


class V1SourceMandateNotificationPendingEvent(Event):
    LOOKUP_TYPE = "v1.source.mandate_notification.pending"
    type: Literal["v1.source.mandate_notification.pending"]

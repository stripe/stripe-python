# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1SourceMandateNotificationSubmittedEventNotification(EventNotification):
    LOOKUP_TYPE = "v1.source.mandate_notification.submitted"
    type: Literal["v1.source.mandate_notification.submitted"]

    @override
    def fetch_event(self) -> "V1SourceMandateNotificationSubmittedEvent":
        return cast(
            "V1SourceMandateNotificationSubmittedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1SourceMandateNotificationSubmittedEvent":
        return cast(
            "V1SourceMandateNotificationSubmittedEvent",
            await super().fetch_event_async(),
        )


class V1SourceMandateNotificationSubmittedEvent(Event):
    LOOKUP_TYPE = "v1.source.mandate_notification.submitted"
    type: Literal["v1.source.mandate_notification.submitted"]

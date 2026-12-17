# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1ReserveHoldReleaseScheduleChangedEventNotification(EventNotification):
    LOOKUP_TYPE = "v1.reserve.hold.release_schedule_changed"
    type: Literal["v1.reserve.hold.release_schedule_changed"]

    @override
    def fetch_event(self) -> "V1ReserveHoldReleaseScheduleChangedEvent":
        return cast(
            "V1ReserveHoldReleaseScheduleChangedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1ReserveHoldReleaseScheduleChangedEvent":
        return cast(
            "V1ReserveHoldReleaseScheduleChangedEvent",
            await super().fetch_event_async(),
        )


class V1ReserveHoldReleaseScheduleChangedEvent(Event):
    LOOKUP_TYPE = "v1.reserve.hold.release_schedule_changed"
    type: Literal["v1.reserve.hold.release_schedule_changed"]

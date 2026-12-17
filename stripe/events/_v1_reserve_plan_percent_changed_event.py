# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1ReservePlanPercentChangedEventNotification(EventNotification):
    LOOKUP_TYPE = "v1.reserve.plan.percent_changed"
    type: Literal["v1.reserve.plan.percent_changed"]

    @override
    def fetch_event(self) -> "V1ReservePlanPercentChangedEvent":
        return cast(
            "V1ReservePlanPercentChangedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(self) -> "V1ReservePlanPercentChangedEvent":
        return cast(
            "V1ReservePlanPercentChangedEvent",
            await super().fetch_event_async(),
        )


class V1ReservePlanPercentChangedEvent(Event):
    LOOKUP_TYPE = "v1.reserve.plan.percent_changed"
    type: Literal["v1.reserve.plan.percent_changed"]

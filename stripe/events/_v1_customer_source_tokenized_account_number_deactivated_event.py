# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1CustomerSourceTokenizedAccountNumberDeactivatedEventNotification(
    EventNotification,
):
    LOOKUP_TYPE = "v1.customer.source.tokenized_account_number_deactivated"
    type: Literal["v1.customer.source.tokenized_account_number_deactivated"]

    @override
    def fetch_event(
        self,
    ) -> "V1CustomerSourceTokenizedAccountNumberDeactivatedEvent":
        return cast(
            "V1CustomerSourceTokenizedAccountNumberDeactivatedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1CustomerSourceTokenizedAccountNumberDeactivatedEvent":
        return cast(
            "V1CustomerSourceTokenizedAccountNumberDeactivatedEvent",
            await super().fetch_event_async(),
        )


class V1CustomerSourceTokenizedAccountNumberDeactivatedEvent(Event):
    LOOKUP_TYPE = "v1.customer.source.tokenized_account_number_deactivated"
    type: Literal["v1.customer.source.tokenized_account_number_deactivated"]

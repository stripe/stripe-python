# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1PaymentAttemptRecordEntryInitiatedEventNotification(EventNotification):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.initiated"
    type: Literal["v1.payment_attempt_record_entry.initiated"]

    @override
    def fetch_event(self) -> "V1PaymentAttemptRecordEntryInitiatedEvent":
        return cast(
            "V1PaymentAttemptRecordEntryInitiatedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1PaymentAttemptRecordEntryInitiatedEvent":
        return cast(
            "V1PaymentAttemptRecordEntryInitiatedEvent",
            await super().fetch_event_async(),
        )


class V1PaymentAttemptRecordEntryInitiatedEvent(Event):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.initiated"
    type: Literal["v1.payment_attempt_record_entry.initiated"]

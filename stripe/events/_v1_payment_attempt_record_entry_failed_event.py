# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1PaymentAttemptRecordEntryFailedEventNotification(EventNotification):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.failed"
    type: Literal["v1.payment_attempt_record_entry.failed"]

    @override
    def fetch_event(self) -> "V1PaymentAttemptRecordEntryFailedEvent":
        return cast(
            "V1PaymentAttemptRecordEntryFailedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1PaymentAttemptRecordEntryFailedEvent":
        return cast(
            "V1PaymentAttemptRecordEntryFailedEvent",
            await super().fetch_event_async(),
        )


class V1PaymentAttemptRecordEntryFailedEvent(Event):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.failed"
    type: Literal["v1.payment_attempt_record_entry.failed"]

# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1PaymentAttemptRecordEntryCaptureInitiatedEventNotification(
    EventNotification,
):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.capture_initiated"
    type: Literal["v1.payment_attempt_record_entry.capture_initiated"]

    @override
    def fetch_event(
        self,
    ) -> "V1PaymentAttemptRecordEntryCaptureInitiatedEvent":
        return cast(
            "V1PaymentAttemptRecordEntryCaptureInitiatedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1PaymentAttemptRecordEntryCaptureInitiatedEvent":
        return cast(
            "V1PaymentAttemptRecordEntryCaptureInitiatedEvent",
            await super().fetch_event_async(),
        )


class V1PaymentAttemptRecordEntryCaptureInitiatedEvent(Event):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.capture_initiated"
    type: Literal["v1.payment_attempt_record_entry.capture_initiated"]

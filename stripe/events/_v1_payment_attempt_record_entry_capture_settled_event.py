# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1PaymentAttemptRecordEntryCaptureSettledEventNotification(
    EventNotification,
):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.capture_settled"
    type: Literal["v1.payment_attempt_record_entry.capture_settled"]

    @override
    def fetch_event(self) -> "V1PaymentAttemptRecordEntryCaptureSettledEvent":
        return cast(
            "V1PaymentAttemptRecordEntryCaptureSettledEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1PaymentAttemptRecordEntryCaptureSettledEvent":
        return cast(
            "V1PaymentAttemptRecordEntryCaptureSettledEvent",
            await super().fetch_event_async(),
        )


class V1PaymentAttemptRecordEntryCaptureSettledEvent(Event):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.capture_settled"
    type: Literal["v1.payment_attempt_record_entry.capture_settled"]

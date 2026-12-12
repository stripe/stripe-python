# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1PaymentAttemptRecordEntryCanceledEventNotification(EventNotification):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.canceled"
    type: Literal["v1.payment_attempt_record_entry.canceled"]

    @override
    def fetch_event(self) -> "V1PaymentAttemptRecordEntryCanceledEvent":
        return cast(
            "V1PaymentAttemptRecordEntryCanceledEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1PaymentAttemptRecordEntryCanceledEvent":
        return cast(
            "V1PaymentAttemptRecordEntryCanceledEvent",
            await super().fetch_event_async(),
        )


class V1PaymentAttemptRecordEntryCanceledEvent(Event):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.canceled"
    type: Literal["v1.payment_attempt_record_entry.canceled"]

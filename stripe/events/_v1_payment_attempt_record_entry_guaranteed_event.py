# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1PaymentAttemptRecordEntryGuaranteedEventNotification(
    EventNotification
):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.guaranteed"
    type: Literal["v1.payment_attempt_record_entry.guaranteed"]

    @override
    def fetch_event(self) -> "V1PaymentAttemptRecordEntryGuaranteedEvent":
        return cast(
            "V1PaymentAttemptRecordEntryGuaranteedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1PaymentAttemptRecordEntryGuaranteedEvent":
        return cast(
            "V1PaymentAttemptRecordEntryGuaranteedEvent",
            await super().fetch_event_async(),
        )


class V1PaymentAttemptRecordEntryGuaranteedEvent(Event):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.guaranteed"
    type: Literal["v1.payment_attempt_record_entry.guaranteed"]

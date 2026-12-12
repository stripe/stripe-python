# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1PaymentAttemptRecordEntryRefundedEventNotification(EventNotification):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.refunded"
    type: Literal["v1.payment_attempt_record_entry.refunded"]

    @override
    def fetch_event(self) -> "V1PaymentAttemptRecordEntryRefundedEvent":
        return cast(
            "V1PaymentAttemptRecordEntryRefundedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1PaymentAttemptRecordEntryRefundedEvent":
        return cast(
            "V1PaymentAttemptRecordEntryRefundedEvent",
            await super().fetch_event_async(),
        )


class V1PaymentAttemptRecordEntryRefundedEvent(Event):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.refunded"
    type: Literal["v1.payment_attempt_record_entry.refunded"]

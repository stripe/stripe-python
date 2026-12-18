# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1PaymentAttemptRecordEntryAuthenticatedEventNotification(
    EventNotification,
):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.authenticated"
    type: Literal["v1.payment_attempt_record_entry.authenticated"]

    @override
    def fetch_event(self) -> "V1PaymentAttemptRecordEntryAuthenticatedEvent":
        return cast(
            "V1PaymentAttemptRecordEntryAuthenticatedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1PaymentAttemptRecordEntryAuthenticatedEvent":
        return cast(
            "V1PaymentAttemptRecordEntryAuthenticatedEvent",
            await super().fetch_event_async(),
        )


class V1PaymentAttemptRecordEntryAuthenticatedEvent(Event):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.authenticated"
    type: Literal["v1.payment_attempt_record_entry.authenticated"]

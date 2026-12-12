# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1PaymentAttemptRecordEntryAuthorizedEventNotification(
    EventNotification
):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.authorized"
    type: Literal["v1.payment_attempt_record_entry.authorized"]

    @override
    def fetch_event(self) -> "V1PaymentAttemptRecordEntryAuthorizedEvent":
        return cast(
            "V1PaymentAttemptRecordEntryAuthorizedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1PaymentAttemptRecordEntryAuthorizedEvent":
        return cast(
            "V1PaymentAttemptRecordEntryAuthorizedEvent",
            await super().fetch_event_async(),
        )


class V1PaymentAttemptRecordEntryAuthorizedEvent(Event):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.authorized"
    type: Literal["v1.payment_attempt_record_entry.authorized"]

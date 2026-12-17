# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1PaymentAttemptRecordEntryAnomalousGuaranteedEventNotification(
    EventNotification,
):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.anomalous_guaranteed"
    type: Literal["v1.payment_attempt_record_entry.anomalous_guaranteed"]

    @override
    def fetch_event(
        self,
    ) -> "V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent":
        return cast(
            "V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent":
        return cast(
            "V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent",
            await super().fetch_event_async(),
        )


class V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent(Event):
    LOOKUP_TYPE = "v1.payment_attempt_record_entry.anomalous_guaranteed"
    type: Literal["v1.payment_attempt_record_entry.anomalous_guaranteed"]

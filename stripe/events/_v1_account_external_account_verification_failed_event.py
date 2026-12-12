# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1AccountExternalAccountVerificationFailedEventNotification(
    EventNotification,
):
    LOOKUP_TYPE = "v1.account.external_account.verification_failed"
    type: Literal["v1.account.external_account.verification_failed"]

    @override
    def fetch_event(self) -> "V1AccountExternalAccountVerificationFailedEvent":
        return cast(
            "V1AccountExternalAccountVerificationFailedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1AccountExternalAccountVerificationFailedEvent":
        return cast(
            "V1AccountExternalAccountVerificationFailedEvent",
            await super().fetch_event_async(),
        )


class V1AccountExternalAccountVerificationFailedEvent(Event):
    LOOKUP_TYPE = "v1.account.external_account.verification_failed"
    type: Literal["v1.account.external_account.verification_failed"]

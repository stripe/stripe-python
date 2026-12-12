# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe.v2.core._event import Event, EventNotification
from typing import cast
from typing_extensions import Literal, override


class V1AccountExternalAccountTokenizedAccountNumberDeactivatedEventNotification(
    EventNotification,
):
    LOOKUP_TYPE = (
        "v1.account.external_account.tokenized_account_number_deactivated"
    )
    type: Literal[
        "v1.account.external_account.tokenized_account_number_deactivated"
    ]

    @override
    def fetch_event(
        self,
    ) -> "V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent":
        return cast(
            "V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent":
        return cast(
            "V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent",
            await super().fetch_event_async(),
        )


class V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent(Event):
    LOOKUP_TYPE = (
        "v1.account.external_account.tokenized_account_number_deactivated"
    )
    type: Literal[
        "v1.account.external_account.tokenized_account_number_deactivated"
    ]

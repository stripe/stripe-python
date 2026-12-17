# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._api_mode import ApiMode
from stripe._stripe_object import StripeObject
from stripe._stripe_response import StripeResponse
from stripe.v2.core._event import Event, EventNotification
from typing import Any, Dict, Optional, Union, cast
from typing_extensions import Literal, TYPE_CHECKING, override

if TYPE_CHECKING:
    from stripe._api_requestor import _APIRequestor


class V2CoreHealthPaymentMethodMaintenanceWindowScheduledEventNotification(
    EventNotification,
):
    LOOKUP_TYPE = "v2.core.health.payment_method_maintenance_window.scheduled"
    type: Literal["v2.core.health.payment_method_maintenance_window.scheduled"]

    @override
    def fetch_event(
        self,
    ) -> "V2CoreHealthPaymentMethodMaintenanceWindowScheduledEvent":
        return cast(
            "V2CoreHealthPaymentMethodMaintenanceWindowScheduledEvent",
            super().fetch_event(),
        )

    @override
    async def fetch_event_async(
        self,
    ) -> "V2CoreHealthPaymentMethodMaintenanceWindowScheduledEvent":
        return cast(
            "V2CoreHealthPaymentMethodMaintenanceWindowScheduledEvent",
            await super().fetch_event_async(),
        )


class V2CoreHealthPaymentMethodMaintenanceWindowScheduledEvent(Event):
    LOOKUP_TYPE = "v2.core.health.payment_method_maintenance_window.scheduled"
    type: Literal["v2.core.health.payment_method_maintenance_window.scheduled"]

    class V2CoreHealthPaymentMethodMaintenanceWindowScheduledEventData(
        StripeObject,
    ):
        class MaintenanceWindow(StripeObject):
            ends_at: str
            """
            The scheduled end time.
            """
            payment_method_type: Union[
                Literal["bancontact", "blik", "ideal", "p24", "swish"], str
            ]
            """
            The payment method affected by maintenance.
            """
            starts_at: str
            """
            The scheduled start time. Must be before ends_at.
            """

        health_insight: str
        """
        The insight ID.
        """
        maintenance_window: MaintenanceWindow
        """
        The maintenance window.
        """
        summary: str
        """
        A short description of the insight.
        """
        _inner_class_types = {"maintenance_window": MaintenanceWindow}

    data: V2CoreHealthPaymentMethodMaintenanceWindowScheduledEventData
    """
    Data for the v2.core.health.payment_method_maintenance_window.scheduled event
    """

    @classmethod
    def _construct_from(
        cls,
        *,
        values: Dict[str, Any],
        last_response: Optional[StripeResponse] = None,
        requestor: "_APIRequestor",
        api_mode: ApiMode,
    ) -> "V2CoreHealthPaymentMethodMaintenanceWindowScheduledEvent":
        evt = super()._construct_from(
            values=values,
            last_response=last_response,
            requestor=requestor,
            api_mode=api_mode,
        )
        if hasattr(evt, "data"):
            evt.data = V2CoreHealthPaymentMethodMaintenanceWindowScheduledEvent.V2CoreHealthPaymentMethodMaintenanceWindowScheduledEventData._construct_from(
                values=evt.data,
                last_response=last_response,
                requestor=requestor,
                api_mode=api_mode,
            )
        return evt

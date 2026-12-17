# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import UntypedStripeObject
from typing import Dict, List, Optional, Union
from typing_extensions import Literal, NotRequired, TypedDict


class EventDestinationUpdateParams(TypedDict):
    description: NotRequired[str]
    """
    An optional user-defined description of the destination's purpose; it does not control routing.
    """
    enabled_events: NotRequired[List[str]]
    """
    The list of event types enabled for delivery to this destination. Event scopes are configured when the destination is created.
    """
    event_filters: NotRequired[
        "Dict[str, Optional[EventDestinationUpdateParamsEventFilters]]|UntypedStripeObject[Optional[EventDestinationUpdateParamsEventFilters]]"
    ]
    """
    Filters keyed by event type. Omit this field to leave stored filters unchanged. A null value
    removes the filter for that event type. Null for the whole field is invalid.
    """
    event_filters_api_version: NotRequired[str]
    """
    Stripe API version used to compile filters changed by this update. When omitted, the stored
    version is kept. The first filters added to a destination use the request Stripe-Version when
    this field is omitted.
    """
    include: NotRequired[List[Union[Literal["webhook_endpoint.url"], str]]]
    """
    Include the normally redacted `webhook_endpoint.url` in the response.
    """
    metadata: NotRequired[
        "Dict[str, Optional[str]]|UntypedStripeObject[Optional[str]]"
    ]
    """
    Metadata.
    """
    name: NotRequired[str]
    """
    A user-defined label for identifying the destination; it does not control routing.
    """
    webhook_endpoint: NotRequired[
        "EventDestinationUpdateParamsWebhookEndpoint"
    ]
    """
    New delivery target for the webhook endpoint. Live mode requires HTTPS; sandbox mode also supports HTTP.
    """


class EventDestinationUpdateParamsEventFilters(TypedDict):
    language: Literal["typescript"]
    """
    The language of the filter expression.
    """
    typescript: "EventDestinationUpdateParamsEventFiltersTypescript"
    """
    The TypeScript expression. Present when language is typescript.
    """


class EventDestinationUpdateParamsEventFiltersTypescript(TypedDict):
    source: str
    """
    TypeScript expression evaluated against the thin event. Must return a boolean.
    """


class EventDestinationUpdateParamsWebhookEndpoint(TypedDict):
    url: str
    """
    The URL where Stripe sends matching events. Live mode requires HTTPS; sandbox mode also supports HTTP.
    """

# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_service import StripeService
from importlib import import_module
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe.v2.extend._extension_service import ExtensionService
    from stripe.v2.extend._object_definition_service import (
        ObjectDefinitionService,
    )
    from stripe.v2.extend._workflow_run_service import WorkflowRunService
    from stripe.v2.extend._workflow_service import WorkflowService

_subservices = {
    "extensions": ["stripe.v2.extend._extension_service", "ExtensionService"],
    "object_definitions": [
        "stripe.v2.extend._object_definition_service",
        "ObjectDefinitionService",
    ],
    "workflows": ["stripe.v2.extend._workflow_service", "WorkflowService"],
    "workflow_runs": [
        "stripe.v2.extend._workflow_run_service",
        "WorkflowRunService",
    ],
}


class ExtendService(StripeService):
    extensions: "ExtensionService"
    object_definitions: "ObjectDefinitionService"
    workflows: "WorkflowService"
    workflow_runs: "WorkflowRunService"

    def __init__(self, requestor):
        super().__init__(requestor)

    def __getattr__(self, name):
        try:
            import_from, service = _subservices[name]
            service_class = getattr(
                import_module(import_from),
                service,
            )
            setattr(
                self,
                name,
                service_class(self._requestor),
            )
            return getattr(self, name)
        except KeyError:
            raise AttributeError()

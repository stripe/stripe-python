# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_service import StripeService
from importlib import import_module
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe.terminal._configuration_service import ConfigurationService
    from stripe.terminal._connection_token_service import (
        ConnectionTokenService,
    )
    from stripe.terminal._deploy_plan_service import DeployPlanService
    from stripe.terminal._device_asset_service import DeviceAssetService
    from stripe.terminal._device_asset_version_service import (
        DeviceAssetVersionService,
    )
    from stripe.terminal._device_deploy_group_service import (
        DeviceDeployGroupService,
    )
    from stripe.terminal._location_service import LocationService
    from stripe.terminal._onboarding_link_service import OnboardingLinkService
    from stripe.terminal._reader_collected_data_service import (
        ReaderCollectedDataService,
    )
    from stripe.terminal._reader_service import ReaderService

_subservices = {
    "configurations": [
        "stripe.terminal._configuration_service",
        "ConfigurationService",
    ],
    "connection_tokens": [
        "stripe.terminal._connection_token_service",
        "ConnectionTokenService",
    ],
    "deploy_plans": [
        "stripe.terminal._deploy_plan_service",
        "DeployPlanService",
    ],
    "device_assets": [
        "stripe.terminal._device_asset_service",
        "DeviceAssetService",
    ],
    "device_asset_versions": [
        "stripe.terminal._device_asset_version_service",
        "DeviceAssetVersionService",
    ],
    "device_deploy_groups": [
        "stripe.terminal._device_deploy_group_service",
        "DeviceDeployGroupService",
    ],
    "locations": ["stripe.terminal._location_service", "LocationService"],
    "onboarding_links": [
        "stripe.terminal._onboarding_link_service",
        "OnboardingLinkService",
    ],
    "readers": ["stripe.terminal._reader_service", "ReaderService"],
    "reader_collected_data": [
        "stripe.terminal._reader_collected_data_service",
        "ReaderCollectedDataService",
    ],
}


class TerminalService(StripeService):
    configurations: "ConfigurationService"
    connection_tokens: "ConnectionTokenService"
    deploy_plans: "DeployPlanService"
    device_assets: "DeviceAssetService"
    device_asset_versions: "DeviceAssetVersionService"
    device_deploy_groups: "DeviceDeployGroupService"
    locations: "LocationService"
    onboarding_links: "OnboardingLinkService"
    readers: "ReaderService"
    reader_collected_data: "ReaderCollectedDataService"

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

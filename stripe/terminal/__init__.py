# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from importlib import import_module
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe.terminal._configuration import Configuration as Configuration
    from stripe.terminal._configuration_service import (
        ConfigurationService as ConfigurationService,
    )
    from stripe.terminal._connection_token import (
        ConnectionToken as ConnectionToken,
    )
    from stripe.terminal._connection_token_service import (
        ConnectionTokenService as ConnectionTokenService,
    )
    from stripe.terminal._deploy_plan import DeployPlan as DeployPlan
    from stripe.terminal._deploy_plan_service import (
        DeployPlanService as DeployPlanService,
    )
    from stripe.terminal._device_asset import DeviceAsset as DeviceAsset
    from stripe.terminal._device_asset_service import (
        DeviceAssetService as DeviceAssetService,
    )
    from stripe.terminal._device_asset_version import (
        DeviceAssetVersion as DeviceAssetVersion,
    )
    from stripe.terminal._device_asset_version_service import (
        DeviceAssetVersionService as DeviceAssetVersionService,
    )
    from stripe.terminal._device_deploy_group import (
        DeviceDeployGroup as DeviceDeployGroup,
    )
    from stripe.terminal._device_deploy_group_service import (
        DeviceDeployGroupService as DeviceDeployGroupService,
    )
    from stripe.terminal._location import Location as Location
    from stripe.terminal._location_service import (
        LocationService as LocationService,
    )
    from stripe.terminal._onboarding_link import (
        OnboardingLink as OnboardingLink,
    )
    from stripe.terminal._onboarding_link_service import (
        OnboardingLinkService as OnboardingLinkService,
    )
    from stripe.terminal._reader import Reader as Reader
    from stripe.terminal._reader_collected_data import (
        ReaderCollectedData as ReaderCollectedData,
    )
    from stripe.terminal._reader_collected_data_service import (
        ReaderCollectedDataService as ReaderCollectedDataService,
    )
    from stripe.terminal._reader_service import ReaderService as ReaderService

# name -> (import_target, is_submodule)
_import_map = {
    "Configuration": ("stripe.terminal._configuration", False),
    "ConfigurationService": ("stripe.terminal._configuration_service", False),
    "ConnectionToken": ("stripe.terminal._connection_token", False),
    "ConnectionTokenService": (
        "stripe.terminal._connection_token_service",
        False,
    ),
    "DeployPlan": ("stripe.terminal._deploy_plan", False),
    "DeployPlanService": ("stripe.terminal._deploy_plan_service", False),
    "DeviceAsset": ("stripe.terminal._device_asset", False),
    "DeviceAssetService": ("stripe.terminal._device_asset_service", False),
    "DeviceAssetVersion": ("stripe.terminal._device_asset_version", False),
    "DeviceAssetVersionService": (
        "stripe.terminal._device_asset_version_service",
        False,
    ),
    "DeviceDeployGroup": ("stripe.terminal._device_deploy_group", False),
    "DeviceDeployGroupService": (
        "stripe.terminal._device_deploy_group_service",
        False,
    ),
    "Location": ("stripe.terminal._location", False),
    "LocationService": ("stripe.terminal._location_service", False),
    "OnboardingLink": ("stripe.terminal._onboarding_link", False),
    "OnboardingLinkService": (
        "stripe.terminal._onboarding_link_service",
        False,
    ),
    "Reader": ("stripe.terminal._reader", False),
    "ReaderCollectedData": ("stripe.terminal._reader_collected_data", False),
    "ReaderCollectedDataService": (
        "stripe.terminal._reader_collected_data_service",
        False,
    ),
    "ReaderService": ("stripe.terminal._reader_service", False),
}
if not TYPE_CHECKING:

    def __getattr__(name):
        try:
            target, is_submodule = _import_map[name]
            module = import_module(target)
            if is_submodule:
                return module

            return getattr(
                module,
                name,
            )
        except KeyError:
            raise AttributeError()

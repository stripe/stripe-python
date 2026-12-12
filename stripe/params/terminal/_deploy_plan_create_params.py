# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._request_options import RequestOptions
from typing import List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class DeployPlanCreateParams(RequestOptions):
    description: NotRequired[str]
    """
    Detailed explanation about changes introduced in the deploy plan
    """
    device_asset_versions_to_install: NotRequired[List[str]]
    """
    A list of IDs of DeviceAssetVersion objects to install.
    """
    device_assets_to_uninstall: NotRequired[List[str]]
    """
    A list of IDs of DeviceAsset objects to uninstall. Any version of this asset will be uninstalled.
    """
    device_deploy_group: str
    """
    The ID of DeviceDeployGroup to deploy asset versions to
    """
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """
    mandatory_update_configuration: (
        "DeployPlanCreateParamsMandatoryUpdateConfiguration"
    )
    """
    An object representing when updates should be enforced. Set `type` to `immediate`, `deferred`, or `never`.
    """
    name: NotRequired[str]
    """
    Brief explanation about changes introduced in the deploy plan
    """
    preferred_device_assets: NotRequired[
        "DeployPlanCreateParamsPreferredDeviceAssets"
    ]
    """
    Preferred device assets to use for the deployment
    """
    rollout_percentages: NotRequired[List[int]]
    """
    Percentages that deploy plan should go through during rollout
    """


class DeployPlanCreateParamsMandatoryUpdateConfiguration(TypedDict):
    deferred: NotRequired[
        "DeployPlanCreateParamsMandatoryUpdateConfigurationDeferred"
    ]
    """
    Configuration for updates that become mandatory at a specified future time.
    """
    immediate: NotRequired[
        "DeployPlanCreateParamsMandatoryUpdateConfigurationImmediate"
    ]
    """
    Configuration for updates that become mandatory immediately.
    """
    never: NotRequired[
        "DeployPlanCreateParamsMandatoryUpdateConfigurationNever"
    ]
    """
    Configuration for updates that never become mandatory.
    """
    type: Union[Literal["deferred", "immediate", "never"], str]
    """
    The type of mandatory update configuration.
    """


class DeployPlanCreateParamsMandatoryUpdateConfigurationDeferred(TypedDict):
    mandatory_at: int
    """
    A timestamp (measured in seconds since the Unix epoch) representing when the updates should be enforced.
    """


class DeployPlanCreateParamsMandatoryUpdateConfigurationImmediate(TypedDict):
    pass


class DeployPlanCreateParamsMandatoryUpdateConfigurationNever(TypedDict):
    pass


class DeployPlanCreateParamsPreferredDeviceAssets(TypedDict):
    android_apk: "DeployPlanCreateParamsPreferredDeviceAssetsAndroidApk"
    """
    Preferred Android APK device assets
    """


class DeployPlanCreateParamsPreferredDeviceAssetsAndroidApk(TypedDict):
    default_launch_app: NotRequired[str]
    """
    ID of the DeviceAsset for the app that launches automatically when the device starts
    """

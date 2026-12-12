# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._createable_api_resource import CreateableAPIResource
from stripe._list_object import ListObject
from stripe._listable_api_resource import ListableAPIResource
from stripe._stripe_object import StripeObject, UntypedStripeObject
from stripe._util import class_method_variant, sanitize_id
from typing import Any, ClassVar, List, Optional, Union, cast, overload
from typing_extensions import Literal, Unpack, TYPE_CHECKING

if TYPE_CHECKING:
    from stripe.params.terminal._deploy_plan_activate_params import (
        DeployPlanActivateParams,
    )
    from stripe.params.terminal._deploy_plan_advance_params import (
        DeployPlanAdvanceParams,
    )
    from stripe.params.terminal._deploy_plan_create_params import (
        DeployPlanCreateParams,
    )
    from stripe.params.terminal._deploy_plan_list_params import (
        DeployPlanListParams,
    )
    from stripe.params.terminal._deploy_plan_pause_params import (
        DeployPlanPauseParams,
    )
    from stripe.params.terminal._deploy_plan_retrieve_params import (
        DeployPlanRetrieveParams,
    )


class DeployPlan(
    CreateableAPIResource["DeployPlan"],
    ListableAPIResource["DeployPlan"],
):
    """
    A DeployPlan includes deployment instructions and to-be-deployed assets for a given deploy group.
    """

    OBJECT_NAME: ClassVar[Literal["terminal.deploy_plan"]] = (
        "terminal.deploy_plan"
    )

    class ActivatedRolloutStage(StripeObject):
        completed_at: Optional[int]
        """
        Time at which the rollout stage completed. Measured in seconds since the Unix epoch.
        """
        connected_device_count: int
        """
        Total number of devices in deploy group checking for updates since this stage was activated
        """
        cumulative_served_device_count: int
        """
        Total number of devices served for this deploy plan
        """
        rollout_percent: int
        """
        Percent value of stage from rollout plan
        """
        served_device_count: int
        """
        Total number of devices in deploy group served updates from this deploy plan since the stage was activated
        """
        started_at: int
        """
        Time at which the rollout stage started. Measured in seconds since the Unix epoch.
        """

    class CurrentRolloutStage(StripeObject):
        completed_at: Optional[int]
        """
        Time at which the rollout stage completed. Measured in seconds since the Unix epoch.
        """
        connected_device_count: int
        """
        Total number of devices in deploy group checking for updates since this stage was activated
        """
        cumulative_served_device_count: int
        """
        Total number of devices served for this deploy plan
        """
        rollout_percent: int
        """
        Percent value of stage from rollout plan
        """
        served_device_count: int
        """
        Total number of devices in deploy group served updates from this deploy plan since the stage was activated
        """
        started_at: int
        """
        Time at which the rollout stage started. Measured in seconds since the Unix epoch.
        """

    class InstallDeployStatus(StripeObject):
        class Progress(StripeObject):
            applied: int
            """
            The number of devices on which the asset version was successfully installed.
            """
            error: int
            """
            The number of devices on which the asset version failed to install.
            """
            pending: int
            """
            The number of devices that have not yet checked the Terminal backend for updates.
            """
            served: int
            """
            The number of devices to which the asset version has been served.
            """

        device_asset_version: str
        """
        Device asset version id this status associated to
        """
        progress: Progress
        _inner_class_types = {"progress": Progress}

    class MandatoryUpdateConfiguration(StripeObject):
        class Deferred(StripeObject):
            mandatory_at: int
            """
            A timestamp (measured in seconds since the Unix epoch) representing when the updates should be enforced.
            """

        deferred: Optional[Deferred]
        """
        Configuration for updates that become mandatory at a specified future time.
        """
        immediate: Optional[UntypedStripeObject[Any]]
        """
        Configuration for updates that become mandatory immediately.
        """
        never: Optional[UntypedStripeObject[Any]]
        """
        Configuration for updates that never become mandatory.
        """
        type: Union[Literal["deferred", "immediate", "never"], str]
        """
        The type of mandatory update configuration.
        """
        _inner_class_types = {"deferred": Deferred}

    class PreferredDeviceAssets(StripeObject):
        class AndroidApk(StripeObject):
            default_launch_app: Optional[str]
            """
            ID of the DeviceAsset for the app that launches automatically when the device starts
            """

        android_apk: AndroidApk
        """
        Preferred Android APK device assets
        """
        _inner_class_types = {"android_apk": AndroidApk}

    class UninstallDeployStatus(StripeObject):
        class Progress(StripeObject):
            applied: int
            """
            The number of devices on which the asset was successfully uninstalled.
            """
            error: int
            """
            The number of devices on which the asset failed to uninstall.
            """
            pending: int
            """
            The number of devices that have not yet checked the Terminal backend for the asset uninstallation request.
            """
            served: int
            """
            The number of devices to which the asset uninstallation request has been served.
            """

        device_asset: str
        """
        Device asset id this status associated to
        """
        progress: Progress
        _inner_class_types = {"progress": Progress}

    activated_rollout_stages: List[ActivatedRolloutStage]
    """
    List of activated rollout stages and device counts. For non-progressive plans, `rollout_percent` defaults to `100` and device counts default to `0`. `0` means the count is unavailable, not that no devices checked for or received updates. To see device counts by stage for your next deployment, create a new plan with progressive rollout.
    """
    created: int
    """
    Time at which the object was created. Measured in seconds since the Unix epoch.
    """
    current_rollout_stage: CurrentRolloutStage
    """
    Rollout state info
    """
    description: Optional[str]
    """
    Detailed explanation about changes brought by this deploy plan
    """
    device_asset_versions_to_install: List[str]
    """
    A list of IDs of DeviceAssetVersion objects to install.
    """
    device_assets_to_uninstall: List[str]
    """
    A list of IDs of DeviceAsset objects to uninstall. Any version of this asset will be uninstalled.
    """
    device_deploy_group: str
    """
    The ID of DeviceDeployGroup this deploy plan points to
    """
    id: str
    """
    Unique identifier for the object.
    """
    install_deploy_statuses: List[InstallDeployStatus]
    """
    Aggregate installation status for each DeviceAssetVersion in this deploy plan. Defaults to an empty array when stats are unavailable.
    """
    livemode: bool
    """
    If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.
    """
    mandatory_update_configuration: MandatoryUpdateConfiguration
    """
    Mandatory update configuration for a deploy plan.
    """
    name: str
    """
    Brief explanation about changes brought by this deploy plan
    """
    object: Literal["terminal.deploy_plan"]
    """
    String representing the object's type. Objects of the same type share the same value.
    """
    preferred_device_assets: PreferredDeviceAssets
    """
    Preferred device assets to use for the deployment
    """
    rollout_percentages: List[int]
    """
    List of stages in percentages which deploy plan should follow
    """
    status: Union[
        Literal["active", "canceled", "completed", "paused", "submitted"], str
    ]
    """
    The current status of the deploy plan.
    """
    total_device_count: int
    """
    Total device count affected by this deploy plan. Defaults to 0 when stats are unavailable.
    """
    uninstall_deploy_statuses: List[UninstallDeployStatus]
    """
    Aggregate uninstallation status for each DeviceAsset in this deploy plan. Defaults to an empty array when stats are unavailable.
    """

    @classmethod
    def _cls_activate(
        cls, deploy_plan: str, /, **params: Unpack["DeployPlanActivateParams"]
    ) -> "DeployPlan":
        """
        Moving DeployPlan to activated state.
        """
        return cast(
            "DeployPlan",
            cls._static_request(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/activate".format(
                    deploy_plan=sanitize_id(deploy_plan)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def activate(
        deploy_plan: str, /, **params: Unpack["DeployPlanActivateParams"]
    ) -> "DeployPlan":
        """
        Moving DeployPlan to activated state.
        """
        ...

    @overload
    def activate(
        self, **params: Unpack["DeployPlanActivateParams"]
    ) -> "DeployPlan":
        """
        Moving DeployPlan to activated state.
        """
        ...

    @class_method_variant("_cls_activate")
    def activate(
        self, **params: Unpack["DeployPlanActivateParams"]
    ) -> "DeployPlan":
        """
        Moving DeployPlan to activated state.
        """
        return cast(
            "DeployPlan",
            self._request(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/activate".format(
                    deploy_plan=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_activate_async(
        cls, deploy_plan: str, /, **params: Unpack["DeployPlanActivateParams"]
    ) -> "DeployPlan":
        """
        Moving DeployPlan to activated state.
        """
        return cast(
            "DeployPlan",
            await cls._static_request_async(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/activate".format(
                    deploy_plan=sanitize_id(deploy_plan)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def activate_async(
        deploy_plan: str, /, **params: Unpack["DeployPlanActivateParams"]
    ) -> "DeployPlan":
        """
        Moving DeployPlan to activated state.
        """
        ...

    @overload
    async def activate_async(
        self, **params: Unpack["DeployPlanActivateParams"]
    ) -> "DeployPlan":
        """
        Moving DeployPlan to activated state.
        """
        ...

    @class_method_variant("_cls_activate_async")
    async def activate_async(
        self, **params: Unpack["DeployPlanActivateParams"]
    ) -> "DeployPlan":
        """
        Moving DeployPlan to activated state.
        """
        return cast(
            "DeployPlan",
            await self._request_async(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/activate".format(
                    deploy_plan=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def _cls_advance(
        cls, deploy_plan: str, /, **params: Unpack["DeployPlanAdvanceParams"]
    ) -> "DeployPlan":
        """
        Advancing progress DeployPlan object to next rollout stage.
        """
        return cast(
            "DeployPlan",
            cls._static_request(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/advance".format(
                    deploy_plan=sanitize_id(deploy_plan)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def advance(
        deploy_plan: str, /, **params: Unpack["DeployPlanAdvanceParams"]
    ) -> "DeployPlan":
        """
        Advancing progress DeployPlan object to next rollout stage.
        """
        ...

    @overload
    def advance(
        self, **params: Unpack["DeployPlanAdvanceParams"]
    ) -> "DeployPlan":
        """
        Advancing progress DeployPlan object to next rollout stage.
        """
        ...

    @class_method_variant("_cls_advance")
    def advance(
        self, **params: Unpack["DeployPlanAdvanceParams"]
    ) -> "DeployPlan":
        """
        Advancing progress DeployPlan object to next rollout stage.
        """
        return cast(
            "DeployPlan",
            self._request(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/advance".format(
                    deploy_plan=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_advance_async(
        cls, deploy_plan: str, /, **params: Unpack["DeployPlanAdvanceParams"]
    ) -> "DeployPlan":
        """
        Advancing progress DeployPlan object to next rollout stage.
        """
        return cast(
            "DeployPlan",
            await cls._static_request_async(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/advance".format(
                    deploy_plan=sanitize_id(deploy_plan)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def advance_async(
        deploy_plan: str, /, **params: Unpack["DeployPlanAdvanceParams"]
    ) -> "DeployPlan":
        """
        Advancing progress DeployPlan object to next rollout stage.
        """
        ...

    @overload
    async def advance_async(
        self, **params: Unpack["DeployPlanAdvanceParams"]
    ) -> "DeployPlan":
        """
        Advancing progress DeployPlan object to next rollout stage.
        """
        ...

    @class_method_variant("_cls_advance_async")
    async def advance_async(
        self, **params: Unpack["DeployPlanAdvanceParams"]
    ) -> "DeployPlan":
        """
        Advancing progress DeployPlan object to next rollout stage.
        """
        return cast(
            "DeployPlan",
            await self._request_async(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/advance".format(
                    deploy_plan=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def create(
        cls, **params: Unpack["DeployPlanCreateParams"]
    ) -> "DeployPlan":
        """
        Creates a new DeployPlan object.
        """
        return cast(
            "DeployPlan",
            cls._static_request(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    @classmethod
    async def create_async(
        cls, **params: Unpack["DeployPlanCreateParams"]
    ) -> "DeployPlan":
        """
        Creates a new DeployPlan object.
        """
        return cast(
            "DeployPlan",
            await cls._static_request_async(
                "post",
                cls.class_url(),
                params=params,
            ),
        )

    @classmethod
    def list(
        cls, **params: Unpack["DeployPlanListParams"]
    ) -> ListObject["DeployPlan"]:
        """
        Returns a list of DeployPlan objects.
        """
        result = cls._static_request(
            "get",
            cls.class_url(),
            params=params,
        )
        if not isinstance(result, ListObject):
            raise TypeError(
                "Expected list object from API, got %s"
                % (type(result).__name__)
            )

        return result

    @classmethod
    async def list_async(
        cls, **params: Unpack["DeployPlanListParams"]
    ) -> ListObject["DeployPlan"]:
        """
        Returns a list of DeployPlan objects.
        """
        result = await cls._static_request_async(
            "get",
            cls.class_url(),
            params=params,
        )
        if not isinstance(result, ListObject):
            raise TypeError(
                "Expected list object from API, got %s"
                % (type(result).__name__)
            )

        return result

    @classmethod
    def _cls_pause(
        cls, deploy_plan: str, /, **params: Unpack["DeployPlanPauseParams"]
    ) -> "DeployPlan":
        """
        Moving DeployPlan to paused state.
        """
        return cast(
            "DeployPlan",
            cls._static_request(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/pause".format(
                    deploy_plan=sanitize_id(deploy_plan)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    def pause(
        deploy_plan: str, /, **params: Unpack["DeployPlanPauseParams"]
    ) -> "DeployPlan":
        """
        Moving DeployPlan to paused state.
        """
        ...

    @overload
    def pause(self, **params: Unpack["DeployPlanPauseParams"]) -> "DeployPlan":
        """
        Moving DeployPlan to paused state.
        """
        ...

    @class_method_variant("_cls_pause")
    def pause(self, **params: Unpack["DeployPlanPauseParams"]) -> "DeployPlan":
        """
        Moving DeployPlan to paused state.
        """
        return cast(
            "DeployPlan",
            self._request(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/pause".format(
                    deploy_plan=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    async def _cls_pause_async(
        cls, deploy_plan: str, /, **params: Unpack["DeployPlanPauseParams"]
    ) -> "DeployPlan":
        """
        Moving DeployPlan to paused state.
        """
        return cast(
            "DeployPlan",
            await cls._static_request_async(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/pause".format(
                    deploy_plan=sanitize_id(deploy_plan)
                ),
                params=params,
            ),
        )

    @overload
    @staticmethod
    async def pause_async(
        deploy_plan: str, /, **params: Unpack["DeployPlanPauseParams"]
    ) -> "DeployPlan":
        """
        Moving DeployPlan to paused state.
        """
        ...

    @overload
    async def pause_async(
        self, **params: Unpack["DeployPlanPauseParams"]
    ) -> "DeployPlan":
        """
        Moving DeployPlan to paused state.
        """
        ...

    @class_method_variant("_cls_pause_async")
    async def pause_async(
        self, **params: Unpack["DeployPlanPauseParams"]
    ) -> "DeployPlan":
        """
        Moving DeployPlan to paused state.
        """
        return cast(
            "DeployPlan",
            await self._request_async(
                "post",
                "/v1/terminal/deploy_plans/{deploy_plan}/pause".format(
                    deploy_plan=sanitize_id(self._data.get("id"))
                ),
                params=params,
            ),
        )

    @classmethod
    def retrieve(
        cls, id: str, **params: Unpack["DeployPlanRetrieveParams"]
    ) -> "DeployPlan":
        """
        Retrieve a DeployPlan object.
        """
        instance = cls(id, **params)
        instance.refresh()
        return instance

    @classmethod
    async def retrieve_async(
        cls, id: str, **params: Unpack["DeployPlanRetrieveParams"]
    ) -> "DeployPlan":
        """
        Retrieve a DeployPlan object.
        """
        instance = cls(id, **params)
        await instance.refresh_async()
        return instance

    _inner_class_types = {
        "activated_rollout_stages": ActivatedRolloutStage,
        "current_rollout_stage": CurrentRolloutStage,
        "install_deploy_statuses": InstallDeployStatus,
        "mandatory_update_configuration": MandatoryUpdateConfiguration,
        "preferred_device_assets": PreferredDeviceAssets,
        "uninstall_deploy_statuses": UninstallDeployStatus,
    }

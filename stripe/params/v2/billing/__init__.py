# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from importlib import import_module
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe.params.v2.billing import contracts as contracts
    from stripe.params.v2.billing._contract_activate_params import (
        ContractActivateParams as ContractActivateParams,
    )
    from stripe.params.v2.billing._contract_cancel_params import (
        ContractCancelParams as ContractCancelParams,
        ContractCancelParamsEffectiveAt as ContractCancelParamsEffectiveAt,
        ContractCancelParamsTerm as ContractCancelParamsTerm,
        ContractCancelParamsTermTerm as ContractCancelParamsTermTerm,
    )
    from stripe.params.v2.billing._contract_create_params import (
        ContractCreateParams as ContractCreateParams,
        ContractCreateParamsBillingCycleAnchor as ContractCreateParamsBillingCycleAnchor,
        ContractCreateParamsBillingCycleAnchorConfig as ContractCreateParamsBillingCycleAnchorConfig,
        ContractCreateParamsBillingSettings as ContractCreateParamsBillingSettings,
        ContractCreateParamsBillingSettingsInvoiceTimeUntilDue as ContractCreateParamsBillingSettingsInvoiceTimeUntilDue,
        ContractCreateParamsBillingSettingsTax as ContractCreateParamsBillingSettingsTax,
        ContractCreateParamsTerm as ContractCreateParamsTerm,
        ContractCreateParamsTermPricingOverride as ContractCreateParamsTermPricingOverride,
        ContractCreateParamsTermPricingOverrideCriterion as ContractCreateParamsTermPricingOverrideCriterion,
        ContractCreateParamsTermPricingOverrideCriterionTerm as ContractCreateParamsTermPricingOverrideCriterionTerm,
        ContractCreateParamsTermPricingOverrideEndsAt as ContractCreateParamsTermPricingOverrideEndsAt,
        ContractCreateParamsTermPricingOverrideMultiply as ContractCreateParamsTermPricingOverrideMultiply,
        ContractCreateParamsTermPricingOverrideOverwrite as ContractCreateParamsTermPricingOverrideOverwrite,
        ContractCreateParamsTermPricingOverrideOverwriteTier as ContractCreateParamsTermPricingOverrideOverwriteTier,
        ContractCreateParamsTermPricingOverrideStartsAt as ContractCreateParamsTermPricingOverrideStartsAt,
        ContractCreateParamsTermRecurringPrice as ContractCreateParamsTermRecurringPrice,
        ContractCreateParamsTermRecurringPriceEndsAt as ContractCreateParamsTermRecurringPriceEndsAt,
        ContractCreateParamsTermRecurringPriceStartsAt as ContractCreateParamsTermRecurringPriceStartsAt,
        ContractCreateParamsTermScheduledFee as ContractCreateParamsTermScheduledFee,
        ContractCreateParamsTermScheduledFeeBillSchedule as ContractCreateParamsTermScheduledFeeBillSchedule,
        ContractCreateParamsTermScheduledFeeBillScheduleCustom as ContractCreateParamsTermScheduledFeeBillScheduleCustom,
        ContractCreateParamsTermScheduledFeeBillScheduleCustomBillAt as ContractCreateParamsTermScheduledFeeBillScheduleCustomBillAt,
        ContractCreateParamsTermScheduledFeeServicePeriod as ContractCreateParamsTermScheduledFeeServicePeriod,
        ContractCreateParamsTermScheduledFeeServicePeriodEndsAt as ContractCreateParamsTermScheduledFeeServicePeriodEndsAt,
        ContractCreateParamsTermScheduledFeeServicePeriodStartsAt as ContractCreateParamsTermScheduledFeeServicePeriodStartsAt,
        ContractCreateParamsTermTimeCommitment as ContractCreateParamsTermTimeCommitment,
        ContractCreateParamsTermTimeCommitmentEndsAt as ContractCreateParamsTermTimeCommitmentEndsAt,
        ContractCreateParamsTermTimeCommitmentNoticePeriod as ContractCreateParamsTermTimeCommitmentNoticePeriod,
        ContractCreateParamsTermTimeCommitmentRecurringInterval as ContractCreateParamsTermTimeCommitmentRecurringInterval,
        ContractCreateParamsTermTimeCommitmentStartsAt as ContractCreateParamsTermTimeCommitmentStartsAt,
    )
    from stripe.params.v2.billing._contract_delete_params import (
        ContractDeleteParams as ContractDeleteParams,
    )
    from stripe.params.v2.billing._contract_list_params import (
        ContractListParams as ContractListParams,
    )
    from stripe.params.v2.billing._contract_retrieve_params import (
        ContractRetrieveParams as ContractRetrieveParams,
    )
    from stripe.params.v2.billing._contract_update_params import (
        ContractUpdateParams as ContractUpdateParams,
        ContractUpdateParamsAction as ContractUpdateParamsAction,
        ContractUpdateParamsActionAddTerm as ContractUpdateParamsActionAddTerm,
        ContractUpdateParamsActionAddTermPricingOverride as ContractUpdateParamsActionAddTermPricingOverride,
        ContractUpdateParamsActionAddTermPricingOverrideCriterion as ContractUpdateParamsActionAddTermPricingOverrideCriterion,
        ContractUpdateParamsActionAddTermPricingOverrideCriterionTerm as ContractUpdateParamsActionAddTermPricingOverrideCriterionTerm,
        ContractUpdateParamsActionAddTermPricingOverrideEndsAt as ContractUpdateParamsActionAddTermPricingOverrideEndsAt,
        ContractUpdateParamsActionAddTermPricingOverrideMultiply as ContractUpdateParamsActionAddTermPricingOverrideMultiply,
        ContractUpdateParamsActionAddTermPricingOverrideOverwrite as ContractUpdateParamsActionAddTermPricingOverrideOverwrite,
        ContractUpdateParamsActionAddTermPricingOverrideOverwriteTier as ContractUpdateParamsActionAddTermPricingOverrideOverwriteTier,
        ContractUpdateParamsActionAddTermPricingOverrideStartsAt as ContractUpdateParamsActionAddTermPricingOverrideStartsAt,
        ContractUpdateParamsActionAddTermRecurringPrice as ContractUpdateParamsActionAddTermRecurringPrice,
        ContractUpdateParamsActionAddTermRecurringPriceEndsAt as ContractUpdateParamsActionAddTermRecurringPriceEndsAt,
        ContractUpdateParamsActionAddTermRecurringPriceStartsAt as ContractUpdateParamsActionAddTermRecurringPriceStartsAt,
        ContractUpdateParamsActionAddTermScheduledFee as ContractUpdateParamsActionAddTermScheduledFee,
        ContractUpdateParamsActionAddTermScheduledFeeBillSchedule as ContractUpdateParamsActionAddTermScheduledFeeBillSchedule,
        ContractUpdateParamsActionAddTermScheduledFeeBillScheduleCustom as ContractUpdateParamsActionAddTermScheduledFeeBillScheduleCustom,
        ContractUpdateParamsActionAddTermScheduledFeeBillScheduleCustomBillAt as ContractUpdateParamsActionAddTermScheduledFeeBillScheduleCustomBillAt,
        ContractUpdateParamsActionAddTermScheduledFeeServicePeriod as ContractUpdateParamsActionAddTermScheduledFeeServicePeriod,
        ContractUpdateParamsActionAddTermScheduledFeeServicePeriodEndsAt as ContractUpdateParamsActionAddTermScheduledFeeServicePeriodEndsAt,
        ContractUpdateParamsActionAddTermScheduledFeeServicePeriodStartsAt as ContractUpdateParamsActionAddTermScheduledFeeServicePeriodStartsAt,
        ContractUpdateParamsActionAddTermTimeCommitment as ContractUpdateParamsActionAddTermTimeCommitment,
        ContractUpdateParamsActionAddTermTimeCommitmentEndsAt as ContractUpdateParamsActionAddTermTimeCommitmentEndsAt,
        ContractUpdateParamsActionAddTermTimeCommitmentNoticePeriod as ContractUpdateParamsActionAddTermTimeCommitmentNoticePeriod,
        ContractUpdateParamsActionAddTermTimeCommitmentRecurringInterval as ContractUpdateParamsActionAddTermTimeCommitmentRecurringInterval,
        ContractUpdateParamsActionAddTermTimeCommitmentStartsAt as ContractUpdateParamsActionAddTermTimeCommitmentStartsAt,
        ContractUpdateParamsActionRemoveTerm as ContractUpdateParamsActionRemoveTerm,
        ContractUpdateParamsActionRemoveTermTerm as ContractUpdateParamsActionRemoveTermTerm,
        ContractUpdateParamsActionUpdateTerm as ContractUpdateParamsActionUpdateTerm,
        ContractUpdateParamsActionUpdateTermPricingOverride as ContractUpdateParamsActionUpdateTermPricingOverride,
        ContractUpdateParamsActionUpdateTermPricingOverrideEndsAt as ContractUpdateParamsActionUpdateTermPricingOverrideEndsAt,
        ContractUpdateParamsActionUpdateTermPricingOverrideStartsAt as ContractUpdateParamsActionUpdateTermPricingOverrideStartsAt,
        ContractUpdateParamsActionUpdateTermRecurringPrice as ContractUpdateParamsActionUpdateTermRecurringPrice,
        ContractUpdateParamsActionUpdateTermRecurringPriceEndsAt as ContractUpdateParamsActionUpdateTermRecurringPriceEndsAt,
        ContractUpdateParamsActionUpdateTermRecurringPriceStartsAt as ContractUpdateParamsActionUpdateTermRecurringPriceStartsAt,
        ContractUpdateParamsActionUpdateTermScheduledFee as ContractUpdateParamsActionUpdateTermScheduledFee,
        ContractUpdateParamsActionUpdateTermScheduledFeeBillSchedule as ContractUpdateParamsActionUpdateTermScheduledFeeBillSchedule,
        ContractUpdateParamsActionUpdateTermScheduledFeeBillScheduleCustom as ContractUpdateParamsActionUpdateTermScheduledFeeBillScheduleCustom,
        ContractUpdateParamsActionUpdateTermScheduledFeeBillScheduleCustomBillAt as ContractUpdateParamsActionUpdateTermScheduledFeeBillScheduleCustomBillAt,
        ContractUpdateParamsActionUpdateTermScheduledFeeServicePeriod as ContractUpdateParamsActionUpdateTermScheduledFeeServicePeriod,
        ContractUpdateParamsActionUpdateTermScheduledFeeServicePeriodEndsAt as ContractUpdateParamsActionUpdateTermScheduledFeeServicePeriodEndsAt,
        ContractUpdateParamsActionUpdateTermScheduledFeeServicePeriodStartsAt as ContractUpdateParamsActionUpdateTermScheduledFeeServicePeriodStartsAt,
        ContractUpdateParamsActionUpdateTermTerm as ContractUpdateParamsActionUpdateTermTerm,
        ContractUpdateParamsActionUpdateTermTimeCommitment as ContractUpdateParamsActionUpdateTermTimeCommitment,
        ContractUpdateParamsActionUpdateTermTimeCommitmentEndsAt as ContractUpdateParamsActionUpdateTermTimeCommitmentEndsAt,
        ContractUpdateParamsActionUpdateTermTimeCommitmentNoticePeriod as ContractUpdateParamsActionUpdateTermTimeCommitmentNoticePeriod,
        ContractUpdateParamsActionUpdateTermTimeCommitmentRecurringInterval as ContractUpdateParamsActionUpdateTermTimeCommitmentRecurringInterval,
        ContractUpdateParamsActionUpdateTermTimeCommitmentStartsAt as ContractUpdateParamsActionUpdateTermTimeCommitmentStartsAt,
        ContractUpdateParamsBillingSettings as ContractUpdateParamsBillingSettings,
        ContractUpdateParamsBillingSettingsInvoiceTimeUntilDue as ContractUpdateParamsBillingSettingsInvoiceTimeUntilDue,
        ContractUpdateParamsBillingSettingsTax as ContractUpdateParamsBillingSettingsTax,
        ContractUpdateParamsCancellation as ContractUpdateParamsCancellation,
        ContractUpdateParamsCancellationEffectiveAt as ContractUpdateParamsCancellationEffectiveAt,
    )
    from stripe.params.v2.billing._meter_event_adjustment_create_params import (
        MeterEventAdjustmentCreateParams as MeterEventAdjustmentCreateParams,
        MeterEventAdjustmentCreateParamsCancel as MeterEventAdjustmentCreateParamsCancel,
    )
    from stripe.params.v2.billing._meter_event_create_params import (
        MeterEventCreateParams as MeterEventCreateParams,
    )
    from stripe.params.v2.billing._meter_event_session_create_params import (
        MeterEventSessionCreateParams as MeterEventSessionCreateParams,
    )
    from stripe.params.v2.billing._meter_event_stream_create_params import (
        MeterEventStreamCreateParams as MeterEventStreamCreateParams,
        MeterEventStreamCreateParamsEvent as MeterEventStreamCreateParamsEvent,
    )

# name -> (import_target, is_submodule)
_import_map = {
    "contracts": ("stripe.params.v2.billing.contracts", True),
    "ContractActivateParams": (
        "stripe.params.v2.billing._contract_activate_params",
        False,
    ),
    "ContractCancelParams": (
        "stripe.params.v2.billing._contract_cancel_params",
        False,
    ),
    "ContractCancelParamsEffectiveAt": (
        "stripe.params.v2.billing._contract_cancel_params",
        False,
    ),
    "ContractCancelParamsTerm": (
        "stripe.params.v2.billing._contract_cancel_params",
        False,
    ),
    "ContractCancelParamsTermTerm": (
        "stripe.params.v2.billing._contract_cancel_params",
        False,
    ),
    "ContractCreateParams": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsBillingCycleAnchor": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsBillingCycleAnchorConfig": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsBillingSettings": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsBillingSettingsInvoiceTimeUntilDue": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsBillingSettingsTax": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTerm": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermPricingOverride": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermPricingOverrideCriterion": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermPricingOverrideCriterionTerm": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermPricingOverrideEndsAt": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermPricingOverrideMultiply": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermPricingOverrideOverwrite": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermPricingOverrideOverwriteTier": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermPricingOverrideStartsAt": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermRecurringPrice": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermRecurringPriceEndsAt": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermRecurringPriceStartsAt": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermScheduledFee": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermScheduledFeeBillSchedule": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermScheduledFeeBillScheduleCustom": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermScheduledFeeBillScheduleCustomBillAt": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermScheduledFeeServicePeriod": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermScheduledFeeServicePeriodEndsAt": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermScheduledFeeServicePeriodStartsAt": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermTimeCommitment": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermTimeCommitmentEndsAt": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermTimeCommitmentNoticePeriod": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermTimeCommitmentRecurringInterval": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractCreateParamsTermTimeCommitmentStartsAt": (
        "stripe.params.v2.billing._contract_create_params",
        False,
    ),
    "ContractDeleteParams": (
        "stripe.params.v2.billing._contract_delete_params",
        False,
    ),
    "ContractListParams": (
        "stripe.params.v2.billing._contract_list_params",
        False,
    ),
    "ContractRetrieveParams": (
        "stripe.params.v2.billing._contract_retrieve_params",
        False,
    ),
    "ContractUpdateParams": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsAction": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTerm": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermPricingOverride": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermPricingOverrideCriterion": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermPricingOverrideCriterionTerm": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermPricingOverrideEndsAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermPricingOverrideMultiply": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermPricingOverrideOverwrite": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermPricingOverrideOverwriteTier": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermPricingOverrideStartsAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermRecurringPrice": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermRecurringPriceEndsAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermRecurringPriceStartsAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermScheduledFee": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermScheduledFeeBillSchedule": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermScheduledFeeBillScheduleCustom": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermScheduledFeeBillScheduleCustomBillAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermScheduledFeeServicePeriod": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermScheduledFeeServicePeriodEndsAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermScheduledFeeServicePeriodStartsAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermTimeCommitment": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermTimeCommitmentEndsAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermTimeCommitmentNoticePeriod": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermTimeCommitmentRecurringInterval": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionAddTermTimeCommitmentStartsAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionRemoveTerm": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionRemoveTermTerm": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTerm": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermPricingOverride": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermPricingOverrideEndsAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermPricingOverrideStartsAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermRecurringPrice": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermRecurringPriceEndsAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermRecurringPriceStartsAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermScheduledFee": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermScheduledFeeBillSchedule": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermScheduledFeeBillScheduleCustom": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermScheduledFeeBillScheduleCustomBillAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermScheduledFeeServicePeriod": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermScheduledFeeServicePeriodEndsAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermScheduledFeeServicePeriodStartsAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermTerm": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermTimeCommitment": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermTimeCommitmentEndsAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermTimeCommitmentNoticePeriod": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermTimeCommitmentRecurringInterval": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsActionUpdateTermTimeCommitmentStartsAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsBillingSettings": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsBillingSettingsInvoiceTimeUntilDue": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsBillingSettingsTax": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsCancellation": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "ContractUpdateParamsCancellationEffectiveAt": (
        "stripe.params.v2.billing._contract_update_params",
        False,
    ),
    "MeterEventAdjustmentCreateParams": (
        "stripe.params.v2.billing._meter_event_adjustment_create_params",
        False,
    ),
    "MeterEventAdjustmentCreateParamsCancel": (
        "stripe.params.v2.billing._meter_event_adjustment_create_params",
        False,
    ),
    "MeterEventCreateParams": (
        "stripe.params.v2.billing._meter_event_create_params",
        False,
    ),
    "MeterEventSessionCreateParams": (
        "stripe.params.v2.billing._meter_event_session_create_params",
        False,
    ),
    "MeterEventStreamCreateParams": (
        "stripe.params.v2.billing._meter_event_stream_create_params",
        False,
    ),
    "MeterEventStreamCreateParamsEvent": (
        "stripe.params.v2.billing._meter_event_stream_create_params",
        False,
    ),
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

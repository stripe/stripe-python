# -*- coding: utf-8 -*-
# File copied from our code generator; changes here will be overwritten.
# -*- coding: utf-8 -*-

from typing_extensions import TYPE_CHECKING
from stripe.v2.core._event import (
    UnknownEventNotification as UnknownEventNotification,
)


# The beginning of the section generated from our OpenAPI spec
from importlib import import_module

if TYPE_CHECKING:
    from stripe.events._event_classes import (
        ALL_EVENT_NOTIFICATIONS as ALL_EVENT_NOTIFICATIONS,
    )
    from stripe.events._v1_account_application_authorized_event import (
        V1AccountApplicationAuthorizedEvent as V1AccountApplicationAuthorizedEvent,
        V1AccountApplicationAuthorizedEventNotification as V1AccountApplicationAuthorizedEventNotification,
    )
    from stripe.events._v1_account_application_deauthorized_event import (
        V1AccountApplicationDeauthorizedEvent as V1AccountApplicationDeauthorizedEvent,
        V1AccountApplicationDeauthorizedEventNotification as V1AccountApplicationDeauthorizedEventNotification,
    )
    from stripe.events._v1_account_business_type_changed_event import (
        V1AccountBusinessTypeChangedEvent as V1AccountBusinessTypeChangedEvent,
        V1AccountBusinessTypeChangedEventNotification as V1AccountBusinessTypeChangedEventNotification,
    )
    from stripe.events._v1_account_details_submitted_event import (
        V1AccountDetailsSubmittedEvent as V1AccountDetailsSubmittedEvent,
        V1AccountDetailsSubmittedEventNotification as V1AccountDetailsSubmittedEventNotification,
    )
    from stripe.events._v1_account_external_account_created_event import (
        V1AccountExternalAccountCreatedEvent as V1AccountExternalAccountCreatedEvent,
        V1AccountExternalAccountCreatedEventNotification as V1AccountExternalAccountCreatedEventNotification,
    )
    from stripe.events._v1_account_external_account_default_for_currency_changed_event import (
        V1AccountExternalAccountDefaultForCurrencyChangedEvent as V1AccountExternalAccountDefaultForCurrencyChangedEvent,
        V1AccountExternalAccountDefaultForCurrencyChangedEventNotification as V1AccountExternalAccountDefaultForCurrencyChangedEventNotification,
    )
    from stripe.events._v1_account_external_account_deleted_event import (
        V1AccountExternalAccountDeletedEvent as V1AccountExternalAccountDeletedEvent,
        V1AccountExternalAccountDeletedEventNotification as V1AccountExternalAccountDeletedEventNotification,
    )
    from stripe.events._v1_account_external_account_errored_event import (
        V1AccountExternalAccountErroredEvent as V1AccountExternalAccountErroredEvent,
        V1AccountExternalAccountErroredEventNotification as V1AccountExternalAccountErroredEventNotification,
    )
    from stripe.events._v1_account_external_account_payout_method_added_event import (
        V1AccountExternalAccountPayoutMethodAddedEvent as V1AccountExternalAccountPayoutMethodAddedEvent,
        V1AccountExternalAccountPayoutMethodAddedEventNotification as V1AccountExternalAccountPayoutMethodAddedEventNotification,
    )
    from stripe.events._v1_account_external_account_payout_method_removed_event import (
        V1AccountExternalAccountPayoutMethodRemovedEvent as V1AccountExternalAccountPayoutMethodRemovedEvent,
        V1AccountExternalAccountPayoutMethodRemovedEventNotification as V1AccountExternalAccountPayoutMethodRemovedEventNotification,
    )
    from stripe.events._v1_account_external_account_tokenized_account_number_deactivated_event import (
        V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent as V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent,
        V1AccountExternalAccountTokenizedAccountNumberDeactivatedEventNotification as V1AccountExternalAccountTokenizedAccountNumberDeactivatedEventNotification,
    )
    from stripe.events._v1_account_external_account_updated_event import (
        V1AccountExternalAccountUpdatedEvent as V1AccountExternalAccountUpdatedEvent,
        V1AccountExternalAccountUpdatedEventNotification as V1AccountExternalAccountUpdatedEventNotification,
    )
    from stripe.events._v1_account_external_account_verification_failed_event import (
        V1AccountExternalAccountVerificationFailedEvent as V1AccountExternalAccountVerificationFailedEvent,
        V1AccountExternalAccountVerificationFailedEventNotification as V1AccountExternalAccountVerificationFailedEventNotification,
    )
    from stripe.events._v1_account_requirements_changed_event import (
        V1AccountRequirementsChangedEvent as V1AccountRequirementsChangedEvent,
        V1AccountRequirementsChangedEventNotification as V1AccountRequirementsChangedEventNotification,
    )
    from stripe.events._v1_account_signals_including_delinquency_created_event import (
        V1AccountSignalsIncludingDelinquencyCreatedEvent as V1AccountSignalsIncludingDelinquencyCreatedEvent,
        V1AccountSignalsIncludingDelinquencyCreatedEventNotification as V1AccountSignalsIncludingDelinquencyCreatedEventNotification,
    )
    from stripe.events._v1_account_tos_acceptance_changed_event import (
        V1AccountTosAcceptanceChangedEvent as V1AccountTosAcceptanceChangedEvent,
        V1AccountTosAcceptanceChangedEventNotification as V1AccountTosAcceptanceChangedEventNotification,
    )
    from stripe.events._v1_account_updated_event import (
        V1AccountUpdatedEvent as V1AccountUpdatedEvent,
        V1AccountUpdatedEventNotification as V1AccountUpdatedEventNotification,
    )
    from stripe.events._v1_application_fee_created_event import (
        V1ApplicationFeeCreatedEvent as V1ApplicationFeeCreatedEvent,
        V1ApplicationFeeCreatedEventNotification as V1ApplicationFeeCreatedEventNotification,
    )
    from stripe.events._v1_application_fee_refund_updated_event import (
        V1ApplicationFeeRefundUpdatedEvent as V1ApplicationFeeRefundUpdatedEvent,
        V1ApplicationFeeRefundUpdatedEventNotification as V1ApplicationFeeRefundUpdatedEventNotification,
    )
    from stripe.events._v1_application_fee_refunded_event import (
        V1ApplicationFeeRefundedEvent as V1ApplicationFeeRefundedEvent,
        V1ApplicationFeeRefundedEventNotification as V1ApplicationFeeRefundedEventNotification,
    )
    from stripe.events._v1_balance_available_event import (
        V1BalanceAvailableEvent as V1BalanceAvailableEvent,
        V1BalanceAvailableEventNotification as V1BalanceAvailableEventNotification,
    )
    from stripe.events._v1_balance_settings_updated_event import (
        V1BalanceSettingsUpdatedEvent as V1BalanceSettingsUpdatedEvent,
        V1BalanceSettingsUpdatedEventNotification as V1BalanceSettingsUpdatedEventNotification,
    )
    from stripe.events._v1_billing_alert_triggered_event import (
        V1BillingAlertTriggeredEvent as V1BillingAlertTriggeredEvent,
        V1BillingAlertTriggeredEventNotification as V1BillingAlertTriggeredEventNotification,
    )
    from stripe.events._v1_billing_credit_balance_transaction_created_event import (
        V1BillingCreditBalanceTransactionCreatedEvent as V1BillingCreditBalanceTransactionCreatedEvent,
        V1BillingCreditBalanceTransactionCreatedEventNotification as V1BillingCreditBalanceTransactionCreatedEventNotification,
    )
    from stripe.events._v1_billing_credit_grant_created_event import (
        V1BillingCreditGrantCreatedEvent as V1BillingCreditGrantCreatedEvent,
        V1BillingCreditGrantCreatedEventNotification as V1BillingCreditGrantCreatedEventNotification,
    )
    from stripe.events._v1_billing_credit_grant_expires_at_changed_event import (
        V1BillingCreditGrantExpiresAtChangedEvent as V1BillingCreditGrantExpiresAtChangedEvent,
        V1BillingCreditGrantExpiresAtChangedEventNotification as V1BillingCreditGrantExpiresAtChangedEventNotification,
    )
    from stripe.events._v1_billing_credit_grant_updated_event import (
        V1BillingCreditGrantUpdatedEvent as V1BillingCreditGrantUpdatedEvent,
        V1BillingCreditGrantUpdatedEventNotification as V1BillingCreditGrantUpdatedEventNotification,
    )
    from stripe.events._v1_billing_credit_grant_voided_event import (
        V1BillingCreditGrantVoidedEvent as V1BillingCreditGrantVoidedEvent,
        V1BillingCreditGrantVoidedEventNotification as V1BillingCreditGrantVoidedEventNotification,
    )
    from stripe.events._v1_billing_meter_created_event import (
        V1BillingMeterCreatedEvent as V1BillingMeterCreatedEvent,
        V1BillingMeterCreatedEventNotification as V1BillingMeterCreatedEventNotification,
    )
    from stripe.events._v1_billing_meter_deactivated_event import (
        V1BillingMeterDeactivatedEvent as V1BillingMeterDeactivatedEvent,
        V1BillingMeterDeactivatedEventNotification as V1BillingMeterDeactivatedEventNotification,
    )
    from stripe.events._v1_billing_meter_error_report_triggered_event import (
        V1BillingMeterErrorReportTriggeredEvent as V1BillingMeterErrorReportTriggeredEvent,
        V1BillingMeterErrorReportTriggeredEventNotification as V1BillingMeterErrorReportTriggeredEventNotification,
    )
    from stripe.events._v1_billing_meter_no_meter_found_event import (
        V1BillingMeterNoMeterFoundEvent as V1BillingMeterNoMeterFoundEvent,
        V1BillingMeterNoMeterFoundEventNotification as V1BillingMeterNoMeterFoundEventNotification,
    )
    from stripe.events._v1_billing_meter_reactivated_event import (
        V1BillingMeterReactivatedEvent as V1BillingMeterReactivatedEvent,
        V1BillingMeterReactivatedEventNotification as V1BillingMeterReactivatedEventNotification,
    )
    from stripe.events._v1_billing_meter_updated_event import (
        V1BillingMeterUpdatedEvent as V1BillingMeterUpdatedEvent,
        V1BillingMeterUpdatedEventNotification as V1BillingMeterUpdatedEventNotification,
    )
    from stripe.events._v1_billing_portal_configuration_created_event import (
        V1BillingPortalConfigurationCreatedEvent as V1BillingPortalConfigurationCreatedEvent,
        V1BillingPortalConfigurationCreatedEventNotification as V1BillingPortalConfigurationCreatedEventNotification,
    )
    from stripe.events._v1_billing_portal_configuration_deactivated_event import (
        V1BillingPortalConfigurationDeactivatedEvent as V1BillingPortalConfigurationDeactivatedEvent,
        V1BillingPortalConfigurationDeactivatedEventNotification as V1BillingPortalConfigurationDeactivatedEventNotification,
    )
    from stripe.events._v1_billing_portal_configuration_features_changed_event import (
        V1BillingPortalConfigurationFeaturesChangedEvent as V1BillingPortalConfigurationFeaturesChangedEvent,
        V1BillingPortalConfigurationFeaturesChangedEventNotification as V1BillingPortalConfigurationFeaturesChangedEventNotification,
    )
    from stripe.events._v1_billing_portal_configuration_reactivated_event import (
        V1BillingPortalConfigurationReactivatedEvent as V1BillingPortalConfigurationReactivatedEvent,
        V1BillingPortalConfigurationReactivatedEventNotification as V1BillingPortalConfigurationReactivatedEventNotification,
    )
    from stripe.events._v1_billing_portal_configuration_updated_event import (
        V1BillingPortalConfigurationUpdatedEvent as V1BillingPortalConfigurationUpdatedEvent,
        V1BillingPortalConfigurationUpdatedEventNotification as V1BillingPortalConfigurationUpdatedEventNotification,
    )
    from stripe.events._v1_billing_portal_session_created_event import (
        V1BillingPortalSessionCreatedEvent as V1BillingPortalSessionCreatedEvent,
        V1BillingPortalSessionCreatedEventNotification as V1BillingPortalSessionCreatedEventNotification,
    )
    from stripe.events._v1_capability_active_event import (
        V1CapabilityActiveEvent as V1CapabilityActiveEvent,
        V1CapabilityActiveEventNotification as V1CapabilityActiveEventNotification,
    )
    from stripe.events._v1_capability_inactive_event import (
        V1CapabilityInactiveEvent as V1CapabilityInactiveEvent,
        V1CapabilityInactiveEventNotification as V1CapabilityInactiveEventNotification,
    )
    from stripe.events._v1_capability_requirements_changed_event import (
        V1CapabilityRequirementsChangedEvent as V1CapabilityRequirementsChangedEvent,
        V1CapabilityRequirementsChangedEventNotification as V1CapabilityRequirementsChangedEventNotification,
    )
    from stripe.events._v1_capability_unrequested_event import (
        V1CapabilityUnrequestedEvent as V1CapabilityUnrequestedEvent,
        V1CapabilityUnrequestedEventNotification as V1CapabilityUnrequestedEventNotification,
    )
    from stripe.events._v1_capability_updated_event import (
        V1CapabilityUpdatedEvent as V1CapabilityUpdatedEvent,
        V1CapabilityUpdatedEventNotification as V1CapabilityUpdatedEventNotification,
    )
    from stripe.events._v1_cash_balance_funds_available_event import (
        V1CashBalanceFundsAvailableEvent as V1CashBalanceFundsAvailableEvent,
        V1CashBalanceFundsAvailableEventNotification as V1CashBalanceFundsAvailableEventNotification,
    )
    from stripe.events._v1_charge_balance_transaction_created_event import (
        V1ChargeBalanceTransactionCreatedEvent as V1ChargeBalanceTransactionCreatedEvent,
        V1ChargeBalanceTransactionCreatedEventNotification as V1ChargeBalanceTransactionCreatedEventNotification,
    )
    from stripe.events._v1_charge_captured_event import (
        V1ChargeCapturedEvent as V1ChargeCapturedEvent,
        V1ChargeCapturedEventNotification as V1ChargeCapturedEventNotification,
    )
    from stripe.events._v1_charge_dispute_appeal_needs_response_event import (
        V1ChargeDisputeAppealNeedsResponseEvent as V1ChargeDisputeAppealNeedsResponseEvent,
        V1ChargeDisputeAppealNeedsResponseEventNotification as V1ChargeDisputeAppealNeedsResponseEventNotification,
    )
    from stripe.events._v1_charge_dispute_appeal_under_review_event import (
        V1ChargeDisputeAppealUnderReviewEvent as V1ChargeDisputeAppealUnderReviewEvent,
        V1ChargeDisputeAppealUnderReviewEventNotification as V1ChargeDisputeAppealUnderReviewEventNotification,
    )
    from stripe.events._v1_charge_dispute_closed_event import (
        V1ChargeDisputeClosedEvent as V1ChargeDisputeClosedEvent,
        V1ChargeDisputeClosedEventNotification as V1ChargeDisputeClosedEventNotification,
    )
    from stripe.events._v1_charge_dispute_created_event import (
        V1ChargeDisputeCreatedEvent as V1ChargeDisputeCreatedEvent,
        V1ChargeDisputeCreatedEventNotification as V1ChargeDisputeCreatedEventNotification,
    )
    from stripe.events._v1_charge_dispute_enhanced_eligibility_changed_event import (
        V1ChargeDisputeEnhancedEligibilityChangedEvent as V1ChargeDisputeEnhancedEligibilityChangedEvent,
        V1ChargeDisputeEnhancedEligibilityChangedEventNotification as V1ChargeDisputeEnhancedEligibilityChangedEventNotification,
    )
    from stripe.events._v1_charge_dispute_evidence_due_by_changed_event import (
        V1ChargeDisputeEvidenceDueByChangedEvent as V1ChargeDisputeEvidenceDueByChangedEvent,
        V1ChargeDisputeEvidenceDueByChangedEventNotification as V1ChargeDisputeEvidenceDueByChangedEventNotification,
    )
    from stripe.events._v1_charge_dispute_funds_reinstated_event import (
        V1ChargeDisputeFundsReinstatedEvent as V1ChargeDisputeFundsReinstatedEvent,
        V1ChargeDisputeFundsReinstatedEventNotification as V1ChargeDisputeFundsReinstatedEventNotification,
    )
    from stripe.events._v1_charge_dispute_funds_withdrawn_event import (
        V1ChargeDisputeFundsWithdrawnEvent as V1ChargeDisputeFundsWithdrawnEvent,
        V1ChargeDisputeFundsWithdrawnEventNotification as V1ChargeDisputeFundsWithdrawnEventNotification,
    )
    from stripe.events._v1_charge_dispute_lost_event import (
        V1ChargeDisputeLostEvent as V1ChargeDisputeLostEvent,
        V1ChargeDisputeLostEventNotification as V1ChargeDisputeLostEventNotification,
    )
    from stripe.events._v1_charge_dispute_needs_response_event import (
        V1ChargeDisputeNeedsResponseEvent as V1ChargeDisputeNeedsResponseEvent,
        V1ChargeDisputeNeedsResponseEventNotification as V1ChargeDisputeNeedsResponseEventNotification,
    )
    from stripe.events._v1_charge_dispute_prevented_event import (
        V1ChargeDisputePreventedEvent as V1ChargeDisputePreventedEvent,
        V1ChargeDisputePreventedEventNotification as V1ChargeDisputePreventedEventNotification,
    )
    from stripe.events._v1_charge_dispute_smart_disputes_available_event import (
        V1ChargeDisputeSmartDisputesAvailableEvent as V1ChargeDisputeSmartDisputesAvailableEvent,
        V1ChargeDisputeSmartDisputesAvailableEventNotification as V1ChargeDisputeSmartDisputesAvailableEventNotification,
    )
    from stripe.events._v1_charge_dispute_smart_disputes_requires_evidence_event import (
        V1ChargeDisputeSmartDisputesRequiresEvidenceEvent as V1ChargeDisputeSmartDisputesRequiresEvidenceEvent,
        V1ChargeDisputeSmartDisputesRequiresEvidenceEventNotification as V1ChargeDisputeSmartDisputesRequiresEvidenceEventNotification,
    )
    from stripe.events._v1_charge_dispute_smart_disputes_unavailable_event import (
        V1ChargeDisputeSmartDisputesUnavailableEvent as V1ChargeDisputeSmartDisputesUnavailableEvent,
        V1ChargeDisputeSmartDisputesUnavailableEventNotification as V1ChargeDisputeSmartDisputesUnavailableEventNotification,
    )
    from stripe.events._v1_charge_dispute_under_review_event import (
        V1ChargeDisputeUnderReviewEvent as V1ChargeDisputeUnderReviewEvent,
        V1ChargeDisputeUnderReviewEventNotification as V1ChargeDisputeUnderReviewEventNotification,
    )
    from stripe.events._v1_charge_dispute_updated_event import (
        V1ChargeDisputeUpdatedEvent as V1ChargeDisputeUpdatedEvent,
        V1ChargeDisputeUpdatedEventNotification as V1ChargeDisputeUpdatedEventNotification,
    )
    from stripe.events._v1_charge_dispute_warning_closed_event import (
        V1ChargeDisputeWarningClosedEvent as V1ChargeDisputeWarningClosedEvent,
        V1ChargeDisputeWarningClosedEventNotification as V1ChargeDisputeWarningClosedEventNotification,
    )
    from stripe.events._v1_charge_dispute_warning_needs_response_event import (
        V1ChargeDisputeWarningNeedsResponseEvent as V1ChargeDisputeWarningNeedsResponseEvent,
        V1ChargeDisputeWarningNeedsResponseEventNotification as V1ChargeDisputeWarningNeedsResponseEventNotification,
    )
    from stripe.events._v1_charge_dispute_warning_under_review_event import (
        V1ChargeDisputeWarningUnderReviewEvent as V1ChargeDisputeWarningUnderReviewEvent,
        V1ChargeDisputeWarningUnderReviewEventNotification as V1ChargeDisputeWarningUnderReviewEventNotification,
    )
    from stripe.events._v1_charge_dispute_won_event import (
        V1ChargeDisputeWonEvent as V1ChargeDisputeWonEvent,
        V1ChargeDisputeWonEventNotification as V1ChargeDisputeWonEventNotification,
    )
    from stripe.events._v1_charge_disputed_event import (
        V1ChargeDisputedEvent as V1ChargeDisputedEvent,
        V1ChargeDisputedEventNotification as V1ChargeDisputedEventNotification,
    )
    from stripe.events._v1_charge_expired_event import (
        V1ChargeExpiredEvent as V1ChargeExpiredEvent,
        V1ChargeExpiredEventNotification as V1ChargeExpiredEventNotification,
    )
    from stripe.events._v1_charge_failed_event import (
        V1ChargeFailedEvent as V1ChargeFailedEvent,
        V1ChargeFailedEventNotification as V1ChargeFailedEventNotification,
    )
    from stripe.events._v1_charge_fraud_details_updated_event import (
        V1ChargeFraudDetailsUpdatedEvent as V1ChargeFraudDetailsUpdatedEvent,
        V1ChargeFraudDetailsUpdatedEventNotification as V1ChargeFraudDetailsUpdatedEventNotification,
    )
    from stripe.events._v1_charge_pending_event import (
        V1ChargePendingEvent as V1ChargePendingEvent,
        V1ChargePendingEventNotification as V1ChargePendingEventNotification,
    )
    from stripe.events._v1_charge_reauthorization_failed_event import (
        V1ChargeReauthorizationFailedEvent as V1ChargeReauthorizationFailedEvent,
        V1ChargeReauthorizationFailedEventNotification as V1ChargeReauthorizationFailedEventNotification,
    )
    from stripe.events._v1_charge_reauthorization_succeeded_event import (
        V1ChargeReauthorizationSucceededEvent as V1ChargeReauthorizationSucceededEvent,
        V1ChargeReauthorizationSucceededEventNotification as V1ChargeReauthorizationSucceededEventNotification,
    )
    from stripe.events._v1_charge_refund_updated_event import (
        V1ChargeRefundUpdatedEvent as V1ChargeRefundUpdatedEvent,
        V1ChargeRefundUpdatedEventNotification as V1ChargeRefundUpdatedEventNotification,
    )
    from stripe.events._v1_charge_refunded_event import (
        V1ChargeRefundedEvent as V1ChargeRefundedEvent,
        V1ChargeRefundedEventNotification as V1ChargeRefundedEventNotification,
    )
    from stripe.events._v1_charge_succeeded_event import (
        V1ChargeSucceededEvent as V1ChargeSucceededEvent,
        V1ChargeSucceededEventNotification as V1ChargeSucceededEventNotification,
    )
    from stripe.events._v1_charge_updated_event import (
        V1ChargeUpdatedEvent as V1ChargeUpdatedEvent,
        V1ChargeUpdatedEventNotification as V1ChargeUpdatedEventNotification,
    )
    from stripe.events._v1_checkout_session_async_payment_failed_event import (
        V1CheckoutSessionAsyncPaymentFailedEvent as V1CheckoutSessionAsyncPaymentFailedEvent,
        V1CheckoutSessionAsyncPaymentFailedEventNotification as V1CheckoutSessionAsyncPaymentFailedEventNotification,
    )
    from stripe.events._v1_checkout_session_async_payment_succeeded_event import (
        V1CheckoutSessionAsyncPaymentSucceededEvent as V1CheckoutSessionAsyncPaymentSucceededEvent,
        V1CheckoutSessionAsyncPaymentSucceededEventNotification as V1CheckoutSessionAsyncPaymentSucceededEventNotification,
    )
    from stripe.events._v1_checkout_session_completed_event import (
        V1CheckoutSessionCompletedEvent as V1CheckoutSessionCompletedEvent,
        V1CheckoutSessionCompletedEventNotification as V1CheckoutSessionCompletedEventNotification,
    )
    from stripe.events._v1_checkout_session_created_event import (
        V1CheckoutSessionCreatedEvent as V1CheckoutSessionCreatedEvent,
        V1CheckoutSessionCreatedEventNotification as V1CheckoutSessionCreatedEventNotification,
    )
    from stripe.events._v1_checkout_session_expired_event import (
        V1CheckoutSessionExpiredEvent as V1CheckoutSessionExpiredEvent,
        V1CheckoutSessionExpiredEventNotification as V1CheckoutSessionExpiredEventNotification,
    )
    from stripe.events._v1_climate_order_canceled_event import (
        V1ClimateOrderCanceledEvent as V1ClimateOrderCanceledEvent,
        V1ClimateOrderCanceledEventNotification as V1ClimateOrderCanceledEventNotification,
    )
    from stripe.events._v1_climate_order_created_event import (
        V1ClimateOrderCreatedEvent as V1ClimateOrderCreatedEvent,
        V1ClimateOrderCreatedEventNotification as V1ClimateOrderCreatedEventNotification,
    )
    from stripe.events._v1_climate_order_delayed_event import (
        V1ClimateOrderDelayedEvent as V1ClimateOrderDelayedEvent,
        V1ClimateOrderDelayedEventNotification as V1ClimateOrderDelayedEventNotification,
    )
    from stripe.events._v1_climate_order_delivered_event import (
        V1ClimateOrderDeliveredEvent as V1ClimateOrderDeliveredEvent,
        V1ClimateOrderDeliveredEventNotification as V1ClimateOrderDeliveredEventNotification,
    )
    from stripe.events._v1_climate_order_product_substituted_event import (
        V1ClimateOrderProductSubstitutedEvent as V1ClimateOrderProductSubstitutedEvent,
        V1ClimateOrderProductSubstitutedEventNotification as V1ClimateOrderProductSubstitutedEventNotification,
    )
    from stripe.events._v1_climate_product_created_event import (
        V1ClimateProductCreatedEvent as V1ClimateProductCreatedEvent,
        V1ClimateProductCreatedEventNotification as V1ClimateProductCreatedEventNotification,
    )
    from stripe.events._v1_climate_product_pricing_updated_event import (
        V1ClimateProductPricingUpdatedEvent as V1ClimateProductPricingUpdatedEvent,
        V1ClimateProductPricingUpdatedEventNotification as V1ClimateProductPricingUpdatedEventNotification,
    )
    from stripe.events._v1_coupon_created_event import (
        V1CouponCreatedEvent as V1CouponCreatedEvent,
        V1CouponCreatedEventNotification as V1CouponCreatedEventNotification,
    )
    from stripe.events._v1_coupon_deleted_event import (
        V1CouponDeletedEvent as V1CouponDeletedEvent,
        V1CouponDeletedEventNotification as V1CouponDeletedEventNotification,
    )
    from stripe.events._v1_coupon_updated_event import (
        V1CouponUpdatedEvent as V1CouponUpdatedEvent,
        V1CouponUpdatedEventNotification as V1CouponUpdatedEventNotification,
    )
    from stripe.events._v1_credit_note_created_event import (
        V1CreditNoteCreatedEvent as V1CreditNoteCreatedEvent,
        V1CreditNoteCreatedEventNotification as V1CreditNoteCreatedEventNotification,
    )
    from stripe.events._v1_credit_note_updated_event import (
        V1CreditNoteUpdatedEvent as V1CreditNoteUpdatedEvent,
        V1CreditNoteUpdatedEventNotification as V1CreditNoteUpdatedEventNotification,
    )
    from stripe.events._v1_credit_note_voided_event import (
        V1CreditNoteVoidedEvent as V1CreditNoteVoidedEvent,
        V1CreditNoteVoidedEventNotification as V1CreditNoteVoidedEventNotification,
    )
    from stripe.events._v1_customer_address_changed_event import (
        V1CustomerAddressChangedEvent as V1CustomerAddressChangedEvent,
        V1CustomerAddressChangedEventNotification as V1CustomerAddressChangedEventNotification,
    )
    from stripe.events._v1_customer_cash_balance_transaction_created_event import (
        V1CustomerCashBalanceTransactionCreatedEvent as V1CustomerCashBalanceTransactionCreatedEvent,
        V1CustomerCashBalanceTransactionCreatedEventNotification as V1CustomerCashBalanceTransactionCreatedEventNotification,
    )
    from stripe.events._v1_customer_created_event import (
        V1CustomerCreatedEvent as V1CustomerCreatedEvent,
        V1CustomerCreatedEventNotification as V1CustomerCreatedEventNotification,
    )
    from stripe.events._v1_customer_default_source_changed_event import (
        V1CustomerDefaultSourceChangedEvent as V1CustomerDefaultSourceChangedEvent,
        V1CustomerDefaultSourceChangedEventNotification as V1CustomerDefaultSourceChangedEventNotification,
    )
    from stripe.events._v1_customer_deleted_event import (
        V1CustomerDeletedEvent as V1CustomerDeletedEvent,
        V1CustomerDeletedEventNotification as V1CustomerDeletedEventNotification,
    )
    from stripe.events._v1_customer_delinquent_event import (
        V1CustomerDelinquentEvent as V1CustomerDelinquentEvent,
        V1CustomerDelinquentEventNotification as V1CustomerDelinquentEventNotification,
    )
    from stripe.events._v1_customer_discount_source_changed_event import (
        V1CustomerDiscountSourceChangedEvent as V1CustomerDiscountSourceChangedEvent,
        V1CustomerDiscountSourceChangedEventNotification as V1CustomerDiscountSourceChangedEventNotification,
    )
    from stripe.events._v1_customer_invoice_settings_changed_event import (
        V1CustomerInvoiceSettingsChangedEvent as V1CustomerInvoiceSettingsChangedEvent,
        V1CustomerInvoiceSettingsChangedEventNotification as V1CustomerInvoiceSettingsChangedEventNotification,
    )
    from stripe.events._v1_customer_no_longer_delinquent_event import (
        V1CustomerNoLongerDelinquentEvent as V1CustomerNoLongerDelinquentEvent,
        V1CustomerNoLongerDelinquentEventNotification as V1CustomerNoLongerDelinquentEventNotification,
    )
    from stripe.events._v1_customer_no_longer_tax_exempt_event import (
        V1CustomerNoLongerTaxExemptEvent as V1CustomerNoLongerTaxExemptEvent,
        V1CustomerNoLongerTaxExemptEventNotification as V1CustomerNoLongerTaxExemptEventNotification,
    )
    from stripe.events._v1_customer_source_errored_event import (
        V1CustomerSourceErroredEvent as V1CustomerSourceErroredEvent,
        V1CustomerSourceErroredEventNotification as V1CustomerSourceErroredEventNotification,
    )
    from stripe.events._v1_customer_source_expiration_changed_event import (
        V1CustomerSourceExpirationChangedEvent as V1CustomerSourceExpirationChangedEvent,
        V1CustomerSourceExpirationChangedEventNotification as V1CustomerSourceExpirationChangedEventNotification,
    )
    from stripe.events._v1_customer_source_tokenized_account_number_deactivated_event import (
        V1CustomerSourceTokenizedAccountNumberDeactivatedEvent as V1CustomerSourceTokenizedAccountNumberDeactivatedEvent,
        V1CustomerSourceTokenizedAccountNumberDeactivatedEventNotification as V1CustomerSourceTokenizedAccountNumberDeactivatedEventNotification,
    )
    from stripe.events._v1_customer_source_validated_event import (
        V1CustomerSourceValidatedEvent as V1CustomerSourceValidatedEvent,
        V1CustomerSourceValidatedEventNotification as V1CustomerSourceValidatedEventNotification,
    )
    from stripe.events._v1_customer_source_verification_failed_event import (
        V1CustomerSourceVerificationFailedEvent as V1CustomerSourceVerificationFailedEvent,
        V1CustomerSourceVerificationFailedEventNotification as V1CustomerSourceVerificationFailedEventNotification,
    )
    from stripe.events._v1_customer_source_verified_event import (
        V1CustomerSourceVerifiedEvent as V1CustomerSourceVerifiedEvent,
        V1CustomerSourceVerifiedEventNotification as V1CustomerSourceVerifiedEventNotification,
    )
    from stripe.events._v1_customer_subscription_active_event import (
        V1CustomerSubscriptionActiveEvent as V1CustomerSubscriptionActiveEvent,
        V1CustomerSubscriptionActiveEventNotification as V1CustomerSubscriptionActiveEventNotification,
    )
    from stripe.events._v1_customer_subscription_cancel_at_changed_event import (
        V1CustomerSubscriptionCancelAtChangedEvent as V1CustomerSubscriptionCancelAtChangedEvent,
        V1CustomerSubscriptionCancelAtChangedEventNotification as V1CustomerSubscriptionCancelAtChangedEventNotification,
    )
    from stripe.events._v1_customer_subscription_created_event import (
        V1CustomerSubscriptionCreatedEvent as V1CustomerSubscriptionCreatedEvent,
        V1CustomerSubscriptionCreatedEventNotification as V1CustomerSubscriptionCreatedEventNotification,
    )
    from stripe.events._v1_customer_subscription_default_payment_method_changed_event import (
        V1CustomerSubscriptionDefaultPaymentMethodChangedEvent as V1CustomerSubscriptionDefaultPaymentMethodChangedEvent,
        V1CustomerSubscriptionDefaultPaymentMethodChangedEventNotification as V1CustomerSubscriptionDefaultPaymentMethodChangedEventNotification,
    )
    from stripe.events._v1_customer_subscription_deleted_event import (
        V1CustomerSubscriptionDeletedEvent as V1CustomerSubscriptionDeletedEvent,
        V1CustomerSubscriptionDeletedEventNotification as V1CustomerSubscriptionDeletedEventNotification,
    )
    from stripe.events._v1_customer_subscription_incomplete_event import (
        V1CustomerSubscriptionIncompleteEvent as V1CustomerSubscriptionIncompleteEvent,
        V1CustomerSubscriptionIncompleteEventNotification as V1CustomerSubscriptionIncompleteEventNotification,
    )
    from stripe.events._v1_customer_subscription_incomplete_expired_event import (
        V1CustomerSubscriptionIncompleteExpiredEvent as V1CustomerSubscriptionIncompleteExpiredEvent,
        V1CustomerSubscriptionIncompleteExpiredEventNotification as V1CustomerSubscriptionIncompleteExpiredEventNotification,
    )
    from stripe.events._v1_customer_subscription_item_added_event import (
        V1CustomerSubscriptionItemAddedEvent as V1CustomerSubscriptionItemAddedEvent,
        V1CustomerSubscriptionItemAddedEventNotification as V1CustomerSubscriptionItemAddedEventNotification,
    )
    from stripe.events._v1_customer_subscription_item_price_changed_event import (
        V1CustomerSubscriptionItemPriceChangedEvent as V1CustomerSubscriptionItemPriceChangedEvent,
        V1CustomerSubscriptionItemPriceChangedEventNotification as V1CustomerSubscriptionItemPriceChangedEventNotification,
    )
    from stripe.events._v1_customer_subscription_item_quantity_changed_event import (
        V1CustomerSubscriptionItemQuantityChangedEvent as V1CustomerSubscriptionItemQuantityChangedEvent,
        V1CustomerSubscriptionItemQuantityChangedEventNotification as V1CustomerSubscriptionItemQuantityChangedEventNotification,
    )
    from stripe.events._v1_customer_subscription_item_removed_event import (
        V1CustomerSubscriptionItemRemovedEvent as V1CustomerSubscriptionItemRemovedEvent,
        V1CustomerSubscriptionItemRemovedEventNotification as V1CustomerSubscriptionItemRemovedEventNotification,
    )
    from stripe.events._v1_customer_subscription_item_tax_rates_changed_event import (
        V1CustomerSubscriptionItemTaxRatesChangedEvent as V1CustomerSubscriptionItemTaxRatesChangedEvent,
        V1CustomerSubscriptionItemTaxRatesChangedEventNotification as V1CustomerSubscriptionItemTaxRatesChangedEventNotification,
    )
    from stripe.events._v1_customer_subscription_past_due_event import (
        V1CustomerSubscriptionPastDueEvent as V1CustomerSubscriptionPastDueEvent,
        V1CustomerSubscriptionPastDueEventNotification as V1CustomerSubscriptionPastDueEventNotification,
    )
    from stripe.events._v1_customer_subscription_paused_event import (
        V1CustomerSubscriptionPausedEvent as V1CustomerSubscriptionPausedEvent,
        V1CustomerSubscriptionPausedEventNotification as V1CustomerSubscriptionPausedEventNotification,
    )
    from stripe.events._v1_customer_subscription_pending_update_applied_event import (
        V1CustomerSubscriptionPendingUpdateAppliedEvent as V1CustomerSubscriptionPendingUpdateAppliedEvent,
        V1CustomerSubscriptionPendingUpdateAppliedEventNotification as V1CustomerSubscriptionPendingUpdateAppliedEventNotification,
    )
    from stripe.events._v1_customer_subscription_pending_update_expired_event import (
        V1CustomerSubscriptionPendingUpdateExpiredEvent as V1CustomerSubscriptionPendingUpdateExpiredEvent,
        V1CustomerSubscriptionPendingUpdateExpiredEventNotification as V1CustomerSubscriptionPendingUpdateExpiredEventNotification,
    )
    from stripe.events._v1_customer_subscription_resumed_event import (
        V1CustomerSubscriptionResumedEvent as V1CustomerSubscriptionResumedEvent,
        V1CustomerSubscriptionResumedEventNotification as V1CustomerSubscriptionResumedEventNotification,
    )
    from stripe.events._v1_customer_subscription_trial_end_changed_event import (
        V1CustomerSubscriptionTrialEndChangedEvent as V1CustomerSubscriptionTrialEndChangedEvent,
        V1CustomerSubscriptionTrialEndChangedEventNotification as V1CustomerSubscriptionTrialEndChangedEventNotification,
    )
    from stripe.events._v1_customer_subscription_trial_will_end_event import (
        V1CustomerSubscriptionTrialWillEndEvent as V1CustomerSubscriptionTrialWillEndEvent,
        V1CustomerSubscriptionTrialWillEndEventNotification as V1CustomerSubscriptionTrialWillEndEventNotification,
    )
    from stripe.events._v1_customer_subscription_trialing_event import (
        V1CustomerSubscriptionTrialingEvent as V1CustomerSubscriptionTrialingEvent,
        V1CustomerSubscriptionTrialingEventNotification as V1CustomerSubscriptionTrialingEventNotification,
    )
    from stripe.events._v1_customer_subscription_unpaid_event import (
        V1CustomerSubscriptionUnpaidEvent as V1CustomerSubscriptionUnpaidEvent,
        V1CustomerSubscriptionUnpaidEventNotification as V1CustomerSubscriptionUnpaidEventNotification,
    )
    from stripe.events._v1_customer_subscription_updated_event import (
        V1CustomerSubscriptionUpdatedEvent as V1CustomerSubscriptionUpdatedEvent,
        V1CustomerSubscriptionUpdatedEventNotification as V1CustomerSubscriptionUpdatedEventNotification,
    )
    from stripe.events._v1_customer_tax_exempt_event import (
        V1CustomerTaxExemptEvent as V1CustomerTaxExemptEvent,
        V1CustomerTaxExemptEventNotification as V1CustomerTaxExemptEventNotification,
    )
    from stripe.events._v1_customer_tax_exempt_reverse_event import (
        V1CustomerTaxExemptReverseEvent as V1CustomerTaxExemptReverseEvent,
        V1CustomerTaxExemptReverseEventNotification as V1CustomerTaxExemptReverseEventNotification,
    )
    from stripe.events._v1_customer_tax_id_created_event import (
        V1CustomerTaxIdCreatedEvent as V1CustomerTaxIdCreatedEvent,
        V1CustomerTaxIdCreatedEventNotification as V1CustomerTaxIdCreatedEventNotification,
    )
    from stripe.events._v1_customer_tax_id_deleted_event import (
        V1CustomerTaxIdDeletedEvent as V1CustomerTaxIdDeletedEvent,
        V1CustomerTaxIdDeletedEventNotification as V1CustomerTaxIdDeletedEventNotification,
    )
    from stripe.events._v1_customer_tax_id_unavailable_event import (
        V1CustomerTaxIdUnavailableEvent as V1CustomerTaxIdUnavailableEvent,
        V1CustomerTaxIdUnavailableEventNotification as V1CustomerTaxIdUnavailableEventNotification,
    )
    from stripe.events._v1_customer_tax_id_unverified_event import (
        V1CustomerTaxIdUnverifiedEvent as V1CustomerTaxIdUnverifiedEvent,
        V1CustomerTaxIdUnverifiedEventNotification as V1CustomerTaxIdUnverifiedEventNotification,
    )
    from stripe.events._v1_customer_tax_id_updated_event import (
        V1CustomerTaxIdUpdatedEvent as V1CustomerTaxIdUpdatedEvent,
        V1CustomerTaxIdUpdatedEventNotification as V1CustomerTaxIdUpdatedEventNotification,
    )
    from stripe.events._v1_customer_tax_id_verified_event import (
        V1CustomerTaxIdVerifiedEvent as V1CustomerTaxIdVerifiedEvent,
        V1CustomerTaxIdVerifiedEventNotification as V1CustomerTaxIdVerifiedEventNotification,
    )
    from stripe.events._v1_customer_updated_event import (
        V1CustomerUpdatedEvent as V1CustomerUpdatedEvent,
        V1CustomerUpdatedEventNotification as V1CustomerUpdatedEventNotification,
    )
    from stripe.events._v1_entitlements_active_entitlement_summary_entitlement_added_event import (
        V1EntitlementsActiveEntitlementSummaryEntitlementAddedEvent as V1EntitlementsActiveEntitlementSummaryEntitlementAddedEvent,
        V1EntitlementsActiveEntitlementSummaryEntitlementAddedEventNotification as V1EntitlementsActiveEntitlementSummaryEntitlementAddedEventNotification,
    )
    from stripe.events._v1_entitlements_active_entitlement_summary_entitlement_removed_event import (
        V1EntitlementsActiveEntitlementSummaryEntitlementRemovedEvent as V1EntitlementsActiveEntitlementSummaryEntitlementRemovedEvent,
        V1EntitlementsActiveEntitlementSummaryEntitlementRemovedEventNotification as V1EntitlementsActiveEntitlementSummaryEntitlementRemovedEventNotification,
    )
    from stripe.events._v1_entitlements_active_entitlement_summary_updated_event import (
        V1EntitlementsActiveEntitlementSummaryUpdatedEvent as V1EntitlementsActiveEntitlementSummaryUpdatedEvent,
        V1EntitlementsActiveEntitlementSummaryUpdatedEventNotification as V1EntitlementsActiveEntitlementSummaryUpdatedEventNotification,
    )
    from stripe.events._v1_file_created_event import (
        V1FileCreatedEvent as V1FileCreatedEvent,
        V1FileCreatedEventNotification as V1FileCreatedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_account_numbers_updated_event import (
        V1FinancialConnectionsAccountAccountNumbersUpdatedEvent as V1FinancialConnectionsAccountAccountNumbersUpdatedEvent,
        V1FinancialConnectionsAccountAccountNumbersUpdatedEventNotification as V1FinancialConnectionsAccountAccountNumbersUpdatedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_balance_refresh_failed_event import (
        V1FinancialConnectionsAccountBalanceRefreshFailedEvent as V1FinancialConnectionsAccountBalanceRefreshFailedEvent,
        V1FinancialConnectionsAccountBalanceRefreshFailedEventNotification as V1FinancialConnectionsAccountBalanceRefreshFailedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_balance_refresh_succeeded_event import (
        V1FinancialConnectionsAccountBalanceRefreshSucceededEvent as V1FinancialConnectionsAccountBalanceRefreshSucceededEvent,
        V1FinancialConnectionsAccountBalanceRefreshSucceededEventNotification as V1FinancialConnectionsAccountBalanceRefreshSucceededEventNotification,
    )
    from stripe.events._v1_financial_connections_account_created_event import (
        V1FinancialConnectionsAccountCreatedEvent as V1FinancialConnectionsAccountCreatedEvent,
        V1FinancialConnectionsAccountCreatedEventNotification as V1FinancialConnectionsAccountCreatedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_deactivated_event import (
        V1FinancialConnectionsAccountDeactivatedEvent as V1FinancialConnectionsAccountDeactivatedEvent,
        V1FinancialConnectionsAccountDeactivatedEventNotification as V1FinancialConnectionsAccountDeactivatedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_disconnected_event import (
        V1FinancialConnectionsAccountDisconnectedEvent as V1FinancialConnectionsAccountDisconnectedEvent,
        V1FinancialConnectionsAccountDisconnectedEventNotification as V1FinancialConnectionsAccountDisconnectedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_expected_deactivation_date_updated_event import (
        V1FinancialConnectionsAccountExpectedDeactivationDateUpdatedEvent as V1FinancialConnectionsAccountExpectedDeactivationDateUpdatedEvent,
        V1FinancialConnectionsAccountExpectedDeactivationDateUpdatedEventNotification as V1FinancialConnectionsAccountExpectedDeactivationDateUpdatedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_inferred_balances_refresh_failed_event import (
        V1FinancialConnectionsAccountInferredBalancesRefreshFailedEvent as V1FinancialConnectionsAccountInferredBalancesRefreshFailedEvent,
        V1FinancialConnectionsAccountInferredBalancesRefreshFailedEventNotification as V1FinancialConnectionsAccountInferredBalancesRefreshFailedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_inferred_balances_refresh_succeeded_event import (
        V1FinancialConnectionsAccountInferredBalancesRefreshSucceededEvent as V1FinancialConnectionsAccountInferredBalancesRefreshSucceededEvent,
        V1FinancialConnectionsAccountInferredBalancesRefreshSucceededEventNotification as V1FinancialConnectionsAccountInferredBalancesRefreshSucceededEventNotification,
    )
    from stripe.events._v1_financial_connections_account_ownership_refresh_failed_event import (
        V1FinancialConnectionsAccountOwnershipRefreshFailedEvent as V1FinancialConnectionsAccountOwnershipRefreshFailedEvent,
        V1FinancialConnectionsAccountOwnershipRefreshFailedEventNotification as V1FinancialConnectionsAccountOwnershipRefreshFailedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_ownership_refresh_succeeded_event import (
        V1FinancialConnectionsAccountOwnershipRefreshSucceededEvent as V1FinancialConnectionsAccountOwnershipRefreshSucceededEvent,
        V1FinancialConnectionsAccountOwnershipRefreshSucceededEventNotification as V1FinancialConnectionsAccountOwnershipRefreshSucceededEventNotification,
    )
    from stripe.events._v1_financial_connections_account_reactivated_event import (
        V1FinancialConnectionsAccountReactivatedEvent as V1FinancialConnectionsAccountReactivatedEvent,
        V1FinancialConnectionsAccountReactivatedEventNotification as V1FinancialConnectionsAccountReactivatedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_refreshed_balance_event import (
        V1FinancialConnectionsAccountRefreshedBalanceEvent as V1FinancialConnectionsAccountRefreshedBalanceEvent,
        V1FinancialConnectionsAccountRefreshedBalanceEventNotification as V1FinancialConnectionsAccountRefreshedBalanceEventNotification,
    )
    from stripe.events._v1_financial_connections_account_refreshed_ownership_event import (
        V1FinancialConnectionsAccountRefreshedOwnershipEvent as V1FinancialConnectionsAccountRefreshedOwnershipEvent,
        V1FinancialConnectionsAccountRefreshedOwnershipEventNotification as V1FinancialConnectionsAccountRefreshedOwnershipEventNotification,
    )
    from stripe.events._v1_financial_connections_account_refreshed_transactions_event import (
        V1FinancialConnectionsAccountRefreshedTransactionsEvent as V1FinancialConnectionsAccountRefreshedTransactionsEvent,
        V1FinancialConnectionsAccountRefreshedTransactionsEventNotification as V1FinancialConnectionsAccountRefreshedTransactionsEventNotification,
    )
    from stripe.events._v1_financial_connections_account_risk_intelligence_refresh_failed_event import (
        V1FinancialConnectionsAccountRiskIntelligenceRefreshFailedEvent as V1FinancialConnectionsAccountRiskIntelligenceRefreshFailedEvent,
        V1FinancialConnectionsAccountRiskIntelligenceRefreshFailedEventNotification as V1FinancialConnectionsAccountRiskIntelligenceRefreshFailedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_risk_intelligence_refresh_succeeded_event import (
        V1FinancialConnectionsAccountRiskIntelligenceRefreshSucceededEvent as V1FinancialConnectionsAccountRiskIntelligenceRefreshSucceededEvent,
        V1FinancialConnectionsAccountRiskIntelligenceRefreshSucceededEventNotification as V1FinancialConnectionsAccountRiskIntelligenceRefreshSucceededEventNotification,
    )
    from stripe.events._v1_financial_connections_account_supported_payment_method_types_updated_event import (
        V1FinancialConnectionsAccountSupportedPaymentMethodTypesUpdatedEvent as V1FinancialConnectionsAccountSupportedPaymentMethodTypesUpdatedEvent,
        V1FinancialConnectionsAccountSupportedPaymentMethodTypesUpdatedEventNotification as V1FinancialConnectionsAccountSupportedPaymentMethodTypesUpdatedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_transactions_refresh_failed_event import (
        V1FinancialConnectionsAccountTransactionsRefreshFailedEvent as V1FinancialConnectionsAccountTransactionsRefreshFailedEvent,
        V1FinancialConnectionsAccountTransactionsRefreshFailedEventNotification as V1FinancialConnectionsAccountTransactionsRefreshFailedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_transactions_refresh_succeeded_event import (
        V1FinancialConnectionsAccountTransactionsRefreshSucceededEvent as V1FinancialConnectionsAccountTransactionsRefreshSucceededEvent,
        V1FinancialConnectionsAccountTransactionsRefreshSucceededEventNotification as V1FinancialConnectionsAccountTransactionsRefreshSucceededEventNotification,
    )
    from stripe.events._v1_financial_connections_account_upcoming_account_number_expiry_event import (
        V1FinancialConnectionsAccountUpcomingAccountNumberExpiryEvent as V1FinancialConnectionsAccountUpcomingAccountNumberExpiryEvent,
        V1FinancialConnectionsAccountUpcomingAccountNumberExpiryEventNotification as V1FinancialConnectionsAccountUpcomingAccountNumberExpiryEventNotification,
    )
    from stripe.events._v1_financial_connections_account_upcoming_deactivation_event import (
        V1FinancialConnectionsAccountUpcomingDeactivationEvent as V1FinancialConnectionsAccountUpcomingDeactivationEvent,
        V1FinancialConnectionsAccountUpcomingDeactivationEventNotification as V1FinancialConnectionsAccountUpcomingDeactivationEventNotification,
    )
    from stripe.events._v1_identity_verification_session_canceled_event import (
        V1IdentityVerificationSessionCanceledEvent as V1IdentityVerificationSessionCanceledEvent,
        V1IdentityVerificationSessionCanceledEventNotification as V1IdentityVerificationSessionCanceledEventNotification,
    )
    from stripe.events._v1_identity_verification_session_created_event import (
        V1IdentityVerificationSessionCreatedEvent as V1IdentityVerificationSessionCreatedEvent,
        V1IdentityVerificationSessionCreatedEventNotification as V1IdentityVerificationSessionCreatedEventNotification,
    )
    from stripe.events._v1_identity_verification_session_processing_event import (
        V1IdentityVerificationSessionProcessingEvent as V1IdentityVerificationSessionProcessingEvent,
        V1IdentityVerificationSessionProcessingEventNotification as V1IdentityVerificationSessionProcessingEventNotification,
    )
    from stripe.events._v1_identity_verification_session_redacted_event import (
        V1IdentityVerificationSessionRedactedEvent as V1IdentityVerificationSessionRedactedEvent,
        V1IdentityVerificationSessionRedactedEventNotification as V1IdentityVerificationSessionRedactedEventNotification,
    )
    from stripe.events._v1_identity_verification_session_requires_input_event import (
        V1IdentityVerificationSessionRequiresInputEvent as V1IdentityVerificationSessionRequiresInputEvent,
        V1IdentityVerificationSessionRequiresInputEventNotification as V1IdentityVerificationSessionRequiresInputEventNotification,
    )
    from stripe.events._v1_identity_verification_session_verified_event import (
        V1IdentityVerificationSessionVerifiedEvent as V1IdentityVerificationSessionVerifiedEvent,
        V1IdentityVerificationSessionVerifiedEventNotification as V1IdentityVerificationSessionVerifiedEventNotification,
    )
    from stripe.events._v1_invoice_created_event import (
        V1InvoiceCreatedEvent as V1InvoiceCreatedEvent,
        V1InvoiceCreatedEventNotification as V1InvoiceCreatedEventNotification,
    )
    from stripe.events._v1_invoice_deleted_event import (
        V1InvoiceDeletedEvent as V1InvoiceDeletedEvent,
        V1InvoiceDeletedEventNotification as V1InvoiceDeletedEventNotification,
    )
    from stripe.events._v1_invoice_discount_added_event import (
        V1InvoiceDiscountAddedEvent as V1InvoiceDiscountAddedEvent,
        V1InvoiceDiscountAddedEventNotification as V1InvoiceDiscountAddedEventNotification,
    )
    from stripe.events._v1_invoice_discount_removed_event import (
        V1InvoiceDiscountRemovedEvent as V1InvoiceDiscountRemovedEvent,
        V1InvoiceDiscountRemovedEventNotification as V1InvoiceDiscountRemovedEventNotification,
    )
    from stripe.events._v1_invoice_finalization_failed_event import (
        V1InvoiceFinalizationFailedEvent as V1InvoiceFinalizationFailedEvent,
        V1InvoiceFinalizationFailedEventNotification as V1InvoiceFinalizationFailedEventNotification,
    )
    from stripe.events._v1_invoice_finalized_event import (
        V1InvoiceFinalizedEvent as V1InvoiceFinalizedEvent,
        V1InvoiceFinalizedEventNotification as V1InvoiceFinalizedEventNotification,
    )
    from stripe.events._v1_invoice_line_item_added_event import (
        V1InvoiceLineItemAddedEvent as V1InvoiceLineItemAddedEvent,
        V1InvoiceLineItemAddedEventNotification as V1InvoiceLineItemAddedEventNotification,
    )
    from stripe.events._v1_invoice_line_item_pricing_changed_event import (
        V1InvoiceLineItemPricingChangedEvent as V1InvoiceLineItemPricingChangedEvent,
        V1InvoiceLineItemPricingChangedEventNotification as V1InvoiceLineItemPricingChangedEventNotification,
    )
    from stripe.events._v1_invoice_line_item_quantity_changed_event import (
        V1InvoiceLineItemQuantityChangedEvent as V1InvoiceLineItemQuantityChangedEvent,
        V1InvoiceLineItemQuantityChangedEventNotification as V1InvoiceLineItemQuantityChangedEventNotification,
    )
    from stripe.events._v1_invoice_line_item_removed_event import (
        V1InvoiceLineItemRemovedEvent as V1InvoiceLineItemRemovedEvent,
        V1InvoiceLineItemRemovedEventNotification as V1InvoiceLineItemRemovedEventNotification,
    )
    from stripe.events._v1_invoice_marked_uncollectible_event import (
        V1InvoiceMarkedUncollectibleEvent as V1InvoiceMarkedUncollectibleEvent,
        V1InvoiceMarkedUncollectibleEventNotification as V1InvoiceMarkedUncollectibleEventNotification,
    )
    from stripe.events._v1_invoice_overdue_event import (
        V1InvoiceOverdueEvent as V1InvoiceOverdueEvent,
        V1InvoiceOverdueEventNotification as V1InvoiceOverdueEventNotification,
    )
    from stripe.events._v1_invoice_overpaid_event import (
        V1InvoiceOverpaidEvent as V1InvoiceOverpaidEvent,
        V1InvoiceOverpaidEventNotification as V1InvoiceOverpaidEventNotification,
    )
    from stripe.events._v1_invoice_paid_event import (
        V1InvoicePaidEvent as V1InvoicePaidEvent,
        V1InvoicePaidEventNotification as V1InvoicePaidEventNotification,
    )
    from stripe.events._v1_invoice_payment_action_required_event import (
        V1InvoicePaymentActionRequiredEvent as V1InvoicePaymentActionRequiredEvent,
        V1InvoicePaymentActionRequiredEventNotification as V1InvoicePaymentActionRequiredEventNotification,
    )
    from stripe.events._v1_invoice_payment_attempt_required_event import (
        V1InvoicePaymentAttemptRequiredEvent as V1InvoicePaymentAttemptRequiredEvent,
        V1InvoicePaymentAttemptRequiredEventNotification as V1InvoicePaymentAttemptRequiredEventNotification,
    )
    from stripe.events._v1_invoice_payment_canceled_event import (
        V1InvoicePaymentCanceledEvent as V1InvoicePaymentCanceledEvent,
        V1InvoicePaymentCanceledEventNotification as V1InvoicePaymentCanceledEventNotification,
    )
    from stripe.events._v1_invoice_payment_failed_event import (
        V1InvoicePaymentFailedEvent as V1InvoicePaymentFailedEvent,
        V1InvoicePaymentFailedEventNotification as V1InvoicePaymentFailedEventNotification,
    )
    from stripe.events._v1_invoice_payment_open_event import (
        V1InvoicePaymentOpenEvent as V1InvoicePaymentOpenEvent,
        V1InvoicePaymentOpenEventNotification as V1InvoicePaymentOpenEventNotification,
    )
    from stripe.events._v1_invoice_payment_paid_event import (
        V1InvoicePaymentPaidEvent as V1InvoicePaymentPaidEvent,
        V1InvoicePaymentPaidEventNotification as V1InvoicePaymentPaidEventNotification,
    )
    from stripe.events._v1_invoice_payment_succeeded_event import (
        V1InvoicePaymentSucceededEvent as V1InvoicePaymentSucceededEvent,
        V1InvoicePaymentSucceededEventNotification as V1InvoicePaymentSucceededEventNotification,
    )
    from stripe.events._v1_invoice_sent_event import (
        V1InvoiceSentEvent as V1InvoiceSentEvent,
        V1InvoiceSentEventNotification as V1InvoiceSentEventNotification,
    )
    from stripe.events._v1_invoice_upcoming_event import (
        V1InvoiceUpcomingEvent as V1InvoiceUpcomingEvent,
        V1InvoiceUpcomingEventNotification as V1InvoiceUpcomingEventNotification,
    )
    from stripe.events._v1_invoice_updated_event import (
        V1InvoiceUpdatedEvent as V1InvoiceUpdatedEvent,
        V1InvoiceUpdatedEventNotification as V1InvoiceUpdatedEventNotification,
    )
    from stripe.events._v1_invoice_voided_event import (
        V1InvoiceVoidedEvent as V1InvoiceVoidedEvent,
        V1InvoiceVoidedEventNotification as V1InvoiceVoidedEventNotification,
    )
    from stripe.events._v1_invoice_will_be_due_event import (
        V1InvoiceWillBeDueEvent as V1InvoiceWillBeDueEvent,
        V1InvoiceWillBeDueEventNotification as V1InvoiceWillBeDueEventNotification,
    )
    from stripe.events._v1_invoiceitem_amount_changed_event import (
        V1InvoiceitemAmountChangedEvent as V1InvoiceitemAmountChangedEvent,
        V1InvoiceitemAmountChangedEventNotification as V1InvoiceitemAmountChangedEventNotification,
    )
    from stripe.events._v1_invoiceitem_created_event import (
        V1InvoiceitemCreatedEvent as V1InvoiceitemCreatedEvent,
        V1InvoiceitemCreatedEventNotification as V1InvoiceitemCreatedEventNotification,
    )
    from stripe.events._v1_invoiceitem_deleted_event import (
        V1InvoiceitemDeletedEvent as V1InvoiceitemDeletedEvent,
        V1InvoiceitemDeletedEventNotification as V1InvoiceitemDeletedEventNotification,
    )
    from stripe.events._v1_invoiceitem_discount_added_event import (
        V1InvoiceitemDiscountAddedEvent as V1InvoiceitemDiscountAddedEvent,
        V1InvoiceitemDiscountAddedEventNotification as V1InvoiceitemDiscountAddedEventNotification,
    )
    from stripe.events._v1_invoiceitem_discount_removed_event import (
        V1InvoiceitemDiscountRemovedEvent as V1InvoiceitemDiscountRemovedEvent,
        V1InvoiceitemDiscountRemovedEventNotification as V1InvoiceitemDiscountRemovedEventNotification,
    )
    from stripe.events._v1_issuing_authorization_closed_event import (
        V1IssuingAuthorizationClosedEvent as V1IssuingAuthorizationClosedEvent,
        V1IssuingAuthorizationClosedEventNotification as V1IssuingAuthorizationClosedEventNotification,
    )
    from stripe.events._v1_issuing_authorization_created_event import (
        V1IssuingAuthorizationCreatedEvent as V1IssuingAuthorizationCreatedEvent,
        V1IssuingAuthorizationCreatedEventNotification as V1IssuingAuthorizationCreatedEventNotification,
    )
    from stripe.events._v1_issuing_authorization_expired_event import (
        V1IssuingAuthorizationExpiredEvent as V1IssuingAuthorizationExpiredEvent,
        V1IssuingAuthorizationExpiredEventNotification as V1IssuingAuthorizationExpiredEventNotification,
    )
    from stripe.events._v1_issuing_authorization_request_event import (
        V1IssuingAuthorizationRequestEvent as V1IssuingAuthorizationRequestEvent,
        V1IssuingAuthorizationRequestEventNotification as V1IssuingAuthorizationRequestEventNotification,
    )
    from stripe.events._v1_issuing_authorization_reversed_event import (
        V1IssuingAuthorizationReversedEvent as V1IssuingAuthorizationReversedEvent,
        V1IssuingAuthorizationReversedEventNotification as V1IssuingAuthorizationReversedEventNotification,
    )
    from stripe.events._v1_issuing_authorization_updated_event import (
        V1IssuingAuthorizationUpdatedEvent as V1IssuingAuthorizationUpdatedEvent,
        V1IssuingAuthorizationUpdatedEventNotification as V1IssuingAuthorizationUpdatedEventNotification,
    )
    from stripe.events._v1_issuing_card_activated_event import (
        V1IssuingCardActivatedEvent as V1IssuingCardActivatedEvent,
        V1IssuingCardActivatedEventNotification as V1IssuingCardActivatedEventNotification,
    )
    from stripe.events._v1_issuing_card_canceled_event import (
        V1IssuingCardCanceledEvent as V1IssuingCardCanceledEvent,
        V1IssuingCardCanceledEventNotification as V1IssuingCardCanceledEventNotification,
    )
    from stripe.events._v1_issuing_card_card_delivered_event import (
        V1IssuingCardCardDeliveredEvent as V1IssuingCardCardDeliveredEvent,
        V1IssuingCardCardDeliveredEventNotification as V1IssuingCardCardDeliveredEventNotification,
    )
    from stripe.events._v1_issuing_card_card_delivery_failed_event import (
        V1IssuingCardCardDeliveryFailedEvent as V1IssuingCardCardDeliveryFailedEvent,
        V1IssuingCardCardDeliveryFailedEventNotification as V1IssuingCardCardDeliveryFailedEventNotification,
    )
    from stripe.events._v1_issuing_card_card_returned_event import (
        V1IssuingCardCardReturnedEvent as V1IssuingCardCardReturnedEvent,
        V1IssuingCardCardReturnedEventNotification as V1IssuingCardCardReturnedEventNotification,
    )
    from stripe.events._v1_issuing_card_card_shipped_event import (
        V1IssuingCardCardShippedEvent as V1IssuingCardCardShippedEvent,
        V1IssuingCardCardShippedEventNotification as V1IssuingCardCardShippedEventNotification,
    )
    from stripe.events._v1_issuing_card_created_event import (
        V1IssuingCardCreatedEvent as V1IssuingCardCreatedEvent,
        V1IssuingCardCreatedEventNotification as V1IssuingCardCreatedEventNotification,
    )
    from stripe.events._v1_issuing_card_deactivated_event import (
        V1IssuingCardDeactivatedEvent as V1IssuingCardDeactivatedEvent,
        V1IssuingCardDeactivatedEventNotification as V1IssuingCardDeactivatedEventNotification,
    )
    from stripe.events._v1_issuing_card_offline_pin_active_event import (
        V1IssuingCardOfflinePinActiveEvent as V1IssuingCardOfflinePinActiveEvent,
        V1IssuingCardOfflinePinActiveEventNotification as V1IssuingCardOfflinePinActiveEventNotification,
    )
    from stripe.events._v1_issuing_card_offline_pin_blocked_event import (
        V1IssuingCardOfflinePinBlockedEvent as V1IssuingCardOfflinePinBlockedEvent,
        V1IssuingCardOfflinePinBlockedEventNotification as V1IssuingCardOfflinePinBlockedEventNotification,
    )
    from stripe.events._v1_issuing_card_offline_pin_updating_event import (
        V1IssuingCardOfflinePinUpdatingEvent as V1IssuingCardOfflinePinUpdatingEvent,
        V1IssuingCardOfflinePinUpdatingEventNotification as V1IssuingCardOfflinePinUpdatingEventNotification,
    )
    from stripe.events._v1_issuing_card_online_pin_active_event import (
        V1IssuingCardOnlinePinActiveEvent as V1IssuingCardOnlinePinActiveEvent,
        V1IssuingCardOnlinePinActiveEventNotification as V1IssuingCardOnlinePinActiveEventNotification,
    )
    from stripe.events._v1_issuing_card_online_pin_blocked_event import (
        V1IssuingCardOnlinePinBlockedEvent as V1IssuingCardOnlinePinBlockedEvent,
        V1IssuingCardOnlinePinBlockedEventNotification as V1IssuingCardOnlinePinBlockedEventNotification,
    )
    from stripe.events._v1_issuing_card_replaced_event import (
        V1IssuingCardReplacedEvent as V1IssuingCardReplacedEvent,
        V1IssuingCardReplacedEventNotification as V1IssuingCardReplacedEventNotification,
    )
    from stripe.events._v1_issuing_card_updated_event import (
        V1IssuingCardUpdatedEvent as V1IssuingCardUpdatedEvent,
        V1IssuingCardUpdatedEventNotification as V1IssuingCardUpdatedEventNotification,
    )
    from stripe.events._v1_issuing_cardholder_activated_event import (
        V1IssuingCardholderActivatedEvent as V1IssuingCardholderActivatedEvent,
        V1IssuingCardholderActivatedEventNotification as V1IssuingCardholderActivatedEventNotification,
    )
    from stripe.events._v1_issuing_cardholder_billing_address_changed_event import (
        V1IssuingCardholderBillingAddressChangedEvent as V1IssuingCardholderBillingAddressChangedEvent,
        V1IssuingCardholderBillingAddressChangedEventNotification as V1IssuingCardholderBillingAddressChangedEventNotification,
    )
    from stripe.events._v1_issuing_cardholder_blocked_event import (
        V1IssuingCardholderBlockedEvent as V1IssuingCardholderBlockedEvent,
        V1IssuingCardholderBlockedEventNotification as V1IssuingCardholderBlockedEventNotification,
    )
    from stripe.events._v1_issuing_cardholder_created_event import (
        V1IssuingCardholderCreatedEvent as V1IssuingCardholderCreatedEvent,
        V1IssuingCardholderCreatedEventNotification as V1IssuingCardholderCreatedEventNotification,
    )
    from stripe.events._v1_issuing_cardholder_deactivated_event import (
        V1IssuingCardholderDeactivatedEvent as V1IssuingCardholderDeactivatedEvent,
        V1IssuingCardholderDeactivatedEventNotification as V1IssuingCardholderDeactivatedEventNotification,
    )
    from stripe.events._v1_issuing_cardholder_requirements_changed_event import (
        V1IssuingCardholderRequirementsChangedEvent as V1IssuingCardholderRequirementsChangedEvent,
        V1IssuingCardholderRequirementsChangedEventNotification as V1IssuingCardholderRequirementsChangedEventNotification,
    )
    from stripe.events._v1_issuing_cardholder_spending_controls_changed_event import (
        V1IssuingCardholderSpendingControlsChangedEvent as V1IssuingCardholderSpendingControlsChangedEvent,
        V1IssuingCardholderSpendingControlsChangedEventNotification as V1IssuingCardholderSpendingControlsChangedEventNotification,
    )
    from stripe.events._v1_issuing_cardholder_updated_event import (
        V1IssuingCardholderUpdatedEvent as V1IssuingCardholderUpdatedEvent,
        V1IssuingCardholderUpdatedEventNotification as V1IssuingCardholderUpdatedEventNotification,
    )
    from stripe.events._v1_issuing_dispute_closed_event import (
        V1IssuingDisputeClosedEvent as V1IssuingDisputeClosedEvent,
        V1IssuingDisputeClosedEventNotification as V1IssuingDisputeClosedEventNotification,
    )
    from stripe.events._v1_issuing_dispute_created_event import (
        V1IssuingDisputeCreatedEvent as V1IssuingDisputeCreatedEvent,
        V1IssuingDisputeCreatedEventNotification as V1IssuingDisputeCreatedEventNotification,
    )
    from stripe.events._v1_issuing_dispute_expired_event import (
        V1IssuingDisputeExpiredEvent as V1IssuingDisputeExpiredEvent,
        V1IssuingDisputeExpiredEventNotification as V1IssuingDisputeExpiredEventNotification,
    )
    from stripe.events._v1_issuing_dispute_funds_reinstated_event import (
        V1IssuingDisputeFundsReinstatedEvent as V1IssuingDisputeFundsReinstatedEvent,
        V1IssuingDisputeFundsReinstatedEventNotification as V1IssuingDisputeFundsReinstatedEventNotification,
    )
    from stripe.events._v1_issuing_dispute_funds_rescinded_event import (
        V1IssuingDisputeFundsRescindedEvent as V1IssuingDisputeFundsRescindedEvent,
        V1IssuingDisputeFundsRescindedEventNotification as V1IssuingDisputeFundsRescindedEventNotification,
    )
    from stripe.events._v1_issuing_dispute_lost_event import (
        V1IssuingDisputeLostEvent as V1IssuingDisputeLostEvent,
        V1IssuingDisputeLostEventNotification as V1IssuingDisputeLostEventNotification,
    )
    from stripe.events._v1_issuing_dispute_submitted_event import (
        V1IssuingDisputeSubmittedEvent as V1IssuingDisputeSubmittedEvent,
        V1IssuingDisputeSubmittedEventNotification as V1IssuingDisputeSubmittedEventNotification,
    )
    from stripe.events._v1_issuing_dispute_updated_event import (
        V1IssuingDisputeUpdatedEvent as V1IssuingDisputeUpdatedEvent,
        V1IssuingDisputeUpdatedEventNotification as V1IssuingDisputeUpdatedEventNotification,
    )
    from stripe.events._v1_issuing_dispute_won_event import (
        V1IssuingDisputeWonEvent as V1IssuingDisputeWonEvent,
        V1IssuingDisputeWonEventNotification as V1IssuingDisputeWonEventNotification,
    )
    from stripe.events._v1_issuing_personalization_design_activated_event import (
        V1IssuingPersonalizationDesignActivatedEvent as V1IssuingPersonalizationDesignActivatedEvent,
        V1IssuingPersonalizationDesignActivatedEventNotification as V1IssuingPersonalizationDesignActivatedEventNotification,
    )
    from stripe.events._v1_issuing_personalization_design_created_event import (
        V1IssuingPersonalizationDesignCreatedEvent as V1IssuingPersonalizationDesignCreatedEvent,
        V1IssuingPersonalizationDesignCreatedEventNotification as V1IssuingPersonalizationDesignCreatedEventNotification,
    )
    from stripe.events._v1_issuing_personalization_design_deactivated_event import (
        V1IssuingPersonalizationDesignDeactivatedEvent as V1IssuingPersonalizationDesignDeactivatedEvent,
        V1IssuingPersonalizationDesignDeactivatedEventNotification as V1IssuingPersonalizationDesignDeactivatedEventNotification,
    )
    from stripe.events._v1_issuing_personalization_design_rejected_event import (
        V1IssuingPersonalizationDesignRejectedEvent as V1IssuingPersonalizationDesignRejectedEvent,
        V1IssuingPersonalizationDesignRejectedEventNotification as V1IssuingPersonalizationDesignRejectedEventNotification,
    )
    from stripe.events._v1_issuing_personalization_design_updated_event import (
        V1IssuingPersonalizationDesignUpdatedEvent as V1IssuingPersonalizationDesignUpdatedEvent,
        V1IssuingPersonalizationDesignUpdatedEventNotification as V1IssuingPersonalizationDesignUpdatedEventNotification,
    )
    from stripe.events._v1_issuing_token_activated_event import (
        V1IssuingTokenActivatedEvent as V1IssuingTokenActivatedEvent,
        V1IssuingTokenActivatedEventNotification as V1IssuingTokenActivatedEventNotification,
    )
    from stripe.events._v1_issuing_token_created_event import (
        V1IssuingTokenCreatedEvent as V1IssuingTokenCreatedEvent,
        V1IssuingTokenCreatedEventNotification as V1IssuingTokenCreatedEventNotification,
    )
    from stripe.events._v1_issuing_token_deleted_event import (
        V1IssuingTokenDeletedEvent as V1IssuingTokenDeletedEvent,
        V1IssuingTokenDeletedEventNotification as V1IssuingTokenDeletedEventNotification,
    )
    from stripe.events._v1_issuing_token_migrated_event import (
        V1IssuingTokenMigratedEvent as V1IssuingTokenMigratedEvent,
        V1IssuingTokenMigratedEventNotification as V1IssuingTokenMigratedEventNotification,
    )
    from stripe.events._v1_issuing_token_suspended_event import (
        V1IssuingTokenSuspendedEvent as V1IssuingTokenSuspendedEvent,
        V1IssuingTokenSuspendedEventNotification as V1IssuingTokenSuspendedEventNotification,
    )
    from stripe.events._v1_issuing_token_updated_event import (
        V1IssuingTokenUpdatedEvent as V1IssuingTokenUpdatedEvent,
        V1IssuingTokenUpdatedEventNotification as V1IssuingTokenUpdatedEventNotification,
    )
    from stripe.events._v1_issuing_transaction_created_event import (
        V1IssuingTransactionCreatedEvent as V1IssuingTransactionCreatedEvent,
        V1IssuingTransactionCreatedEventNotification as V1IssuingTransactionCreatedEventNotification,
    )
    from stripe.events._v1_issuing_transaction_dispute_linked_event import (
        V1IssuingTransactionDisputeLinkedEvent as V1IssuingTransactionDisputeLinkedEvent,
        V1IssuingTransactionDisputeLinkedEventNotification as V1IssuingTransactionDisputeLinkedEventNotification,
    )
    from stripe.events._v1_issuing_transaction_purchase_details_receipt_updated_event import (
        V1IssuingTransactionPurchaseDetailsReceiptUpdatedEvent as V1IssuingTransactionPurchaseDetailsReceiptUpdatedEvent,
        V1IssuingTransactionPurchaseDetailsReceiptUpdatedEventNotification as V1IssuingTransactionPurchaseDetailsReceiptUpdatedEventNotification,
    )
    from stripe.events._v1_issuing_transaction_updated_event import (
        V1IssuingTransactionUpdatedEvent as V1IssuingTransactionUpdatedEvent,
        V1IssuingTransactionUpdatedEventNotification as V1IssuingTransactionUpdatedEventNotification,
    )
    from stripe.events._v1_mandate_active_event import (
        V1MandateActiveEvent as V1MandateActiveEvent,
        V1MandateActiveEventNotification as V1MandateActiveEventNotification,
    )
    from stripe.events._v1_mandate_inactive_event import (
        V1MandateInactiveEvent as V1MandateInactiveEvent,
        V1MandateInactiveEventNotification as V1MandateInactiveEventNotification,
    )
    from stripe.events._v1_mandate_pending_event import (
        V1MandatePendingEvent as V1MandatePendingEvent,
        V1MandatePendingEventNotification as V1MandatePendingEventNotification,
    )
    from stripe.events._v1_mandate_updated_event import (
        V1MandateUpdatedEvent as V1MandateUpdatedEvent,
        V1MandateUpdatedEventNotification as V1MandateUpdatedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_anomalous_guaranteed_event import (
        V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent as V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent,
        V1PaymentAttemptRecordEntryAnomalousGuaranteedEventNotification as V1PaymentAttemptRecordEntryAnomalousGuaranteedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_authenticated_event import (
        V1PaymentAttemptRecordEntryAuthenticatedEvent as V1PaymentAttemptRecordEntryAuthenticatedEvent,
        V1PaymentAttemptRecordEntryAuthenticatedEventNotification as V1PaymentAttemptRecordEntryAuthenticatedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_authorized_event import (
        V1PaymentAttemptRecordEntryAuthorizedEvent as V1PaymentAttemptRecordEntryAuthorizedEvent,
        V1PaymentAttemptRecordEntryAuthorizedEventNotification as V1PaymentAttemptRecordEntryAuthorizedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_canceled_event import (
        V1PaymentAttemptRecordEntryCanceledEvent as V1PaymentAttemptRecordEntryCanceledEvent,
        V1PaymentAttemptRecordEntryCanceledEventNotification as V1PaymentAttemptRecordEntryCanceledEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_capture_initiated_event import (
        V1PaymentAttemptRecordEntryCaptureInitiatedEvent as V1PaymentAttemptRecordEntryCaptureInitiatedEvent,
        V1PaymentAttemptRecordEntryCaptureInitiatedEventNotification as V1PaymentAttemptRecordEntryCaptureInitiatedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_capture_settled_event import (
        V1PaymentAttemptRecordEntryCaptureSettledEvent as V1PaymentAttemptRecordEntryCaptureSettledEvent,
        V1PaymentAttemptRecordEntryCaptureSettledEventNotification as V1PaymentAttemptRecordEntryCaptureSettledEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_failed_event import (
        V1PaymentAttemptRecordEntryFailedEvent as V1PaymentAttemptRecordEntryFailedEvent,
        V1PaymentAttemptRecordEntryFailedEventNotification as V1PaymentAttemptRecordEntryFailedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_guaranteed_event import (
        V1PaymentAttemptRecordEntryGuaranteedEvent as V1PaymentAttemptRecordEntryGuaranteedEvent,
        V1PaymentAttemptRecordEntryGuaranteedEventNotification as V1PaymentAttemptRecordEntryGuaranteedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_initiated_event import (
        V1PaymentAttemptRecordEntryInitiatedEvent as V1PaymentAttemptRecordEntryInitiatedEvent,
        V1PaymentAttemptRecordEntryInitiatedEventNotification as V1PaymentAttemptRecordEntryInitiatedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_refund_failed_event import (
        V1PaymentAttemptRecordEntryRefundFailedEvent as V1PaymentAttemptRecordEntryRefundFailedEvent,
        V1PaymentAttemptRecordEntryRefundFailedEventNotification as V1PaymentAttemptRecordEntryRefundFailedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_refund_initiated_event import (
        V1PaymentAttemptRecordEntryRefundInitiatedEvent as V1PaymentAttemptRecordEntryRefundInitiatedEvent,
        V1PaymentAttemptRecordEntryRefundInitiatedEventNotification as V1PaymentAttemptRecordEntryRefundInitiatedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_refunded_event import (
        V1PaymentAttemptRecordEntryRefundedEvent as V1PaymentAttemptRecordEntryRefundedEvent,
        V1PaymentAttemptRecordEntryRefundedEventNotification as V1PaymentAttemptRecordEntryRefundedEventNotification,
    )
    from stripe.events._v1_payment_intent_amount_capturable_updated_event import (
        V1PaymentIntentAmountCapturableUpdatedEvent as V1PaymentIntentAmountCapturableUpdatedEvent,
        V1PaymentIntentAmountCapturableUpdatedEventNotification as V1PaymentIntentAmountCapturableUpdatedEventNotification,
    )
    from stripe.events._v1_payment_intent_canceled_event import (
        V1PaymentIntentCanceledEvent as V1PaymentIntentCanceledEvent,
        V1PaymentIntentCanceledEventNotification as V1PaymentIntentCanceledEventNotification,
    )
    from stripe.events._v1_payment_intent_created_event import (
        V1PaymentIntentCreatedEvent as V1PaymentIntentCreatedEvent,
        V1PaymentIntentCreatedEventNotification as V1PaymentIntentCreatedEventNotification,
    )
    from stripe.events._v1_payment_intent_partially_funded_event import (
        V1PaymentIntentPartiallyFundedEvent as V1PaymentIntentPartiallyFundedEvent,
        V1PaymentIntentPartiallyFundedEventNotification as V1PaymentIntentPartiallyFundedEventNotification,
    )
    from stripe.events._v1_payment_intent_payment_failed_event import (
        V1PaymentIntentPaymentFailedEvent as V1PaymentIntentPaymentFailedEvent,
        V1PaymentIntentPaymentFailedEventNotification as V1PaymentIntentPaymentFailedEventNotification,
    )
    from stripe.events._v1_payment_intent_processing_event import (
        V1PaymentIntentProcessingEvent as V1PaymentIntentProcessingEvent,
        V1PaymentIntentProcessingEventNotification as V1PaymentIntentProcessingEventNotification,
    )
    from stripe.events._v1_payment_intent_requires_action_event import (
        V1PaymentIntentRequiresActionEvent as V1PaymentIntentRequiresActionEvent,
        V1PaymentIntentRequiresActionEventNotification as V1PaymentIntentRequiresActionEventNotification,
    )
    from stripe.events._v1_payment_intent_requires_capture_event import (
        V1PaymentIntentRequiresCaptureEvent as V1PaymentIntentRequiresCaptureEvent,
        V1PaymentIntentRequiresCaptureEventNotification as V1PaymentIntentRequiresCaptureEventNotification,
    )
    from stripe.events._v1_payment_intent_requires_reauthorization_event import (
        V1PaymentIntentRequiresReauthorizationEvent as V1PaymentIntentRequiresReauthorizationEvent,
        V1PaymentIntentRequiresReauthorizationEventNotification as V1PaymentIntentRequiresReauthorizationEventNotification,
    )
    from stripe.events._v1_payment_intent_succeeded_event import (
        V1PaymentIntentSucceededEvent as V1PaymentIntentSucceededEvent,
        V1PaymentIntentSucceededEventNotification as V1PaymentIntentSucceededEventNotification,
    )
    from stripe.events._v1_payment_link_activated_event import (
        V1PaymentLinkActivatedEvent as V1PaymentLinkActivatedEvent,
        V1PaymentLinkActivatedEventNotification as V1PaymentLinkActivatedEventNotification,
    )
    from stripe.events._v1_payment_link_created_event import (
        V1PaymentLinkCreatedEvent as V1PaymentLinkCreatedEvent,
        V1PaymentLinkCreatedEventNotification as V1PaymentLinkCreatedEventNotification,
    )
    from stripe.events._v1_payment_link_deactivated_event import (
        V1PaymentLinkDeactivatedEvent as V1PaymentLinkDeactivatedEvent,
        V1PaymentLinkDeactivatedEventNotification as V1PaymentLinkDeactivatedEventNotification,
    )
    from stripe.events._v1_payment_link_updated_event import (
        V1PaymentLinkUpdatedEvent as V1PaymentLinkUpdatedEvent,
        V1PaymentLinkUpdatedEventNotification as V1PaymentLinkUpdatedEventNotification,
    )
    from stripe.events._v1_payment_method_allow_redisplay_changed_event import (
        V1PaymentMethodAllowRedisplayChangedEvent as V1PaymentMethodAllowRedisplayChangedEvent,
        V1PaymentMethodAllowRedisplayChangedEventNotification as V1PaymentMethodAllowRedisplayChangedEventNotification,
    )
    from stripe.events._v1_payment_method_attached_event import (
        V1PaymentMethodAttachedEvent as V1PaymentMethodAttachedEvent,
        V1PaymentMethodAttachedEventNotification as V1PaymentMethodAttachedEventNotification,
    )
    from stripe.events._v1_payment_method_automatically_updated_event import (
        V1PaymentMethodAutomaticallyUpdatedEvent as V1PaymentMethodAutomaticallyUpdatedEvent,
        V1PaymentMethodAutomaticallyUpdatedEventNotification as V1PaymentMethodAutomaticallyUpdatedEventNotification,
    )
    from stripe.events._v1_payment_method_created_event import (
        V1PaymentMethodCreatedEvent as V1PaymentMethodCreatedEvent,
        V1PaymentMethodCreatedEventNotification as V1PaymentMethodCreatedEventNotification,
    )
    from stripe.events._v1_payment_method_detached_event import (
        V1PaymentMethodDetachedEvent as V1PaymentMethodDetachedEvent,
        V1PaymentMethodDetachedEventNotification as V1PaymentMethodDetachedEventNotification,
    )
    from stripe.events._v1_payment_method_updated_event import (
        V1PaymentMethodUpdatedEvent as V1PaymentMethodUpdatedEvent,
        V1PaymentMethodUpdatedEventNotification as V1PaymentMethodUpdatedEventNotification,
    )
    from stripe.events._v1_payout_canceled_event import (
        V1PayoutCanceledEvent as V1PayoutCanceledEvent,
        V1PayoutCanceledEventNotification as V1PayoutCanceledEventNotification,
    )
    from stripe.events._v1_payout_created_event import (
        V1PayoutCreatedEvent as V1PayoutCreatedEvent,
        V1PayoutCreatedEventNotification as V1PayoutCreatedEventNotification,
    )
    from stripe.events._v1_payout_failed_event import (
        V1PayoutFailedEvent as V1PayoutFailedEvent,
        V1PayoutFailedEventNotification as V1PayoutFailedEventNotification,
    )
    from stripe.events._v1_payout_in_transit_event import (
        V1PayoutInTransitEvent as V1PayoutInTransitEvent,
        V1PayoutInTransitEventNotification as V1PayoutInTransitEventNotification,
    )
    from stripe.events._v1_payout_paid_event import (
        V1PayoutPaidEvent as V1PayoutPaidEvent,
        V1PayoutPaidEventNotification as V1PayoutPaidEventNotification,
    )
    from stripe.events._v1_payout_reconciliation_completed_event import (
        V1PayoutReconciliationCompletedEvent as V1PayoutReconciliationCompletedEvent,
        V1PayoutReconciliationCompletedEventNotification as V1PayoutReconciliationCompletedEventNotification,
    )
    from stripe.events._v1_payout_updated_event import (
        V1PayoutUpdatedEvent as V1PayoutUpdatedEvent,
        V1PayoutUpdatedEventNotification as V1PayoutUpdatedEventNotification,
    )
    from stripe.events._v1_person_address_changed_event import (
        V1PersonAddressChangedEvent as V1PersonAddressChangedEvent,
        V1PersonAddressChangedEventNotification as V1PersonAddressChangedEventNotification,
    )
    from stripe.events._v1_person_created_event import (
        V1PersonCreatedEvent as V1PersonCreatedEvent,
        V1PersonCreatedEventNotification as V1PersonCreatedEventNotification,
    )
    from stripe.events._v1_person_deleted_event import (
        V1PersonDeletedEvent as V1PersonDeletedEvent,
        V1PersonDeletedEventNotification as V1PersonDeletedEventNotification,
    )
    from stripe.events._v1_person_id_number_changed_event import (
        V1PersonIdNumberChangedEvent as V1PersonIdNumberChangedEvent,
        V1PersonIdNumberChangedEventNotification as V1PersonIdNumberChangedEventNotification,
    )
    from stripe.events._v1_person_relationship_changed_event import (
        V1PersonRelationshipChangedEvent as V1PersonRelationshipChangedEvent,
        V1PersonRelationshipChangedEventNotification as V1PersonRelationshipChangedEventNotification,
    )
    from stripe.events._v1_person_requirements_changed_event import (
        V1PersonRequirementsChangedEvent as V1PersonRequirementsChangedEvent,
        V1PersonRequirementsChangedEventNotification as V1PersonRequirementsChangedEventNotification,
    )
    from stripe.events._v1_person_updated_event import (
        V1PersonUpdatedEvent as V1PersonUpdatedEvent,
        V1PersonUpdatedEventNotification as V1PersonUpdatedEventNotification,
    )
    from stripe.events._v1_plan_created_event import (
        V1PlanCreatedEvent as V1PlanCreatedEvent,
        V1PlanCreatedEventNotification as V1PlanCreatedEventNotification,
    )
    from stripe.events._v1_plan_deleted_event import (
        V1PlanDeletedEvent as V1PlanDeletedEvent,
        V1PlanDeletedEventNotification as V1PlanDeletedEventNotification,
    )
    from stripe.events._v1_plan_updated_event import (
        V1PlanUpdatedEvent as V1PlanUpdatedEvent,
        V1PlanUpdatedEventNotification as V1PlanUpdatedEventNotification,
    )
    from stripe.events._v1_price_activated_event import (
        V1PriceActivatedEvent as V1PriceActivatedEvent,
        V1PriceActivatedEventNotification as V1PriceActivatedEventNotification,
    )
    from stripe.events._v1_price_created_event import (
        V1PriceCreatedEvent as V1PriceCreatedEvent,
        V1PriceCreatedEventNotification as V1PriceCreatedEventNotification,
    )
    from stripe.events._v1_price_deactivated_event import (
        V1PriceDeactivatedEvent as V1PriceDeactivatedEvent,
        V1PriceDeactivatedEventNotification as V1PriceDeactivatedEventNotification,
    )
    from stripe.events._v1_price_deleted_event import (
        V1PriceDeletedEvent as V1PriceDeletedEvent,
        V1PriceDeletedEventNotification as V1PriceDeletedEventNotification,
    )
    from stripe.events._v1_price_lookup_key_changed_event import (
        V1PriceLookupKeyChangedEvent as V1PriceLookupKeyChangedEvent,
        V1PriceLookupKeyChangedEventNotification as V1PriceLookupKeyChangedEventNotification,
    )
    from stripe.events._v1_price_tax_behavior_changed_event import (
        V1PriceTaxBehaviorChangedEvent as V1PriceTaxBehaviorChangedEvent,
        V1PriceTaxBehaviorChangedEventNotification as V1PriceTaxBehaviorChangedEventNotification,
    )
    from stripe.events._v1_price_updated_event import (
        V1PriceUpdatedEvent as V1PriceUpdatedEvent,
        V1PriceUpdatedEventNotification as V1PriceUpdatedEventNotification,
    )
    from stripe.events._v1_product_activated_event import (
        V1ProductActivatedEvent as V1ProductActivatedEvent,
        V1ProductActivatedEventNotification as V1ProductActivatedEventNotification,
    )
    from stripe.events._v1_product_created_event import (
        V1ProductCreatedEvent as V1ProductCreatedEvent,
        V1ProductCreatedEventNotification as V1ProductCreatedEventNotification,
    )
    from stripe.events._v1_product_deactivated_event import (
        V1ProductDeactivatedEvent as V1ProductDeactivatedEvent,
        V1ProductDeactivatedEventNotification as V1ProductDeactivatedEventNotification,
    )
    from stripe.events._v1_product_default_price_changed_event import (
        V1ProductDefaultPriceChangedEvent as V1ProductDefaultPriceChangedEvent,
        V1ProductDefaultPriceChangedEventNotification as V1ProductDefaultPriceChangedEventNotification,
    )
    from stripe.events._v1_product_deleted_event import (
        V1ProductDeletedEvent as V1ProductDeletedEvent,
        V1ProductDeletedEventNotification as V1ProductDeletedEventNotification,
    )
    from stripe.events._v1_product_tax_code_changed_event import (
        V1ProductTaxCodeChangedEvent as V1ProductTaxCodeChangedEvent,
        V1ProductTaxCodeChangedEventNotification as V1ProductTaxCodeChangedEventNotification,
    )
    from stripe.events._v1_product_updated_event import (
        V1ProductUpdatedEvent as V1ProductUpdatedEvent,
        V1ProductUpdatedEventNotification as V1ProductUpdatedEventNotification,
    )
    from stripe.events._v1_promotion_code_created_event import (
        V1PromotionCodeCreatedEvent as V1PromotionCodeCreatedEvent,
        V1PromotionCodeCreatedEventNotification as V1PromotionCodeCreatedEventNotification,
    )
    from stripe.events._v1_promotion_code_fully_redeemed_event import (
        V1PromotionCodeFullyRedeemedEvent as V1PromotionCodeFullyRedeemedEvent,
        V1PromotionCodeFullyRedeemedEventNotification as V1PromotionCodeFullyRedeemedEventNotification,
    )
    from stripe.events._v1_promotion_code_updated_event import (
        V1PromotionCodeUpdatedEvent as V1PromotionCodeUpdatedEvent,
        V1PromotionCodeUpdatedEventNotification as V1PromotionCodeUpdatedEventNotification,
    )
    from stripe.events._v1_quote_accepted_event import (
        V1QuoteAcceptedEvent as V1QuoteAcceptedEvent,
        V1QuoteAcceptedEventNotification as V1QuoteAcceptedEventNotification,
    )
    from stripe.events._v1_quote_canceled_event import (
        V1QuoteCanceledEvent as V1QuoteCanceledEvent,
        V1QuoteCanceledEventNotification as V1QuoteCanceledEventNotification,
    )
    from stripe.events._v1_quote_created_event import (
        V1QuoteCreatedEvent as V1QuoteCreatedEvent,
        V1QuoteCreatedEventNotification as V1QuoteCreatedEventNotification,
    )
    from stripe.events._v1_quote_finalized_event import (
        V1QuoteFinalizedEvent as V1QuoteFinalizedEvent,
        V1QuoteFinalizedEventNotification as V1QuoteFinalizedEventNotification,
    )
    from stripe.events._v1_radar_early_fraud_warning_actionable_changed_event import (
        V1RadarEarlyFraudWarningActionableChangedEvent as V1RadarEarlyFraudWarningActionableChangedEvent,
        V1RadarEarlyFraudWarningActionableChangedEventNotification as V1RadarEarlyFraudWarningActionableChangedEventNotification,
    )
    from stripe.events._v1_radar_early_fraud_warning_created_event import (
        V1RadarEarlyFraudWarningCreatedEvent as V1RadarEarlyFraudWarningCreatedEvent,
        V1RadarEarlyFraudWarningCreatedEventNotification as V1RadarEarlyFraudWarningCreatedEventNotification,
    )
    from stripe.events._v1_radar_early_fraud_warning_updated_event import (
        V1RadarEarlyFraudWarningUpdatedEvent as V1RadarEarlyFraudWarningUpdatedEvent,
        V1RadarEarlyFraudWarningUpdatedEventNotification as V1RadarEarlyFraudWarningUpdatedEventNotification,
    )
    from stripe.events._v1_refund_canceled_event import (
        V1RefundCanceledEvent as V1RefundCanceledEvent,
        V1RefundCanceledEventNotification as V1RefundCanceledEventNotification,
    )
    from stripe.events._v1_refund_created_event import (
        V1RefundCreatedEvent as V1RefundCreatedEvent,
        V1RefundCreatedEventNotification as V1RefundCreatedEventNotification,
    )
    from stripe.events._v1_refund_failed_event import (
        V1RefundFailedEvent as V1RefundFailedEvent,
        V1RefundFailedEventNotification as V1RefundFailedEventNotification,
    )
    from stripe.events._v1_refund_pending_event import (
        V1RefundPendingEvent as V1RefundPendingEvent,
        V1RefundPendingEventNotification as V1RefundPendingEventNotification,
    )
    from stripe.events._v1_refund_requires_action_event import (
        V1RefundRequiresActionEvent as V1RefundRequiresActionEvent,
        V1RefundRequiresActionEventNotification as V1RefundRequiresActionEventNotification,
    )
    from stripe.events._v1_refund_succeeded_event import (
        V1RefundSucceededEvent as V1RefundSucceededEvent,
        V1RefundSucceededEventNotification as V1RefundSucceededEventNotification,
    )
    from stripe.events._v1_refund_updated_event import (
        V1RefundUpdatedEvent as V1RefundUpdatedEvent,
        V1RefundUpdatedEventNotification as V1RefundUpdatedEventNotification,
    )
    from stripe.events._v1_reporting_report_type_data_available_event import (
        V1ReportingReportTypeDataAvailableEvent as V1ReportingReportTypeDataAvailableEvent,
        V1ReportingReportTypeDataAvailableEventNotification as V1ReportingReportTypeDataAvailableEventNotification,
    )
    from stripe.events._v1_reserve_hold_release_schedule_changed_event import (
        V1ReserveHoldReleaseScheduleChangedEvent as V1ReserveHoldReleaseScheduleChangedEvent,
        V1ReserveHoldReleaseScheduleChangedEventNotification as V1ReserveHoldReleaseScheduleChangedEventNotification,
    )
    from stripe.events._v1_reserve_plan_percent_changed_event import (
        V1ReservePlanPercentChangedEvent as V1ReservePlanPercentChangedEvent,
        V1ReservePlanPercentChangedEventNotification as V1ReservePlanPercentChangedEventNotification,
    )
    from stripe.events._v1_review_approved_event import (
        V1ReviewApprovedEvent as V1ReviewApprovedEvent,
        V1ReviewApprovedEventNotification as V1ReviewApprovedEventNotification,
    )
    from stripe.events._v1_review_closed_event import (
        V1ReviewClosedEvent as V1ReviewClosedEvent,
        V1ReviewClosedEventNotification as V1ReviewClosedEventNotification,
    )
    from stripe.events._v1_review_opened_event import (
        V1ReviewOpenedEvent as V1ReviewOpenedEvent,
        V1ReviewOpenedEventNotification as V1ReviewOpenedEventNotification,
    )
    from stripe.events._v1_setup_intent_canceled_event import (
        V1SetupIntentCanceledEvent as V1SetupIntentCanceledEvent,
        V1SetupIntentCanceledEventNotification as V1SetupIntentCanceledEventNotification,
    )
    from stripe.events._v1_setup_intent_created_event import (
        V1SetupIntentCreatedEvent as V1SetupIntentCreatedEvent,
        V1SetupIntentCreatedEventNotification as V1SetupIntentCreatedEventNotification,
    )
    from stripe.events._v1_setup_intent_processing_event import (
        V1SetupIntentProcessingEvent as V1SetupIntentProcessingEvent,
        V1SetupIntentProcessingEventNotification as V1SetupIntentProcessingEventNotification,
    )
    from stripe.events._v1_setup_intent_requires_action_event import (
        V1SetupIntentRequiresActionEvent as V1SetupIntentRequiresActionEvent,
        V1SetupIntentRequiresActionEventNotification as V1SetupIntentRequiresActionEventNotification,
    )
    from stripe.events._v1_setup_intent_requires_confirmation_event import (
        V1SetupIntentRequiresConfirmationEvent as V1SetupIntentRequiresConfirmationEvent,
        V1SetupIntentRequiresConfirmationEventNotification as V1SetupIntentRequiresConfirmationEventNotification,
    )
    from stripe.events._v1_setup_intent_requires_payment_method_event import (
        V1SetupIntentRequiresPaymentMethodEvent as V1SetupIntentRequiresPaymentMethodEvent,
        V1SetupIntentRequiresPaymentMethodEventNotification as V1SetupIntentRequiresPaymentMethodEventNotification,
    )
    from stripe.events._v1_setup_intent_setup_failed_event import (
        V1SetupIntentSetupFailedEvent as V1SetupIntentSetupFailedEvent,
        V1SetupIntentSetupFailedEventNotification as V1SetupIntentSetupFailedEventNotification,
    )
    from stripe.events._v1_setup_intent_succeeded_event import (
        V1SetupIntentSucceededEvent as V1SetupIntentSucceededEvent,
        V1SetupIntentSucceededEventNotification as V1SetupIntentSucceededEventNotification,
    )
    from stripe.events._v1_sigma_scheduled_query_run_created_event import (
        V1SigmaScheduledQueryRunCreatedEvent as V1SigmaScheduledQueryRunCreatedEvent,
        V1SigmaScheduledQueryRunCreatedEventNotification as V1SigmaScheduledQueryRunCreatedEventNotification,
    )
    from stripe.events._v1_source_canceled_event import (
        V1SourceCanceledEvent as V1SourceCanceledEvent,
        V1SourceCanceledEventNotification as V1SourceCanceledEventNotification,
    )
    from stripe.events._v1_source_chargeable_event import (
        V1SourceChargeableEvent as V1SourceChargeableEvent,
        V1SourceChargeableEventNotification as V1SourceChargeableEventNotification,
    )
    from stripe.events._v1_source_consumed_event import (
        V1SourceConsumedEvent as V1SourceConsumedEvent,
        V1SourceConsumedEventNotification as V1SourceConsumedEventNotification,
    )
    from stripe.events._v1_source_failed_event import (
        V1SourceFailedEvent as V1SourceFailedEvent,
        V1SourceFailedEventNotification as V1SourceFailedEventNotification,
    )
    from stripe.events._v1_source_mandate_notification_pending_event import (
        V1SourceMandateNotificationPendingEvent as V1SourceMandateNotificationPendingEvent,
        V1SourceMandateNotificationPendingEventNotification as V1SourceMandateNotificationPendingEventNotification,
    )
    from stripe.events._v1_source_mandate_notification_submitted_event import (
        V1SourceMandateNotificationSubmittedEvent as V1SourceMandateNotificationSubmittedEvent,
        V1SourceMandateNotificationSubmittedEventNotification as V1SourceMandateNotificationSubmittedEventNotification,
    )
    from stripe.events._v1_source_mandate_revoked_event import (
        V1SourceMandateRevokedEvent as V1SourceMandateRevokedEvent,
        V1SourceMandateRevokedEventNotification as V1SourceMandateRevokedEventNotification,
    )
    from stripe.events._v1_source_pending_event import (
        V1SourcePendingEvent as V1SourcePendingEvent,
        V1SourcePendingEventNotification as V1SourcePendingEventNotification,
    )
    from stripe.events._v1_source_refund_attributes_required_event import (
        V1SourceRefundAttributesRequiredEvent as V1SourceRefundAttributesRequiredEvent,
        V1SourceRefundAttributesRequiredEventNotification as V1SourceRefundAttributesRequiredEventNotification,
    )
    from stripe.events._v1_source_transaction_failed_event import (
        V1SourceTransactionFailedEvent as V1SourceTransactionFailedEvent,
        V1SourceTransactionFailedEventNotification as V1SourceTransactionFailedEventNotification,
    )
    from stripe.events._v1_source_transaction_pending_event import (
        V1SourceTransactionPendingEvent as V1SourceTransactionPendingEvent,
        V1SourceTransactionPendingEventNotification as V1SourceTransactionPendingEventNotification,
    )
    from stripe.events._v1_source_transaction_succeeded_event import (
        V1SourceTransactionSucceededEvent as V1SourceTransactionSucceededEvent,
        V1SourceTransactionSucceededEventNotification as V1SourceTransactionSucceededEventNotification,
    )
    from stripe.events._v1_subscription_schedule_aborted_event import (
        V1SubscriptionScheduleAbortedEvent as V1SubscriptionScheduleAbortedEvent,
        V1SubscriptionScheduleAbortedEventNotification as V1SubscriptionScheduleAbortedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_canceled_event import (
        V1SubscriptionScheduleCanceledEvent as V1SubscriptionScheduleCanceledEvent,
        V1SubscriptionScheduleCanceledEventNotification as V1SubscriptionScheduleCanceledEventNotification,
    )
    from stripe.events._v1_subscription_schedule_completed_event import (
        V1SubscriptionScheduleCompletedEvent as V1SubscriptionScheduleCompletedEvent,
        V1SubscriptionScheduleCompletedEventNotification as V1SubscriptionScheduleCompletedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_created_event import (
        V1SubscriptionScheduleCreatedEvent as V1SubscriptionScheduleCreatedEvent,
        V1SubscriptionScheduleCreatedEventNotification as V1SubscriptionScheduleCreatedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_expiring_event import (
        V1SubscriptionScheduleExpiringEvent as V1SubscriptionScheduleExpiringEvent,
        V1SubscriptionScheduleExpiringEventNotification as V1SubscriptionScheduleExpiringEventNotification,
    )
    from stripe.events._v1_subscription_schedule_phase_added_event import (
        V1SubscriptionSchedulePhaseAddedEvent as V1SubscriptionSchedulePhaseAddedEvent,
        V1SubscriptionSchedulePhaseAddedEventNotification as V1SubscriptionSchedulePhaseAddedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_phase_default_tax_rates_changed_event import (
        V1SubscriptionSchedulePhaseDefaultTaxRatesChangedEvent as V1SubscriptionSchedulePhaseDefaultTaxRatesChangedEvent,
        V1SubscriptionSchedulePhaseDefaultTaxRatesChangedEventNotification as V1SubscriptionSchedulePhaseDefaultTaxRatesChangedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_phase_end_date_changed_event import (
        V1SubscriptionSchedulePhaseEndDateChangedEvent as V1SubscriptionSchedulePhaseEndDateChangedEvent,
        V1SubscriptionSchedulePhaseEndDateChangedEventNotification as V1SubscriptionSchedulePhaseEndDateChangedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_phase_removed_event import (
        V1SubscriptionSchedulePhaseRemovedEvent as V1SubscriptionSchedulePhaseRemovedEvent,
        V1SubscriptionSchedulePhaseRemovedEventNotification as V1SubscriptionSchedulePhaseRemovedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_phase_started_event import (
        V1SubscriptionSchedulePhaseStartedEvent as V1SubscriptionSchedulePhaseStartedEvent,
        V1SubscriptionSchedulePhaseStartedEventNotification as V1SubscriptionSchedulePhaseStartedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_phase_trial_end_changed_event import (
        V1SubscriptionSchedulePhaseTrialEndChangedEvent as V1SubscriptionSchedulePhaseTrialEndChangedEvent,
        V1SubscriptionSchedulePhaseTrialEndChangedEventNotification as V1SubscriptionSchedulePhaseTrialEndChangedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_released_event import (
        V1SubscriptionScheduleReleasedEvent as V1SubscriptionScheduleReleasedEvent,
        V1SubscriptionScheduleReleasedEventNotification as V1SubscriptionScheduleReleasedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_updated_event import (
        V1SubscriptionScheduleUpdatedEvent as V1SubscriptionScheduleUpdatedEvent,
        V1SubscriptionScheduleUpdatedEventNotification as V1SubscriptionScheduleUpdatedEventNotification,
    )
    from stripe.events._v1_tax_rate_activated_event import (
        V1TaxRateActivatedEvent as V1TaxRateActivatedEvent,
        V1TaxRateActivatedEventNotification as V1TaxRateActivatedEventNotification,
    )
    from stripe.events._v1_tax_rate_created_event import (
        V1TaxRateCreatedEvent as V1TaxRateCreatedEvent,
        V1TaxRateCreatedEventNotification as V1TaxRateCreatedEventNotification,
    )
    from stripe.events._v1_tax_rate_deactivated_event import (
        V1TaxRateDeactivatedEvent as V1TaxRateDeactivatedEvent,
        V1TaxRateDeactivatedEventNotification as V1TaxRateDeactivatedEventNotification,
    )
    from stripe.events._v1_tax_rate_updated_event import (
        V1TaxRateUpdatedEvent as V1TaxRateUpdatedEvent,
        V1TaxRateUpdatedEventNotification as V1TaxRateUpdatedEventNotification,
    )
    from stripe.events._v1_tax_settings_active_event import (
        V1TaxSettingsActiveEvent as V1TaxSettingsActiveEvent,
        V1TaxSettingsActiveEventNotification as V1TaxSettingsActiveEventNotification,
    )
    from stripe.events._v1_tax_settings_pending_event import (
        V1TaxSettingsPendingEvent as V1TaxSettingsPendingEvent,
        V1TaxSettingsPendingEventNotification as V1TaxSettingsPendingEventNotification,
    )
    from stripe.events._v1_tax_settings_updated_event import (
        V1TaxSettingsUpdatedEvent as V1TaxSettingsUpdatedEvent,
        V1TaxSettingsUpdatedEventNotification as V1TaxSettingsUpdatedEventNotification,
    )
    from stripe.events._v1_terminal_reader_action_failed_event import (
        V1TerminalReaderActionFailedEvent as V1TerminalReaderActionFailedEvent,
        V1TerminalReaderActionFailedEventNotification as V1TerminalReaderActionFailedEventNotification,
    )
    from stripe.events._v1_terminal_reader_action_succeeded_event import (
        V1TerminalReaderActionSucceededEvent as V1TerminalReaderActionSucceededEvent,
        V1TerminalReaderActionSucceededEventNotification as V1TerminalReaderActionSucceededEventNotification,
    )
    from stripe.events._v1_terminal_reader_action_updated_event import (
        V1TerminalReaderActionUpdatedEvent as V1TerminalReaderActionUpdatedEvent,
        V1TerminalReaderActionUpdatedEventNotification as V1TerminalReaderActionUpdatedEventNotification,
    )
    from stripe.events._v1_test_helpers_test_clock_advancing_event import (
        V1TestHelpersTestClockAdvancingEvent as V1TestHelpersTestClockAdvancingEvent,
        V1TestHelpersTestClockAdvancingEventNotification as V1TestHelpersTestClockAdvancingEventNotification,
    )
    from stripe.events._v1_test_helpers_test_clock_created_event import (
        V1TestHelpersTestClockCreatedEvent as V1TestHelpersTestClockCreatedEvent,
        V1TestHelpersTestClockCreatedEventNotification as V1TestHelpersTestClockCreatedEventNotification,
    )
    from stripe.events._v1_test_helpers_test_clock_deleted_event import (
        V1TestHelpersTestClockDeletedEvent as V1TestHelpersTestClockDeletedEvent,
        V1TestHelpersTestClockDeletedEventNotification as V1TestHelpersTestClockDeletedEventNotification,
    )
    from stripe.events._v1_test_helpers_test_clock_internal_failure_event import (
        V1TestHelpersTestClockInternalFailureEvent as V1TestHelpersTestClockInternalFailureEvent,
        V1TestHelpersTestClockInternalFailureEventNotification as V1TestHelpersTestClockInternalFailureEventNotification,
    )
    from stripe.events._v1_test_helpers_test_clock_ready_event import (
        V1TestHelpersTestClockReadyEvent as V1TestHelpersTestClockReadyEvent,
        V1TestHelpersTestClockReadyEventNotification as V1TestHelpersTestClockReadyEventNotification,
    )
    from stripe.events._v1_topup_canceled_event import (
        V1TopupCanceledEvent as V1TopupCanceledEvent,
        V1TopupCanceledEventNotification as V1TopupCanceledEventNotification,
    )
    from stripe.events._v1_topup_created_event import (
        V1TopupCreatedEvent as V1TopupCreatedEvent,
        V1TopupCreatedEventNotification as V1TopupCreatedEventNotification,
    )
    from stripe.events._v1_topup_failed_event import (
        V1TopupFailedEvent as V1TopupFailedEvent,
        V1TopupFailedEventNotification as V1TopupFailedEventNotification,
    )
    from stripe.events._v1_topup_reversed_event import (
        V1TopupReversedEvent as V1TopupReversedEvent,
        V1TopupReversedEventNotification as V1TopupReversedEventNotification,
    )
    from stripe.events._v1_topup_succeeded_event import (
        V1TopupSucceededEvent as V1TopupSucceededEvent,
        V1TopupSucceededEventNotification as V1TopupSucceededEventNotification,
    )
    from stripe.events._v1_transfer_created_event import (
        V1TransferCreatedEvent as V1TransferCreatedEvent,
        V1TransferCreatedEventNotification as V1TransferCreatedEventNotification,
    )
    from stripe.events._v1_transfer_reversed_event import (
        V1TransferReversedEvent as V1TransferReversedEvent,
        V1TransferReversedEventNotification as V1TransferReversedEventNotification,
    )
    from stripe.events._v1_transfer_updated_event import (
        V1TransferUpdatedEvent as V1TransferUpdatedEvent,
        V1TransferUpdatedEventNotification as V1TransferUpdatedEventNotification,
    )
    from stripe.events._v1_treasury_received_debit_failed_event import (
        V1TreasuryReceivedDebitFailedEvent as V1TreasuryReceivedDebitFailedEvent,
        V1TreasuryReceivedDebitFailedEventNotification as V1TreasuryReceivedDebitFailedEventNotification,
    )
    from stripe.events._v1_treasury_received_debit_succeeded_event import (
        V1TreasuryReceivedDebitSucceededEvent as V1TreasuryReceivedDebitSucceededEvent,
        V1TreasuryReceivedDebitSucceededEventNotification as V1TreasuryReceivedDebitSucceededEventNotification,
    )
    from stripe.events._v2_billing_contract_activated_event import (
        V2BillingContractActivatedEvent as V2BillingContractActivatedEvent,
        V2BillingContractActivatedEventNotification as V2BillingContractActivatedEventNotification,
    )
    from stripe.events._v2_billing_contract_canceled_event import (
        V2BillingContractCanceledEvent as V2BillingContractCanceledEvent,
        V2BillingContractCanceledEventNotification as V2BillingContractCanceledEventNotification,
    )
    from stripe.events._v2_billing_contract_collection_blocked_event import (
        V2BillingContractCollectionBlockedEvent as V2BillingContractCollectionBlockedEvent,
        V2BillingContractCollectionBlockedEventNotification as V2BillingContractCollectionBlockedEventNotification,
    )
    from stripe.events._v2_billing_contract_collection_current_event import (
        V2BillingContractCollectionCurrentEvent as V2BillingContractCollectionCurrentEvent,
        V2BillingContractCollectionCurrentEventNotification as V2BillingContractCollectionCurrentEventNotification,
    )
    from stripe.events._v2_billing_contract_collection_past_due_event import (
        V2BillingContractCollectionPastDueEvent as V2BillingContractCollectionPastDueEvent,
        V2BillingContractCollectionPastDueEventNotification as V2BillingContractCollectionPastDueEventNotification,
    )
    from stripe.events._v2_billing_contract_collection_unpaid_event import (
        V2BillingContractCollectionUnpaidEvent as V2BillingContractCollectionUnpaidEvent,
        V2BillingContractCollectionUnpaidEventNotification as V2BillingContractCollectionUnpaidEventNotification,
    )
    from stripe.events._v2_billing_contract_created_event import (
        V2BillingContractCreatedEvent as V2BillingContractCreatedEvent,
        V2BillingContractCreatedEventNotification as V2BillingContractCreatedEventNotification,
    )
    from stripe.events._v2_billing_contract_ended_event import (
        V2BillingContractEndedEvent as V2BillingContractEndedEvent,
        V2BillingContractEndedEventNotification as V2BillingContractEndedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_created_event import (
        V2BillingContractTermCreatedEvent as V2BillingContractTermCreatedEvent,
        V2BillingContractTermCreatedEventNotification as V2BillingContractTermCreatedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_deleted_event import (
        V2BillingContractTermDeletedEvent as V2BillingContractTermDeletedEvent,
        V2BillingContractTermDeletedEventNotification as V2BillingContractTermDeletedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_pricing_override_ended_event import (
        V2BillingContractTermPricingOverrideEndedEvent as V2BillingContractTermPricingOverrideEndedEvent,
        V2BillingContractTermPricingOverrideEndedEventNotification as V2BillingContractTermPricingOverrideEndedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_pricing_override_started_event import (
        V2BillingContractTermPricingOverrideStartedEvent as V2BillingContractTermPricingOverrideStartedEvent,
        V2BillingContractTermPricingOverrideStartedEventNotification as V2BillingContractTermPricingOverrideStartedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_recurring_price_ended_event import (
        V2BillingContractTermRecurringPriceEndedEvent as V2BillingContractTermRecurringPriceEndedEvent,
        V2BillingContractTermRecurringPriceEndedEventNotification as V2BillingContractTermRecurringPriceEndedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_recurring_price_started_event import (
        V2BillingContractTermRecurringPriceStartedEvent as V2BillingContractTermRecurringPriceStartedEvent,
        V2BillingContractTermRecurringPriceStartedEventNotification as V2BillingContractTermRecurringPriceStartedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_scheduled_fee_service_period_ended_event import (
        V2BillingContractTermScheduledFeeServicePeriodEndedEvent as V2BillingContractTermScheduledFeeServicePeriodEndedEvent,
        V2BillingContractTermScheduledFeeServicePeriodEndedEventNotification as V2BillingContractTermScheduledFeeServicePeriodEndedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_scheduled_fee_service_period_started_event import (
        V2BillingContractTermScheduledFeeServicePeriodStartedEvent as V2BillingContractTermScheduledFeeServicePeriodStartedEvent,
        V2BillingContractTermScheduledFeeServicePeriodStartedEventNotification as V2BillingContractTermScheduledFeeServicePeriodStartedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_updated_event import (
        V2BillingContractTermUpdatedEvent as V2BillingContractTermUpdatedEvent,
        V2BillingContractTermUpdatedEventNotification as V2BillingContractTermUpdatedEventNotification,
    )
    from stripe.events._v2_billing_contract_updated_event import (
        V2BillingContractUpdatedEvent as V2BillingContractUpdatedEvent,
        V2BillingContractUpdatedEventNotification as V2BillingContractUpdatedEventNotification,
    )
    from stripe.events._v2_billing_license_fee_created_event import (
        V2BillingLicenseFeeCreatedEvent as V2BillingLicenseFeeCreatedEvent,
        V2BillingLicenseFeeCreatedEventNotification as V2BillingLicenseFeeCreatedEventNotification,
    )
    from stripe.events._v2_billing_license_fee_updated_event import (
        V2BillingLicenseFeeUpdatedEvent as V2BillingLicenseFeeUpdatedEvent,
        V2BillingLicenseFeeUpdatedEventNotification as V2BillingLicenseFeeUpdatedEventNotification,
    )
    from stripe.events._v2_billing_license_fee_version_created_event import (
        V2BillingLicenseFeeVersionCreatedEvent as V2BillingLicenseFeeVersionCreatedEvent,
        V2BillingLicenseFeeVersionCreatedEventNotification as V2BillingLicenseFeeVersionCreatedEventNotification,
    )
    from stripe.events._v2_billing_licensed_item_created_event import (
        V2BillingLicensedItemCreatedEvent as V2BillingLicensedItemCreatedEvent,
        V2BillingLicensedItemCreatedEventNotification as V2BillingLicensedItemCreatedEventNotification,
    )
    from stripe.events._v2_billing_licensed_item_updated_event import (
        V2BillingLicensedItemUpdatedEvent as V2BillingLicensedItemUpdatedEvent,
        V2BillingLicensedItemUpdatedEventNotification as V2BillingLicensedItemUpdatedEventNotification,
    )
    from stripe.events._v2_billing_metered_item_created_event import (
        V2BillingMeteredItemCreatedEvent as V2BillingMeteredItemCreatedEvent,
        V2BillingMeteredItemCreatedEventNotification as V2BillingMeteredItemCreatedEventNotification,
    )
    from stripe.events._v2_billing_metered_item_updated_event import (
        V2BillingMeteredItemUpdatedEvent as V2BillingMeteredItemUpdatedEvent,
        V2BillingMeteredItemUpdatedEventNotification as V2BillingMeteredItemUpdatedEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_component_created_event import (
        V2BillingPricingPlanComponentCreatedEvent as V2BillingPricingPlanComponentCreatedEvent,
        V2BillingPricingPlanComponentCreatedEventNotification as V2BillingPricingPlanComponentCreatedEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_component_updated_event import (
        V2BillingPricingPlanComponentUpdatedEvent as V2BillingPricingPlanComponentUpdatedEvent,
        V2BillingPricingPlanComponentUpdatedEventNotification as V2BillingPricingPlanComponentUpdatedEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_created_event import (
        V2BillingPricingPlanCreatedEvent as V2BillingPricingPlanCreatedEvent,
        V2BillingPricingPlanCreatedEventNotification as V2BillingPricingPlanCreatedEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_subscription_collection_awaiting_customer_action_event import (
        V2BillingPricingPlanSubscriptionCollectionAwaitingCustomerActionEvent as V2BillingPricingPlanSubscriptionCollectionAwaitingCustomerActionEvent,
        V2BillingPricingPlanSubscriptionCollectionAwaitingCustomerActionEventNotification as V2BillingPricingPlanSubscriptionCollectionAwaitingCustomerActionEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_subscription_collection_current_event import (
        V2BillingPricingPlanSubscriptionCollectionCurrentEvent as V2BillingPricingPlanSubscriptionCollectionCurrentEvent,
        V2BillingPricingPlanSubscriptionCollectionCurrentEventNotification as V2BillingPricingPlanSubscriptionCollectionCurrentEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_subscription_collection_past_due_event import (
        V2BillingPricingPlanSubscriptionCollectionPastDueEvent as V2BillingPricingPlanSubscriptionCollectionPastDueEvent,
        V2BillingPricingPlanSubscriptionCollectionPastDueEventNotification as V2BillingPricingPlanSubscriptionCollectionPastDueEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_subscription_collection_paused_event import (
        V2BillingPricingPlanSubscriptionCollectionPausedEvent as V2BillingPricingPlanSubscriptionCollectionPausedEvent,
        V2BillingPricingPlanSubscriptionCollectionPausedEventNotification as V2BillingPricingPlanSubscriptionCollectionPausedEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_subscription_collection_unpaid_event import (
        V2BillingPricingPlanSubscriptionCollectionUnpaidEvent as V2BillingPricingPlanSubscriptionCollectionUnpaidEvent,
        V2BillingPricingPlanSubscriptionCollectionUnpaidEventNotification as V2BillingPricingPlanSubscriptionCollectionUnpaidEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_subscription_servicing_activated_event import (
        V2BillingPricingPlanSubscriptionServicingActivatedEvent as V2BillingPricingPlanSubscriptionServicingActivatedEvent,
        V2BillingPricingPlanSubscriptionServicingActivatedEventNotification as V2BillingPricingPlanSubscriptionServicingActivatedEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_subscription_servicing_canceled_event import (
        V2BillingPricingPlanSubscriptionServicingCanceledEvent as V2BillingPricingPlanSubscriptionServicingCanceledEvent,
        V2BillingPricingPlanSubscriptionServicingCanceledEventNotification as V2BillingPricingPlanSubscriptionServicingCanceledEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_subscription_servicing_paused_event import (
        V2BillingPricingPlanSubscriptionServicingPausedEvent as V2BillingPricingPlanSubscriptionServicingPausedEvent,
        V2BillingPricingPlanSubscriptionServicingPausedEventNotification as V2BillingPricingPlanSubscriptionServicingPausedEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_updated_event import (
        V2BillingPricingPlanUpdatedEvent as V2BillingPricingPlanUpdatedEvent,
        V2BillingPricingPlanUpdatedEventNotification as V2BillingPricingPlanUpdatedEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_version_created_event import (
        V2BillingPricingPlanVersionCreatedEvent as V2BillingPricingPlanVersionCreatedEvent,
        V2BillingPricingPlanVersionCreatedEventNotification as V2BillingPricingPlanVersionCreatedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_created_event import (
        V2BillingRateCardCreatedEvent as V2BillingRateCardCreatedEvent,
        V2BillingRateCardCreatedEventNotification as V2BillingRateCardCreatedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_custom_pricing_unit_overage_rate_created_event import (
        V2BillingRateCardCustomPricingUnitOverageRateCreatedEvent as V2BillingRateCardCustomPricingUnitOverageRateCreatedEvent,
        V2BillingRateCardCustomPricingUnitOverageRateCreatedEventNotification as V2BillingRateCardCustomPricingUnitOverageRateCreatedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_rate_created_event import (
        V2BillingRateCardRateCreatedEvent as V2BillingRateCardRateCreatedEvent,
        V2BillingRateCardRateCreatedEventNotification as V2BillingRateCardRateCreatedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_activated_event import (
        V2BillingRateCardSubscriptionActivatedEvent as V2BillingRateCardSubscriptionActivatedEvent,
        V2BillingRateCardSubscriptionActivatedEventNotification as V2BillingRateCardSubscriptionActivatedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_canceled_event import (
        V2BillingRateCardSubscriptionCanceledEvent as V2BillingRateCardSubscriptionCanceledEvent,
        V2BillingRateCardSubscriptionCanceledEventNotification as V2BillingRateCardSubscriptionCanceledEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_collection_awaiting_customer_action_event import (
        V2BillingRateCardSubscriptionCollectionAwaitingCustomerActionEvent as V2BillingRateCardSubscriptionCollectionAwaitingCustomerActionEvent,
        V2BillingRateCardSubscriptionCollectionAwaitingCustomerActionEventNotification as V2BillingRateCardSubscriptionCollectionAwaitingCustomerActionEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_collection_current_event import (
        V2BillingRateCardSubscriptionCollectionCurrentEvent as V2BillingRateCardSubscriptionCollectionCurrentEvent,
        V2BillingRateCardSubscriptionCollectionCurrentEventNotification as V2BillingRateCardSubscriptionCollectionCurrentEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_collection_past_due_event import (
        V2BillingRateCardSubscriptionCollectionPastDueEvent as V2BillingRateCardSubscriptionCollectionPastDueEvent,
        V2BillingRateCardSubscriptionCollectionPastDueEventNotification as V2BillingRateCardSubscriptionCollectionPastDueEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_collection_paused_event import (
        V2BillingRateCardSubscriptionCollectionPausedEvent as V2BillingRateCardSubscriptionCollectionPausedEvent,
        V2BillingRateCardSubscriptionCollectionPausedEventNotification as V2BillingRateCardSubscriptionCollectionPausedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_collection_unpaid_event import (
        V2BillingRateCardSubscriptionCollectionUnpaidEvent as V2BillingRateCardSubscriptionCollectionUnpaidEvent,
        V2BillingRateCardSubscriptionCollectionUnpaidEventNotification as V2BillingRateCardSubscriptionCollectionUnpaidEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_servicing_activated_event import (
        V2BillingRateCardSubscriptionServicingActivatedEvent as V2BillingRateCardSubscriptionServicingActivatedEvent,
        V2BillingRateCardSubscriptionServicingActivatedEventNotification as V2BillingRateCardSubscriptionServicingActivatedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_servicing_canceled_event import (
        V2BillingRateCardSubscriptionServicingCanceledEvent as V2BillingRateCardSubscriptionServicingCanceledEvent,
        V2BillingRateCardSubscriptionServicingCanceledEventNotification as V2BillingRateCardSubscriptionServicingCanceledEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_servicing_paused_event import (
        V2BillingRateCardSubscriptionServicingPausedEvent as V2BillingRateCardSubscriptionServicingPausedEvent,
        V2BillingRateCardSubscriptionServicingPausedEventNotification as V2BillingRateCardSubscriptionServicingPausedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_updated_event import (
        V2BillingRateCardUpdatedEvent as V2BillingRateCardUpdatedEvent,
        V2BillingRateCardUpdatedEventNotification as V2BillingRateCardUpdatedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_version_created_event import (
        V2BillingRateCardVersionCreatedEvent as V2BillingRateCardVersionCreatedEvent,
        V2BillingRateCardVersionCreatedEventNotification as V2BillingRateCardVersionCreatedEventNotification,
    )
    from stripe.events._v2_commerce_product_catalog_imports_failed_event import (
        V2CommerceProductCatalogImportsFailedEvent as V2CommerceProductCatalogImportsFailedEvent,
        V2CommerceProductCatalogImportsFailedEventNotification as V2CommerceProductCatalogImportsFailedEventNotification,
    )
    from stripe.events._v2_commerce_product_catalog_imports_processing_event import (
        V2CommerceProductCatalogImportsProcessingEvent as V2CommerceProductCatalogImportsProcessingEvent,
        V2CommerceProductCatalogImportsProcessingEventNotification as V2CommerceProductCatalogImportsProcessingEventNotification,
    )
    from stripe.events._v2_commerce_product_catalog_imports_succeeded_event import (
        V2CommerceProductCatalogImportsSucceededEvent as V2CommerceProductCatalogImportsSucceededEvent,
        V2CommerceProductCatalogImportsSucceededEventNotification as V2CommerceProductCatalogImportsSucceededEventNotification,
    )
    from stripe.events._v2_commerce_product_catalog_imports_succeeded_with_errors_event import (
        V2CommerceProductCatalogImportsSucceededWithErrorsEvent as V2CommerceProductCatalogImportsSucceededWithErrorsEvent,
        V2CommerceProductCatalogImportsSucceededWithErrorsEventNotification as V2CommerceProductCatalogImportsSucceededWithErrorsEventNotification,
    )
    from stripe.events._v2_core_account_closed_event import (
        V2CoreAccountClosedEvent as V2CoreAccountClosedEvent,
        V2CoreAccountClosedEventNotification as V2CoreAccountClosedEventNotification,
    )
    from stripe.events._v2_core_account_connected_event import (
        V2CoreAccountConnectedEvent as V2CoreAccountConnectedEvent,
        V2CoreAccountConnectedEventNotification as V2CoreAccountConnectedEventNotification,
    )
    from stripe.events._v2_core_account_created_event import (
        V2CoreAccountCreatedEvent as V2CoreAccountCreatedEvent,
        V2CoreAccountCreatedEventNotification as V2CoreAccountCreatedEventNotification,
    )
    from stripe.events._v2_core_account_disconnected_event import (
        V2CoreAccountDisconnectedEvent as V2CoreAccountDisconnectedEvent,
        V2CoreAccountDisconnectedEventNotification as V2CoreAccountDisconnectedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_card_creator_capability_status_updated_event import (
        V2CoreAccountIncludingConfigurationCardCreatorCapabilityStatusUpdatedEvent as V2CoreAccountIncludingConfigurationCardCreatorCapabilityStatusUpdatedEvent,
        V2CoreAccountIncludingConfigurationCardCreatorCapabilityStatusUpdatedEventNotification as V2CoreAccountIncludingConfigurationCardCreatorCapabilityStatusUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_card_creator_updated_event import (
        V2CoreAccountIncludingConfigurationCardCreatorUpdatedEvent as V2CoreAccountIncludingConfigurationCardCreatorUpdatedEvent,
        V2CoreAccountIncludingConfigurationCardCreatorUpdatedEventNotification as V2CoreAccountIncludingConfigurationCardCreatorUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_customer_capability_status_updated_event import (
        V2CoreAccountIncludingConfigurationCustomerCapabilityStatusUpdatedEvent as V2CoreAccountIncludingConfigurationCustomerCapabilityStatusUpdatedEvent,
        V2CoreAccountIncludingConfigurationCustomerCapabilityStatusUpdatedEventNotification as V2CoreAccountIncludingConfigurationCustomerCapabilityStatusUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_customer_updated_event import (
        V2CoreAccountIncludingConfigurationCustomerUpdatedEvent as V2CoreAccountIncludingConfigurationCustomerUpdatedEvent,
        V2CoreAccountIncludingConfigurationCustomerUpdatedEventNotification as V2CoreAccountIncludingConfigurationCustomerUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_merchant_capability_status_updated_event import (
        V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent as V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent,
        V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEventNotification as V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_merchant_updated_event import (
        V2CoreAccountIncludingConfigurationMerchantUpdatedEvent as V2CoreAccountIncludingConfigurationMerchantUpdatedEvent,
        V2CoreAccountIncludingConfigurationMerchantUpdatedEventNotification as V2CoreAccountIncludingConfigurationMerchantUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_money_manager_capability_status_updated_event import (
        V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEvent as V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEvent,
        V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEventNotification as V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_money_manager_updated_event import (
        V2CoreAccountIncludingConfigurationMoneyManagerUpdatedEvent as V2CoreAccountIncludingConfigurationMoneyManagerUpdatedEvent,
        V2CoreAccountIncludingConfigurationMoneyManagerUpdatedEventNotification as V2CoreAccountIncludingConfigurationMoneyManagerUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_recipient_capability_status_updated_event import (
        V2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEvent as V2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEvent,
        V2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEventNotification as V2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_recipient_updated_event import (
        V2CoreAccountIncludingConfigurationRecipientUpdatedEvent as V2CoreAccountIncludingConfigurationRecipientUpdatedEvent,
        V2CoreAccountIncludingConfigurationRecipientUpdatedEventNotification as V2CoreAccountIncludingConfigurationRecipientUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_defaults_updated_event import (
        V2CoreAccountIncludingDefaultsUpdatedEvent as V2CoreAccountIncludingDefaultsUpdatedEvent,
        V2CoreAccountIncludingDefaultsUpdatedEventNotification as V2CoreAccountIncludingDefaultsUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_future_requirements_updated_event import (
        V2CoreAccountIncludingFutureRequirementsUpdatedEvent as V2CoreAccountIncludingFutureRequirementsUpdatedEvent,
        V2CoreAccountIncludingFutureRequirementsUpdatedEventNotification as V2CoreAccountIncludingFutureRequirementsUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_identity_updated_event import (
        V2CoreAccountIncludingIdentityUpdatedEvent as V2CoreAccountIncludingIdentityUpdatedEvent,
        V2CoreAccountIncludingIdentityUpdatedEventNotification as V2CoreAccountIncludingIdentityUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_requirements_updated_event import (
        V2CoreAccountIncludingRequirementsUpdatedEvent as V2CoreAccountIncludingRequirementsUpdatedEvent,
        V2CoreAccountIncludingRequirementsUpdatedEventNotification as V2CoreAccountIncludingRequirementsUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_link_returned_event import (
        V2CoreAccountLinkReturnedEvent as V2CoreAccountLinkReturnedEvent,
        V2CoreAccountLinkReturnedEventNotification as V2CoreAccountLinkReturnedEventNotification,
    )
    from stripe.events._v2_core_account_merge_created_event import (
        V2CoreAccountMergeCreatedEvent as V2CoreAccountMergeCreatedEvent,
        V2CoreAccountMergeCreatedEventNotification as V2CoreAccountMergeCreatedEventNotification,
    )
    from stripe.events._v2_core_account_merge_failed_event import (
        V2CoreAccountMergeFailedEvent as V2CoreAccountMergeFailedEvent,
        V2CoreAccountMergeFailedEventNotification as V2CoreAccountMergeFailedEventNotification,
    )
    from stripe.events._v2_core_account_merge_pending_event import (
        V2CoreAccountMergePendingEvent as V2CoreAccountMergePendingEvent,
        V2CoreAccountMergePendingEventNotification as V2CoreAccountMergePendingEventNotification,
    )
    from stripe.events._v2_core_account_merge_reverted_event import (
        V2CoreAccountMergeRevertedEvent as V2CoreAccountMergeRevertedEvent,
        V2CoreAccountMergeRevertedEventNotification as V2CoreAccountMergeRevertedEventNotification,
    )
    from stripe.events._v2_core_account_merge_succeeded_event import (
        V2CoreAccountMergeSucceededEvent as V2CoreAccountMergeSucceededEvent,
        V2CoreAccountMergeSucceededEventNotification as V2CoreAccountMergeSucceededEventNotification,
    )
    from stripe.events._v2_core_account_merge_updated_event import (
        V2CoreAccountMergeUpdatedEvent as V2CoreAccountMergeUpdatedEvent,
        V2CoreAccountMergeUpdatedEventNotification as V2CoreAccountMergeUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_person_created_event import (
        V2CoreAccountPersonCreatedEvent as V2CoreAccountPersonCreatedEvent,
        V2CoreAccountPersonCreatedEventNotification as V2CoreAccountPersonCreatedEventNotification,
    )
    from stripe.events._v2_core_account_person_deleted_event import (
        V2CoreAccountPersonDeletedEvent as V2CoreAccountPersonDeletedEvent,
        V2CoreAccountPersonDeletedEventNotification as V2CoreAccountPersonDeletedEventNotification,
    )
    from stripe.events._v2_core_account_person_updated_event import (
        V2CoreAccountPersonUpdatedEvent as V2CoreAccountPersonUpdatedEvent,
        V2CoreAccountPersonUpdatedEventNotification as V2CoreAccountPersonUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_signals_fraudulent_website_ready_event import (
        V2CoreAccountSignalsFraudulentWebsiteReadyEvent as V2CoreAccountSignalsFraudulentWebsiteReadyEvent,
        V2CoreAccountSignalsFraudulentWebsiteReadyEventNotification as V2CoreAccountSignalsFraudulentWebsiteReadyEventNotification,
    )
    from stripe.events._v2_core_account_updated_event import (
        V2CoreAccountUpdatedEvent as V2CoreAccountUpdatedEvent,
        V2CoreAccountUpdatedEventNotification as V2CoreAccountUpdatedEventNotification,
    )
    from stripe.events._v2_core_approval_request_approved_event import (
        V2CoreApprovalRequestApprovedEvent as V2CoreApprovalRequestApprovedEvent,
        V2CoreApprovalRequestApprovedEventNotification as V2CoreApprovalRequestApprovedEventNotification,
    )
    from stripe.events._v2_core_approval_request_canceled_event import (
        V2CoreApprovalRequestCanceledEvent as V2CoreApprovalRequestCanceledEvent,
        V2CoreApprovalRequestCanceledEventNotification as V2CoreApprovalRequestCanceledEventNotification,
    )
    from stripe.events._v2_core_approval_request_created_event import (
        V2CoreApprovalRequestCreatedEvent as V2CoreApprovalRequestCreatedEvent,
        V2CoreApprovalRequestCreatedEventNotification as V2CoreApprovalRequestCreatedEventNotification,
    )
    from stripe.events._v2_core_approval_request_expired_event import (
        V2CoreApprovalRequestExpiredEvent as V2CoreApprovalRequestExpiredEvent,
        V2CoreApprovalRequestExpiredEventNotification as V2CoreApprovalRequestExpiredEventNotification,
    )
    from stripe.events._v2_core_approval_request_failed_event import (
        V2CoreApprovalRequestFailedEvent as V2CoreApprovalRequestFailedEvent,
        V2CoreApprovalRequestFailedEventNotification as V2CoreApprovalRequestFailedEventNotification,
    )
    from stripe.events._v2_core_approval_request_rejected_event import (
        V2CoreApprovalRequestRejectedEvent as V2CoreApprovalRequestRejectedEvent,
        V2CoreApprovalRequestRejectedEventNotification as V2CoreApprovalRequestRejectedEventNotification,
    )
    from stripe.events._v2_core_approval_request_succeeded_event import (
        V2CoreApprovalRequestSucceededEvent as V2CoreApprovalRequestSucceededEvent,
        V2CoreApprovalRequestSucceededEventNotification as V2CoreApprovalRequestSucceededEventNotification,
    )
    from stripe.events._v2_core_batch_job_batch_failed_event import (
        V2CoreBatchJobBatchFailedEvent as V2CoreBatchJobBatchFailedEvent,
        V2CoreBatchJobBatchFailedEventNotification as V2CoreBatchJobBatchFailedEventNotification,
    )
    from stripe.events._v2_core_batch_job_canceled_event import (
        V2CoreBatchJobCanceledEvent as V2CoreBatchJobCanceledEvent,
        V2CoreBatchJobCanceledEventNotification as V2CoreBatchJobCanceledEventNotification,
    )
    from stripe.events._v2_core_batch_job_completed_event import (
        V2CoreBatchJobCompletedEvent as V2CoreBatchJobCompletedEvent,
        V2CoreBatchJobCompletedEventNotification as V2CoreBatchJobCompletedEventNotification,
    )
    from stripe.events._v2_core_batch_job_created_event import (
        V2CoreBatchJobCreatedEvent as V2CoreBatchJobCreatedEvent,
        V2CoreBatchJobCreatedEventNotification as V2CoreBatchJobCreatedEventNotification,
    )
    from stripe.events._v2_core_batch_job_ready_for_upload_event import (
        V2CoreBatchJobReadyForUploadEvent as V2CoreBatchJobReadyForUploadEvent,
        V2CoreBatchJobReadyForUploadEventNotification as V2CoreBatchJobReadyForUploadEventNotification,
    )
    from stripe.events._v2_core_batch_job_timeout_event import (
        V2CoreBatchJobTimeoutEvent as V2CoreBatchJobTimeoutEvent,
        V2CoreBatchJobTimeoutEventNotification as V2CoreBatchJobTimeoutEventNotification,
    )
    from stripe.events._v2_core_batch_job_updated_event import (
        V2CoreBatchJobUpdatedEvent as V2CoreBatchJobUpdatedEvent,
        V2CoreBatchJobUpdatedEventNotification as V2CoreBatchJobUpdatedEventNotification,
    )
    from stripe.events._v2_core_batch_job_upload_timeout_event import (
        V2CoreBatchJobUploadTimeoutEvent as V2CoreBatchJobUploadTimeoutEvent,
        V2CoreBatchJobUploadTimeoutEventNotification as V2CoreBatchJobUploadTimeoutEventNotification,
    )
    from stripe.events._v2_core_batch_job_validating_event import (
        V2CoreBatchJobValidatingEvent as V2CoreBatchJobValidatingEvent,
        V2CoreBatchJobValidatingEventNotification as V2CoreBatchJobValidatingEventNotification,
    )
    from stripe.events._v2_core_batch_job_validation_failed_event import (
        V2CoreBatchJobValidationFailedEvent as V2CoreBatchJobValidationFailedEvent,
        V2CoreBatchJobValidationFailedEventNotification as V2CoreBatchJobValidationFailedEventNotification,
    )
    from stripe.events._v2_core_claimable_sandbox_claimed_event import (
        V2CoreClaimableSandboxClaimedEvent as V2CoreClaimableSandboxClaimedEvent,
        V2CoreClaimableSandboxClaimedEventNotification as V2CoreClaimableSandboxClaimedEventNotification,
    )
    from stripe.events._v2_core_claimable_sandbox_created_event import (
        V2CoreClaimableSandboxCreatedEvent as V2CoreClaimableSandboxCreatedEvent,
        V2CoreClaimableSandboxCreatedEventNotification as V2CoreClaimableSandboxCreatedEventNotification,
    )
    from stripe.events._v2_core_claimable_sandbox_expired_event import (
        V2CoreClaimableSandboxExpiredEvent as V2CoreClaimableSandboxExpiredEvent,
        V2CoreClaimableSandboxExpiredEventNotification as V2CoreClaimableSandboxExpiredEventNotification,
    )
    from stripe.events._v2_core_claimable_sandbox_expiring_event import (
        V2CoreClaimableSandboxExpiringEvent as V2CoreClaimableSandboxExpiringEvent,
        V2CoreClaimableSandboxExpiringEventNotification as V2CoreClaimableSandboxExpiringEventNotification,
    )
    from stripe.events._v2_core_claimable_sandbox_updated_event import (
        V2CoreClaimableSandboxUpdatedEvent as V2CoreClaimableSandboxUpdatedEvent,
        V2CoreClaimableSandboxUpdatedEventNotification as V2CoreClaimableSandboxUpdatedEventNotification,
    )
    from stripe.events._v2_core_event_destination_ping_event import (
        V2CoreEventDestinationPingEvent as V2CoreEventDestinationPingEvent,
        V2CoreEventDestinationPingEventNotification as V2CoreEventDestinationPingEventNotification,
    )
    from stripe.events._v2_core_health_api_error_firing_event import (
        V2CoreHealthApiErrorFiringEvent as V2CoreHealthApiErrorFiringEvent,
        V2CoreHealthApiErrorFiringEventNotification as V2CoreHealthApiErrorFiringEventNotification,
    )
    from stripe.events._v2_core_health_api_error_resolved_event import (
        V2CoreHealthApiErrorResolvedEvent as V2CoreHealthApiErrorResolvedEvent,
        V2CoreHealthApiErrorResolvedEventNotification as V2CoreHealthApiErrorResolvedEventNotification,
    )
    from stripe.events._v2_core_health_api_latency_firing_event import (
        V2CoreHealthApiLatencyFiringEvent as V2CoreHealthApiLatencyFiringEvent,
        V2CoreHealthApiLatencyFiringEventNotification as V2CoreHealthApiLatencyFiringEventNotification,
    )
    from stripe.events._v2_core_health_api_latency_resolved_event import (
        V2CoreHealthApiLatencyResolvedEvent as V2CoreHealthApiLatencyResolvedEvent,
        V2CoreHealthApiLatencyResolvedEventNotification as V2CoreHealthApiLatencyResolvedEventNotification,
    )
    from stripe.events._v2_core_health_authorization_rate_drop_firing_event import (
        V2CoreHealthAuthorizationRateDropFiringEvent as V2CoreHealthAuthorizationRateDropFiringEvent,
        V2CoreHealthAuthorizationRateDropFiringEventNotification as V2CoreHealthAuthorizationRateDropFiringEventNotification,
    )
    from stripe.events._v2_core_health_authorization_rate_drop_resolved_event import (
        V2CoreHealthAuthorizationRateDropResolvedEvent as V2CoreHealthAuthorizationRateDropResolvedEvent,
        V2CoreHealthAuthorizationRateDropResolvedEventNotification as V2CoreHealthAuthorizationRateDropResolvedEventNotification,
    )
    from stripe.events._v2_core_health_custom_payment_method_adapter_degraded_firing_event import (
        V2CoreHealthCustomPaymentMethodAdapterDegradedFiringEvent as V2CoreHealthCustomPaymentMethodAdapterDegradedFiringEvent,
        V2CoreHealthCustomPaymentMethodAdapterDegradedFiringEventNotification as V2CoreHealthCustomPaymentMethodAdapterDegradedFiringEventNotification,
    )
    from stripe.events._v2_core_health_custom_payment_method_adapter_degraded_resolved_event import (
        V2CoreHealthCustomPaymentMethodAdapterDegradedResolvedEvent as V2CoreHealthCustomPaymentMethodAdapterDegradedResolvedEvent,
        V2CoreHealthCustomPaymentMethodAdapterDegradedResolvedEventNotification as V2CoreHealthCustomPaymentMethodAdapterDegradedResolvedEventNotification,
    )
    from stripe.events._v2_core_health_elements_error_firing_event import (
        V2CoreHealthElementsErrorFiringEvent as V2CoreHealthElementsErrorFiringEvent,
        V2CoreHealthElementsErrorFiringEventNotification as V2CoreHealthElementsErrorFiringEventNotification,
    )
    from stripe.events._v2_core_health_elements_error_resolved_event import (
        V2CoreHealthElementsErrorResolvedEvent as V2CoreHealthElementsErrorResolvedEvent,
        V2CoreHealthElementsErrorResolvedEventNotification as V2CoreHealthElementsErrorResolvedEventNotification,
    )
    from stripe.events._v2_core_health_event_generation_failure_resolved_event import (
        V2CoreHealthEventGenerationFailureResolvedEvent as V2CoreHealthEventGenerationFailureResolvedEvent,
        V2CoreHealthEventGenerationFailureResolvedEventNotification as V2CoreHealthEventGenerationFailureResolvedEventNotification,
    )
    from stripe.events._v2_core_health_fraud_rate_increased_event import (
        V2CoreHealthFraudRateIncreasedEvent as V2CoreHealthFraudRateIncreasedEvent,
        V2CoreHealthFraudRateIncreasedEventNotification as V2CoreHealthFraudRateIncreasedEventNotification,
    )
    from stripe.events._v2_core_health_invoice_count_dropped_firing_event import (
        V2CoreHealthInvoiceCountDroppedFiringEvent as V2CoreHealthInvoiceCountDroppedFiringEvent,
        V2CoreHealthInvoiceCountDroppedFiringEventNotification as V2CoreHealthInvoiceCountDroppedFiringEventNotification,
    )
    from stripe.events._v2_core_health_invoice_count_dropped_resolved_event import (
        V2CoreHealthInvoiceCountDroppedResolvedEvent as V2CoreHealthInvoiceCountDroppedResolvedEvent,
        V2CoreHealthInvoiceCountDroppedResolvedEventNotification as V2CoreHealthInvoiceCountDroppedResolvedEventNotification,
    )
    from stripe.events._v2_core_health_issuing_authorization_request_errors_firing_event import (
        V2CoreHealthIssuingAuthorizationRequestErrorsFiringEvent as V2CoreHealthIssuingAuthorizationRequestErrorsFiringEvent,
        V2CoreHealthIssuingAuthorizationRequestErrorsFiringEventNotification as V2CoreHealthIssuingAuthorizationRequestErrorsFiringEventNotification,
    )
    from stripe.events._v2_core_health_issuing_authorization_request_errors_resolved_event import (
        V2CoreHealthIssuingAuthorizationRequestErrorsResolvedEvent as V2CoreHealthIssuingAuthorizationRequestErrorsResolvedEvent,
        V2CoreHealthIssuingAuthorizationRequestErrorsResolvedEventNotification as V2CoreHealthIssuingAuthorizationRequestErrorsResolvedEventNotification,
    )
    from stripe.events._v2_core_health_issuing_authorization_request_timeout_firing_event import (
        V2CoreHealthIssuingAuthorizationRequestTimeoutFiringEvent as V2CoreHealthIssuingAuthorizationRequestTimeoutFiringEvent,
        V2CoreHealthIssuingAuthorizationRequestTimeoutFiringEventNotification as V2CoreHealthIssuingAuthorizationRequestTimeoutFiringEventNotification,
    )
    from stripe.events._v2_core_health_issuing_authorization_request_timeout_resolved_event import (
        V2CoreHealthIssuingAuthorizationRequestTimeoutResolvedEvent as V2CoreHealthIssuingAuthorizationRequestTimeoutResolvedEvent,
        V2CoreHealthIssuingAuthorizationRequestTimeoutResolvedEventNotification as V2CoreHealthIssuingAuthorizationRequestTimeoutResolvedEventNotification,
    )
    from stripe.events._v2_core_health_meter_event_summaries_delayed_firing_event import (
        V2CoreHealthMeterEventSummariesDelayedFiringEvent as V2CoreHealthMeterEventSummariesDelayedFiringEvent,
        V2CoreHealthMeterEventSummariesDelayedFiringEventNotification as V2CoreHealthMeterEventSummariesDelayedFiringEventNotification,
    )
    from stripe.events._v2_core_health_meter_event_summaries_delayed_resolved_event import (
        V2CoreHealthMeterEventSummariesDelayedResolvedEvent as V2CoreHealthMeterEventSummariesDelayedResolvedEvent,
        V2CoreHealthMeterEventSummariesDelayedResolvedEventNotification as V2CoreHealthMeterEventSummariesDelayedResolvedEventNotification,
    )
    from stripe.events._v2_core_health_metronome_notification_latency_firing_event import (
        V2CoreHealthMetronomeNotificationLatencyFiringEvent as V2CoreHealthMetronomeNotificationLatencyFiringEvent,
        V2CoreHealthMetronomeNotificationLatencyFiringEventNotification as V2CoreHealthMetronomeNotificationLatencyFiringEventNotification,
    )
    from stripe.events._v2_core_health_metronome_notification_latency_resolved_event import (
        V2CoreHealthMetronomeNotificationLatencyResolvedEvent as V2CoreHealthMetronomeNotificationLatencyResolvedEvent,
        V2CoreHealthMetronomeNotificationLatencyResolvedEventNotification as V2CoreHealthMetronomeNotificationLatencyResolvedEventNotification,
    )
    from stripe.events._v2_core_health_payment_method_error_firing_event import (
        V2CoreHealthPaymentMethodErrorFiringEvent as V2CoreHealthPaymentMethodErrorFiringEvent,
        V2CoreHealthPaymentMethodErrorFiringEventNotification as V2CoreHealthPaymentMethodErrorFiringEventNotification,
    )
    from stripe.events._v2_core_health_payment_method_error_resolved_event import (
        V2CoreHealthPaymentMethodErrorResolvedEvent as V2CoreHealthPaymentMethodErrorResolvedEvent,
        V2CoreHealthPaymentMethodErrorResolvedEventNotification as V2CoreHealthPaymentMethodErrorResolvedEventNotification,
    )
    from stripe.events._v2_core_health_payment_method_maintenance_window_rescheduled_event import (
        V2CoreHealthPaymentMethodMaintenanceWindowRescheduledEvent as V2CoreHealthPaymentMethodMaintenanceWindowRescheduledEvent,
        V2CoreHealthPaymentMethodMaintenanceWindowRescheduledEventNotification as V2CoreHealthPaymentMethodMaintenanceWindowRescheduledEventNotification,
    )
    from stripe.events._v2_core_health_payment_method_maintenance_window_scheduled_event import (
        V2CoreHealthPaymentMethodMaintenanceWindowScheduledEvent as V2CoreHealthPaymentMethodMaintenanceWindowScheduledEvent,
        V2CoreHealthPaymentMethodMaintenanceWindowScheduledEventNotification as V2CoreHealthPaymentMethodMaintenanceWindowScheduledEventNotification,
    )
    from stripe.events._v2_core_health_sepa_debit_delayed_firing_event import (
        V2CoreHealthSepaDebitDelayedFiringEvent as V2CoreHealthSepaDebitDelayedFiringEvent,
        V2CoreHealthSepaDebitDelayedFiringEventNotification as V2CoreHealthSepaDebitDelayedFiringEventNotification,
    )
    from stripe.events._v2_core_health_sepa_debit_delayed_resolved_event import (
        V2CoreHealthSepaDebitDelayedResolvedEvent as V2CoreHealthSepaDebitDelayedResolvedEvent,
        V2CoreHealthSepaDebitDelayedResolvedEventNotification as V2CoreHealthSepaDebitDelayedResolvedEventNotification,
    )
    from stripe.events._v2_core_health_traffic_volume_drop_firing_event import (
        V2CoreHealthTrafficVolumeDropFiringEvent as V2CoreHealthTrafficVolumeDropFiringEvent,
        V2CoreHealthTrafficVolumeDropFiringEventNotification as V2CoreHealthTrafficVolumeDropFiringEventNotification,
    )
    from stripe.events._v2_core_health_traffic_volume_drop_resolved_event import (
        V2CoreHealthTrafficVolumeDropResolvedEvent as V2CoreHealthTrafficVolumeDropResolvedEvent,
        V2CoreHealthTrafficVolumeDropResolvedEventNotification as V2CoreHealthTrafficVolumeDropResolvedEventNotification,
    )
    from stripe.events._v2_core_health_webhook_latency_firing_event import (
        V2CoreHealthWebhookLatencyFiringEvent as V2CoreHealthWebhookLatencyFiringEvent,
        V2CoreHealthWebhookLatencyFiringEventNotification as V2CoreHealthWebhookLatencyFiringEventNotification,
    )
    from stripe.events._v2_core_health_webhook_latency_resolved_event import (
        V2CoreHealthWebhookLatencyResolvedEvent as V2CoreHealthWebhookLatencyResolvedEvent,
        V2CoreHealthWebhookLatencyResolvedEventNotification as V2CoreHealthWebhookLatencyResolvedEventNotification,
    )
    from stripe.events._v2_core_vault_network_token_activated_event import (
        V2CoreVaultNetworkTokenActivatedEvent as V2CoreVaultNetworkTokenActivatedEvent,
        V2CoreVaultNetworkTokenActivatedEventNotification as V2CoreVaultNetworkTokenActivatedEventNotification,
    )
    from stripe.events._v2_core_vault_network_token_authorization_requirements_changed_event import (
        V2CoreVaultNetworkTokenAuthorizationRequirementsChangedEvent as V2CoreVaultNetworkTokenAuthorizationRequirementsChangedEvent,
        V2CoreVaultNetworkTokenAuthorizationRequirementsChangedEventNotification as V2CoreVaultNetworkTokenAuthorizationRequirementsChangedEventNotification,
    )
    from stripe.events._v2_core_vault_network_token_deactivated_event import (
        V2CoreVaultNetworkTokenDeactivatedEvent as V2CoreVaultNetworkTokenDeactivatedEvent,
        V2CoreVaultNetworkTokenDeactivatedEventNotification as V2CoreVaultNetworkTokenDeactivatedEventNotification,
    )
    from stripe.events._v2_core_vault_network_token_details_updated_event import (
        V2CoreVaultNetworkTokenDetailsUpdatedEvent as V2CoreVaultNetworkTokenDetailsUpdatedEvent,
        V2CoreVaultNetworkTokenDetailsUpdatedEventNotification as V2CoreVaultNetworkTokenDetailsUpdatedEventNotification,
    )
    from stripe.events._v2_core_vault_network_token_suspended_event import (
        V2CoreVaultNetworkTokenSuspendedEvent as V2CoreVaultNetworkTokenSuspendedEvent,
        V2CoreVaultNetworkTokenSuspendedEventNotification as V2CoreVaultNetworkTokenSuspendedEventNotification,
    )
    from stripe.events._v2_core_vault_network_token_underlying_card_updated_event import (
        V2CoreVaultNetworkTokenUnderlyingCardUpdatedEvent as V2CoreVaultNetworkTokenUnderlyingCardUpdatedEvent,
        V2CoreVaultNetworkTokenUnderlyingCardUpdatedEventNotification as V2CoreVaultNetworkTokenUnderlyingCardUpdatedEventNotification,
    )
    from stripe.events._v2_core_vault_outbound_route_created_event import (
        V2CoreVaultOutboundRouteCreatedEvent as V2CoreVaultOutboundRouteCreatedEvent,
        V2CoreVaultOutboundRouteCreatedEventNotification as V2CoreVaultOutboundRouteCreatedEventNotification,
    )
    from stripe.events._v2_core_vault_outbound_route_deleted_event import (
        V2CoreVaultOutboundRouteDeletedEvent as V2CoreVaultOutboundRouteDeletedEvent,
        V2CoreVaultOutboundRouteDeletedEventNotification as V2CoreVaultOutboundRouteDeletedEventNotification,
    )
    from stripe.events._v2_core_vault_outbound_route_updated_event import (
        V2CoreVaultOutboundRouteUpdatedEvent as V2CoreVaultOutboundRouteUpdatedEvent,
        V2CoreVaultOutboundRouteUpdatedEventNotification as V2CoreVaultOutboundRouteUpdatedEventNotification,
    )
    from stripe.events._v2_data_query_run_created_event import (
        V2DataQueryRunCreatedEvent as V2DataQueryRunCreatedEvent,
        V2DataQueryRunCreatedEventNotification as V2DataQueryRunCreatedEventNotification,
    )
    from stripe.events._v2_data_query_run_failed_event import (
        V2DataQueryRunFailedEvent as V2DataQueryRunFailedEvent,
        V2DataQueryRunFailedEventNotification as V2DataQueryRunFailedEventNotification,
    )
    from stripe.events._v2_data_query_run_succeeded_event import (
        V2DataQueryRunSucceededEvent as V2DataQueryRunSucceededEvent,
        V2DataQueryRunSucceededEventNotification as V2DataQueryRunSucceededEventNotification,
    )
    from stripe.events._v2_data_query_run_updated_event import (
        V2DataQueryRunUpdatedEvent as V2DataQueryRunUpdatedEvent,
        V2DataQueryRunUpdatedEventNotification as V2DataQueryRunUpdatedEventNotification,
    )
    from stripe.events._v2_data_report_run_created_event import (
        V2DataReportRunCreatedEvent as V2DataReportRunCreatedEvent,
        V2DataReportRunCreatedEventNotification as V2DataReportRunCreatedEventNotification,
    )
    from stripe.events._v2_data_report_run_failed_event import (
        V2DataReportRunFailedEvent as V2DataReportRunFailedEvent,
        V2DataReportRunFailedEventNotification as V2DataReportRunFailedEventNotification,
    )
    from stripe.events._v2_data_report_run_succeeded_event import (
        V2DataReportRunSucceededEvent as V2DataReportRunSucceededEvent,
        V2DataReportRunSucceededEventNotification as V2DataReportRunSucceededEventNotification,
    )
    from stripe.events._v2_data_report_run_updated_event import (
        V2DataReportRunUpdatedEvent as V2DataReportRunUpdatedEvent,
        V2DataReportRunUpdatedEventNotification as V2DataReportRunUpdatedEventNotification,
    )
    from stripe.events._v2_data_reporting_query_run_created_event import (
        V2DataReportingQueryRunCreatedEvent as V2DataReportingQueryRunCreatedEvent,
        V2DataReportingQueryRunCreatedEventNotification as V2DataReportingQueryRunCreatedEventNotification,
    )
    from stripe.events._v2_data_reporting_query_run_failed_event import (
        V2DataReportingQueryRunFailedEvent as V2DataReportingQueryRunFailedEvent,
        V2DataReportingQueryRunFailedEventNotification as V2DataReportingQueryRunFailedEventNotification,
    )
    from stripe.events._v2_data_reporting_query_run_succeeded_event import (
        V2DataReportingQueryRunSucceededEvent as V2DataReportingQueryRunSucceededEvent,
        V2DataReportingQueryRunSucceededEventNotification as V2DataReportingQueryRunSucceededEventNotification,
    )
    from stripe.events._v2_data_reporting_query_run_updated_event import (
        V2DataReportingQueryRunUpdatedEvent as V2DataReportingQueryRunUpdatedEvent,
        V2DataReportingQueryRunUpdatedEventNotification as V2DataReportingQueryRunUpdatedEventNotification,
    )
    from stripe.events._v2_extend_extension_run_failed_event import (
        V2ExtendExtensionRunFailedEvent as V2ExtendExtensionRunFailedEvent,
        V2ExtendExtensionRunFailedEventNotification as V2ExtendExtensionRunFailedEventNotification,
    )
    from stripe.events._v2_extend_object_definition_created_event import (
        V2ExtendObjectDefinitionCreatedEvent as V2ExtendObjectDefinitionCreatedEvent,
        V2ExtendObjectDefinitionCreatedEventNotification as V2ExtendObjectDefinitionCreatedEventNotification,
    )
    from stripe.events._v2_extend_object_definition_version_created_event import (
        V2ExtendObjectDefinitionVersionCreatedEvent as V2ExtendObjectDefinitionVersionCreatedEvent,
        V2ExtendObjectDefinitionVersionCreatedEventNotification as V2ExtendObjectDefinitionVersionCreatedEventNotification,
    )
    from stripe.events._v2_extend_workflow_run_failed_event import (
        V2ExtendWorkflowRunFailedEvent as V2ExtendWorkflowRunFailedEvent,
        V2ExtendWorkflowRunFailedEventNotification as V2ExtendWorkflowRunFailedEventNotification,
    )
    from stripe.events._v2_extend_workflow_run_started_event import (
        V2ExtendWorkflowRunStartedEvent as V2ExtendWorkflowRunStartedEvent,
        V2ExtendWorkflowRunStartedEventNotification as V2ExtendWorkflowRunStartedEventNotification,
    )
    from stripe.events._v2_extend_workflow_run_succeeded_event import (
        V2ExtendWorkflowRunSucceededEvent as V2ExtendWorkflowRunSucceededEvent,
        V2ExtendWorkflowRunSucceededEventNotification as V2ExtendWorkflowRunSucceededEventNotification,
    )
    from stripe.events._v2_iam_api_key_created_event import (
        V2IamApiKeyCreatedEvent as V2IamApiKeyCreatedEvent,
        V2IamApiKeyCreatedEventNotification as V2IamApiKeyCreatedEventNotification,
    )
    from stripe.events._v2_iam_api_key_default_secret_revealed_event import (
        V2IamApiKeyDefaultSecretRevealedEvent as V2IamApiKeyDefaultSecretRevealedEvent,
        V2IamApiKeyDefaultSecretRevealedEventNotification as V2IamApiKeyDefaultSecretRevealedEventNotification,
    )
    from stripe.events._v2_iam_api_key_expired_event import (
        V2IamApiKeyExpiredEvent as V2IamApiKeyExpiredEvent,
        V2IamApiKeyExpiredEventNotification as V2IamApiKeyExpiredEventNotification,
    )
    from stripe.events._v2_iam_api_key_permissions_updated_event import (
        V2IamApiKeyPermissionsUpdatedEvent as V2IamApiKeyPermissionsUpdatedEvent,
        V2IamApiKeyPermissionsUpdatedEventNotification as V2IamApiKeyPermissionsUpdatedEventNotification,
    )
    from stripe.events._v2_iam_api_key_rotated_event import (
        V2IamApiKeyRotatedEvent as V2IamApiKeyRotatedEvent,
        V2IamApiKeyRotatedEventNotification as V2IamApiKeyRotatedEventNotification,
    )
    from stripe.events._v2_iam_api_key_updated_event import (
        V2IamApiKeyUpdatedEvent as V2IamApiKeyUpdatedEvent,
        V2IamApiKeyUpdatedEventNotification as V2IamApiKeyUpdatedEventNotification,
    )
    from stripe.events._v2_iam_stripe_access_grant_approved_event import (
        V2IamStripeAccessGrantApprovedEvent as V2IamStripeAccessGrantApprovedEvent,
        V2IamStripeAccessGrantApprovedEventNotification as V2IamStripeAccessGrantApprovedEventNotification,
    )
    from stripe.events._v2_iam_stripe_access_grant_canceled_event import (
        V2IamStripeAccessGrantCanceledEvent as V2IamStripeAccessGrantCanceledEvent,
        V2IamStripeAccessGrantCanceledEventNotification as V2IamStripeAccessGrantCanceledEventNotification,
    )
    from stripe.events._v2_iam_stripe_access_grant_denied_event import (
        V2IamStripeAccessGrantDeniedEvent as V2IamStripeAccessGrantDeniedEvent,
        V2IamStripeAccessGrantDeniedEventNotification as V2IamStripeAccessGrantDeniedEventNotification,
    )
    from stripe.events._v2_iam_stripe_access_grant_removed_event import (
        V2IamStripeAccessGrantRemovedEvent as V2IamStripeAccessGrantRemovedEvent,
        V2IamStripeAccessGrantRemovedEventNotification as V2IamStripeAccessGrantRemovedEventNotification,
    )
    from stripe.events._v2_iam_stripe_access_grant_requested_event import (
        V2IamStripeAccessGrantRequestedEvent as V2IamStripeAccessGrantRequestedEvent,
        V2IamStripeAccessGrantRequestedEventNotification as V2IamStripeAccessGrantRequestedEventNotification,
    )
    from stripe.events._v2_iam_stripe_access_grant_updated_event import (
        V2IamStripeAccessGrantUpdatedEvent as V2IamStripeAccessGrantUpdatedEvent,
        V2IamStripeAccessGrantUpdatedEventNotification as V2IamStripeAccessGrantUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_adjustment_created_event import (
        V2MoneyManagementAdjustmentCreatedEvent as V2MoneyManagementAdjustmentCreatedEvent,
        V2MoneyManagementAdjustmentCreatedEventNotification as V2MoneyManagementAdjustmentCreatedEventNotification,
    )
    from stripe.events._v2_money_management_debit_dispute_failed_event import (
        V2MoneyManagementDebitDisputeFailedEvent as V2MoneyManagementDebitDisputeFailedEvent,
        V2MoneyManagementDebitDisputeFailedEventNotification as V2MoneyManagementDebitDisputeFailedEventNotification,
    )
    from stripe.events._v2_money_management_debit_dispute_submitted_event import (
        V2MoneyManagementDebitDisputeSubmittedEvent as V2MoneyManagementDebitDisputeSubmittedEvent,
        V2MoneyManagementDebitDisputeSubmittedEventNotification as V2MoneyManagementDebitDisputeSubmittedEventNotification,
    )
    from stripe.events._v2_money_management_debit_dispute_succeeded_event import (
        V2MoneyManagementDebitDisputeSucceededEvent as V2MoneyManagementDebitDisputeSucceededEvent,
        V2MoneyManagementDebitDisputeSucceededEventNotification as V2MoneyManagementDebitDisputeSucceededEventNotification,
    )
    from stripe.events._v2_money_management_dispute_adjustment_created_event import (
        V2MoneyManagementDisputeAdjustmentCreatedEvent as V2MoneyManagementDisputeAdjustmentCreatedEvent,
        V2MoneyManagementDisputeAdjustmentCreatedEventNotification as V2MoneyManagementDisputeAdjustmentCreatedEventNotification,
    )
    from stripe.events._v2_money_management_dispute_created_event import (
        V2MoneyManagementDisputeCreatedEvent as V2MoneyManagementDisputeCreatedEvent,
        V2MoneyManagementDisputeCreatedEventNotification as V2MoneyManagementDisputeCreatedEventNotification,
    )
    from stripe.events._v2_money_management_dispute_lost_event import (
        V2MoneyManagementDisputeLostEvent as V2MoneyManagementDisputeLostEvent,
        V2MoneyManagementDisputeLostEventNotification as V2MoneyManagementDisputeLostEventNotification,
    )
    from stripe.events._v2_money_management_dispute_updated_event import (
        V2MoneyManagementDisputeUpdatedEvent as V2MoneyManagementDisputeUpdatedEvent,
        V2MoneyManagementDisputeUpdatedEventNotification as V2MoneyManagementDisputeUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_dispute_won_event import (
        V2MoneyManagementDisputeWonEvent as V2MoneyManagementDisputeWonEvent,
        V2MoneyManagementDisputeWonEventNotification as V2MoneyManagementDisputeWonEventNotification,
    )
    from stripe.events._v2_money_management_earned_credit_succeeded_event import (
        V2MoneyManagementEarnedCreditSucceededEvent as V2MoneyManagementEarnedCreditSucceededEvent,
        V2MoneyManagementEarnedCreditSucceededEventNotification as V2MoneyManagementEarnedCreditSucceededEventNotification,
    )
    from stripe.events._v2_money_management_financial_account_created_event import (
        V2MoneyManagementFinancialAccountCreatedEvent as V2MoneyManagementFinancialAccountCreatedEvent,
        V2MoneyManagementFinancialAccountCreatedEventNotification as V2MoneyManagementFinancialAccountCreatedEventNotification,
    )
    from stripe.events._v2_money_management_financial_account_statement_created_event import (
        V2MoneyManagementFinancialAccountStatementCreatedEvent as V2MoneyManagementFinancialAccountStatementCreatedEvent,
        V2MoneyManagementFinancialAccountStatementCreatedEventNotification as V2MoneyManagementFinancialAccountStatementCreatedEventNotification,
    )
    from stripe.events._v2_money_management_financial_account_statement_restated_event import (
        V2MoneyManagementFinancialAccountStatementRestatedEvent as V2MoneyManagementFinancialAccountStatementRestatedEvent,
        V2MoneyManagementFinancialAccountStatementRestatedEventNotification as V2MoneyManagementFinancialAccountStatementRestatedEventNotification,
    )
    from stripe.events._v2_money_management_financial_account_updated_event import (
        V2MoneyManagementFinancialAccountUpdatedEvent as V2MoneyManagementFinancialAccountUpdatedEvent,
        V2MoneyManagementFinancialAccountUpdatedEventNotification as V2MoneyManagementFinancialAccountUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_financial_account_wallet_export_completed_event import (
        V2MoneyManagementFinancialAccountWalletExportCompletedEvent as V2MoneyManagementFinancialAccountWalletExportCompletedEvent,
        V2MoneyManagementFinancialAccountWalletExportCompletedEventNotification as V2MoneyManagementFinancialAccountWalletExportCompletedEventNotification,
    )
    from stripe.events._v2_money_management_financial_account_wallet_export_pending_event import (
        V2MoneyManagementFinancialAccountWalletExportPendingEvent as V2MoneyManagementFinancialAccountWalletExportPendingEvent,
        V2MoneyManagementFinancialAccountWalletExportPendingEventNotification as V2MoneyManagementFinancialAccountWalletExportPendingEventNotification,
    )
    from stripe.events._v2_money_management_financial_account_wallet_export_ready_event import (
        V2MoneyManagementFinancialAccountWalletExportReadyEvent as V2MoneyManagementFinancialAccountWalletExportReadyEvent,
        V2MoneyManagementFinancialAccountWalletExportReadyEventNotification as V2MoneyManagementFinancialAccountWalletExportReadyEventNotification,
    )
    from stripe.events._v2_money_management_financial_address_activated_event import (
        V2MoneyManagementFinancialAddressActivatedEvent as V2MoneyManagementFinancialAddressActivatedEvent,
        V2MoneyManagementFinancialAddressActivatedEventNotification as V2MoneyManagementFinancialAddressActivatedEventNotification,
    )
    from stripe.events._v2_money_management_financial_address_failed_event import (
        V2MoneyManagementFinancialAddressFailedEvent as V2MoneyManagementFinancialAddressFailedEvent,
        V2MoneyManagementFinancialAddressFailedEventNotification as V2MoneyManagementFinancialAddressFailedEventNotification,
    )
    from stripe.events._v2_money_management_funding_intent_canceled_event import (
        V2MoneyManagementFundingIntentCanceledEvent as V2MoneyManagementFundingIntentCanceledEvent,
        V2MoneyManagementFundingIntentCanceledEventNotification as V2MoneyManagementFundingIntentCanceledEventNotification,
    )
    from stripe.events._v2_money_management_funding_intent_created_event import (
        V2MoneyManagementFundingIntentCreatedEvent as V2MoneyManagementFundingIntentCreatedEvent,
        V2MoneyManagementFundingIntentCreatedEventNotification as V2MoneyManagementFundingIntentCreatedEventNotification,
    )
    from stripe.events._v2_money_management_funding_intent_processing_event import (
        V2MoneyManagementFundingIntentProcessingEvent as V2MoneyManagementFundingIntentProcessingEvent,
        V2MoneyManagementFundingIntentProcessingEventNotification as V2MoneyManagementFundingIntentProcessingEventNotification,
    )
    from stripe.events._v2_money_management_funding_intent_requires_action_event import (
        V2MoneyManagementFundingIntentRequiresActionEvent as V2MoneyManagementFundingIntentRequiresActionEvent,
        V2MoneyManagementFundingIntentRequiresActionEventNotification as V2MoneyManagementFundingIntentRequiresActionEventNotification,
    )
    from stripe.events._v2_money_management_funding_intent_requires_confirmation_event import (
        V2MoneyManagementFundingIntentRequiresConfirmationEvent as V2MoneyManagementFundingIntentRequiresConfirmationEvent,
        V2MoneyManagementFundingIntentRequiresConfirmationEventNotification as V2MoneyManagementFundingIntentRequiresConfirmationEventNotification,
    )
    from stripe.events._v2_money_management_funding_intent_succeeded_event import (
        V2MoneyManagementFundingIntentSucceededEvent as V2MoneyManagementFundingIntentSucceededEvent,
        V2MoneyManagementFundingIntentSucceededEventNotification as V2MoneyManagementFundingIntentSucceededEventNotification,
    )
    from stripe.events._v2_money_management_funding_intent_updated_event import (
        V2MoneyManagementFundingIntentUpdatedEvent as V2MoneyManagementFundingIntentUpdatedEvent,
        V2MoneyManagementFundingIntentUpdatedEventNotification as V2MoneyManagementFundingIntentUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_funding_intent_validating_event import (
        V2MoneyManagementFundingIntentValidatingEvent as V2MoneyManagementFundingIntentValidatingEvent,
        V2MoneyManagementFundingIntentValidatingEventNotification as V2MoneyManagementFundingIntentValidatingEventNotification,
    )
    from stripe.events._v2_money_management_inbound_funding_available_event import (
        V2MoneyManagementInboundFundingAvailableEvent as V2MoneyManagementInboundFundingAvailableEvent,
        V2MoneyManagementInboundFundingAvailableEventNotification as V2MoneyManagementInboundFundingAvailableEventNotification,
    )
    from stripe.events._v2_money_management_inbound_funding_check_failed_event import (
        V2MoneyManagementInboundFundingCheckFailedEvent as V2MoneyManagementInboundFundingCheckFailedEvent,
        V2MoneyManagementInboundFundingCheckFailedEventNotification as V2MoneyManagementInboundFundingCheckFailedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_funding_check_processing_event import (
        V2MoneyManagementInboundFundingCheckProcessingEvent as V2MoneyManagementInboundFundingCheckProcessingEvent,
        V2MoneyManagementInboundFundingCheckProcessingEventNotification as V2MoneyManagementInboundFundingCheckProcessingEventNotification,
    )
    from stripe.events._v2_money_management_inbound_funding_check_queued_event import (
        V2MoneyManagementInboundFundingCheckQueuedEvent as V2MoneyManagementInboundFundingCheckQueuedEvent,
        V2MoneyManagementInboundFundingCheckQueuedEventNotification as V2MoneyManagementInboundFundingCheckQueuedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_funding_check_returned_event import (
        V2MoneyManagementInboundFundingCheckReturnedEvent as V2MoneyManagementInboundFundingCheckReturnedEvent,
        V2MoneyManagementInboundFundingCheckReturnedEventNotification as V2MoneyManagementInboundFundingCheckReturnedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_funding_check_succeeded_event import (
        V2MoneyManagementInboundFundingCheckSucceededEvent as V2MoneyManagementInboundFundingCheckSucceededEvent,
        V2MoneyManagementInboundFundingCheckSucceededEventNotification as V2MoneyManagementInboundFundingCheckSucceededEventNotification,
    )
    from stripe.events._v2_money_management_inbound_funding_created_event import (
        V2MoneyManagementInboundFundingCreatedEvent as V2MoneyManagementInboundFundingCreatedEvent,
        V2MoneyManagementInboundFundingCreatedEventNotification as V2MoneyManagementInboundFundingCreatedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_funding_updated_event import (
        V2MoneyManagementInboundFundingUpdatedEvent as V2MoneyManagementInboundFundingUpdatedEvent,
        V2MoneyManagementInboundFundingUpdatedEventNotification as V2MoneyManagementInboundFundingUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_available_event import (
        V2MoneyManagementInboundTransferAvailableEvent as V2MoneyManagementInboundTransferAvailableEvent,
        V2MoneyManagementInboundTransferAvailableEventNotification as V2MoneyManagementInboundTransferAvailableEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_bank_debit_failed_event import (
        V2MoneyManagementInboundTransferBankDebitFailedEvent as V2MoneyManagementInboundTransferBankDebitFailedEvent,
        V2MoneyManagementInboundTransferBankDebitFailedEventNotification as V2MoneyManagementInboundTransferBankDebitFailedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_bank_debit_processing_event import (
        V2MoneyManagementInboundTransferBankDebitProcessingEvent as V2MoneyManagementInboundTransferBankDebitProcessingEvent,
        V2MoneyManagementInboundTransferBankDebitProcessingEventNotification as V2MoneyManagementInboundTransferBankDebitProcessingEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_bank_debit_queued_event import (
        V2MoneyManagementInboundTransferBankDebitQueuedEvent as V2MoneyManagementInboundTransferBankDebitQueuedEvent,
        V2MoneyManagementInboundTransferBankDebitQueuedEventNotification as V2MoneyManagementInboundTransferBankDebitQueuedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_bank_debit_returned_event import (
        V2MoneyManagementInboundTransferBankDebitReturnedEvent as V2MoneyManagementInboundTransferBankDebitReturnedEvent,
        V2MoneyManagementInboundTransferBankDebitReturnedEventNotification as V2MoneyManagementInboundTransferBankDebitReturnedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_bank_debit_succeeded_event import (
        V2MoneyManagementInboundTransferBankDebitSucceededEvent as V2MoneyManagementInboundTransferBankDebitSucceededEvent,
        V2MoneyManagementInboundTransferBankDebitSucceededEventNotification as V2MoneyManagementInboundTransferBankDebitSucceededEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_mandate_activated_event import (
        V2MoneyManagementInboundTransferMandateActivatedEvent as V2MoneyManagementInboundTransferMandateActivatedEvent,
        V2MoneyManagementInboundTransferMandateActivatedEventNotification as V2MoneyManagementInboundTransferMandateActivatedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_mandate_created_event import (
        V2MoneyManagementInboundTransferMandateCreatedEvent as V2MoneyManagementInboundTransferMandateCreatedEvent,
        V2MoneyManagementInboundTransferMandateCreatedEventNotification as V2MoneyManagementInboundTransferMandateCreatedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_mandate_expired_event import (
        V2MoneyManagementInboundTransferMandateExpiredEvent as V2MoneyManagementInboundTransferMandateExpiredEvent,
        V2MoneyManagementInboundTransferMandateExpiredEventNotification as V2MoneyManagementInboundTransferMandateExpiredEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_mandate_refused_event import (
        V2MoneyManagementInboundTransferMandateRefusedEvent as V2MoneyManagementInboundTransferMandateRefusedEvent,
        V2MoneyManagementInboundTransferMandateRefusedEventNotification as V2MoneyManagementInboundTransferMandateRefusedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_mandate_revoked_event import (
        V2MoneyManagementInboundTransferMandateRevokedEvent as V2MoneyManagementInboundTransferMandateRevokedEvent,
        V2MoneyManagementInboundTransferMandateRevokedEventNotification as V2MoneyManagementInboundTransferMandateRevokedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_payment_canceled_event import (
        V2MoneyManagementOutboundPaymentCanceledEvent as V2MoneyManagementOutboundPaymentCanceledEvent,
        V2MoneyManagementOutboundPaymentCanceledEventNotification as V2MoneyManagementOutboundPaymentCanceledEventNotification,
    )
    from stripe.events._v2_money_management_outbound_payment_created_event import (
        V2MoneyManagementOutboundPaymentCreatedEvent as V2MoneyManagementOutboundPaymentCreatedEvent,
        V2MoneyManagementOutboundPaymentCreatedEventNotification as V2MoneyManagementOutboundPaymentCreatedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_payment_failed_event import (
        V2MoneyManagementOutboundPaymentFailedEvent as V2MoneyManagementOutboundPaymentFailedEvent,
        V2MoneyManagementOutboundPaymentFailedEventNotification as V2MoneyManagementOutboundPaymentFailedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_payment_posted_event import (
        V2MoneyManagementOutboundPaymentPostedEvent as V2MoneyManagementOutboundPaymentPostedEvent,
        V2MoneyManagementOutboundPaymentPostedEventNotification as V2MoneyManagementOutboundPaymentPostedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_payment_returned_event import (
        V2MoneyManagementOutboundPaymentReturnedEvent as V2MoneyManagementOutboundPaymentReturnedEvent,
        V2MoneyManagementOutboundPaymentReturnedEventNotification as V2MoneyManagementOutboundPaymentReturnedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_payment_under_review_event import (
        V2MoneyManagementOutboundPaymentUnderReviewEvent as V2MoneyManagementOutboundPaymentUnderReviewEvent,
        V2MoneyManagementOutboundPaymentUnderReviewEventNotification as V2MoneyManagementOutboundPaymentUnderReviewEventNotification,
    )
    from stripe.events._v2_money_management_outbound_payment_updated_event import (
        V2MoneyManagementOutboundPaymentUpdatedEvent as V2MoneyManagementOutboundPaymentUpdatedEvent,
        V2MoneyManagementOutboundPaymentUpdatedEventNotification as V2MoneyManagementOutboundPaymentUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_transfer_canceled_event import (
        V2MoneyManagementOutboundTransferCanceledEvent as V2MoneyManagementOutboundTransferCanceledEvent,
        V2MoneyManagementOutboundTransferCanceledEventNotification as V2MoneyManagementOutboundTransferCanceledEventNotification,
    )
    from stripe.events._v2_money_management_outbound_transfer_created_event import (
        V2MoneyManagementOutboundTransferCreatedEvent as V2MoneyManagementOutboundTransferCreatedEvent,
        V2MoneyManagementOutboundTransferCreatedEventNotification as V2MoneyManagementOutboundTransferCreatedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_transfer_failed_event import (
        V2MoneyManagementOutboundTransferFailedEvent as V2MoneyManagementOutboundTransferFailedEvent,
        V2MoneyManagementOutboundTransferFailedEventNotification as V2MoneyManagementOutboundTransferFailedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_transfer_posted_event import (
        V2MoneyManagementOutboundTransferPostedEvent as V2MoneyManagementOutboundTransferPostedEvent,
        V2MoneyManagementOutboundTransferPostedEventNotification as V2MoneyManagementOutboundTransferPostedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_transfer_returned_event import (
        V2MoneyManagementOutboundTransferReturnedEvent as V2MoneyManagementOutboundTransferReturnedEvent,
        V2MoneyManagementOutboundTransferReturnedEventNotification as V2MoneyManagementOutboundTransferReturnedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_transfer_under_review_event import (
        V2MoneyManagementOutboundTransferUnderReviewEvent as V2MoneyManagementOutboundTransferUnderReviewEvent,
        V2MoneyManagementOutboundTransferUnderReviewEventNotification as V2MoneyManagementOutboundTransferUnderReviewEventNotification,
    )
    from stripe.events._v2_money_management_outbound_transfer_updated_event import (
        V2MoneyManagementOutboundTransferUpdatedEvent as V2MoneyManagementOutboundTransferUpdatedEvent,
        V2MoneyManagementOutboundTransferUpdatedEventNotification as V2MoneyManagementOutboundTransferUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_payout_intent_canceled_event import (
        V2MoneyManagementPayoutIntentCanceledEvent as V2MoneyManagementPayoutIntentCanceledEvent,
        V2MoneyManagementPayoutIntentCanceledEventNotification as V2MoneyManagementPayoutIntentCanceledEventNotification,
    )
    from stripe.events._v2_money_management_payout_intent_created_event import (
        V2MoneyManagementPayoutIntentCreatedEvent as V2MoneyManagementPayoutIntentCreatedEvent,
        V2MoneyManagementPayoutIntentCreatedEventNotification as V2MoneyManagementPayoutIntentCreatedEventNotification,
    )
    from stripe.events._v2_money_management_payout_intent_pending_event import (
        V2MoneyManagementPayoutIntentPendingEvent as V2MoneyManagementPayoutIntentPendingEvent,
        V2MoneyManagementPayoutIntentPendingEventNotification as V2MoneyManagementPayoutIntentPendingEventNotification,
    )
    from stripe.events._v2_money_management_payout_intent_posted_event import (
        V2MoneyManagementPayoutIntentPostedEvent as V2MoneyManagementPayoutIntentPostedEvent,
        V2MoneyManagementPayoutIntentPostedEventNotification as V2MoneyManagementPayoutIntentPostedEventNotification,
    )
    from stripe.events._v2_money_management_payout_intent_processing_event import (
        V2MoneyManagementPayoutIntentProcessingEvent as V2MoneyManagementPayoutIntentProcessingEvent,
        V2MoneyManagementPayoutIntentProcessingEventNotification as V2MoneyManagementPayoutIntentProcessingEventNotification,
    )
    from stripe.events._v2_money_management_payout_intent_requires_action_event import (
        V2MoneyManagementPayoutIntentRequiresActionEvent as V2MoneyManagementPayoutIntentRequiresActionEvent,
        V2MoneyManagementPayoutIntentRequiresActionEventNotification as V2MoneyManagementPayoutIntentRequiresActionEventNotification,
    )
    from stripe.events._v2_money_management_payout_intent_updated_event import (
        V2MoneyManagementPayoutIntentUpdatedEvent as V2MoneyManagementPayoutIntentUpdatedEvent,
        V2MoneyManagementPayoutIntentUpdatedEventNotification as V2MoneyManagementPayoutIntentUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_payout_method_created_event import (
        V2MoneyManagementPayoutMethodCreatedEvent as V2MoneyManagementPayoutMethodCreatedEvent,
        V2MoneyManagementPayoutMethodCreatedEventNotification as V2MoneyManagementPayoutMethodCreatedEventNotification,
    )
    from stripe.events._v2_money_management_payout_method_updated_event import (
        V2MoneyManagementPayoutMethodUpdatedEvent as V2MoneyManagementPayoutMethodUpdatedEvent,
        V2MoneyManagementPayoutMethodUpdatedEventNotification as V2MoneyManagementPayoutMethodUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_received_credit_available_event import (
        V2MoneyManagementReceivedCreditAvailableEvent as V2MoneyManagementReceivedCreditAvailableEvent,
        V2MoneyManagementReceivedCreditAvailableEventNotification as V2MoneyManagementReceivedCreditAvailableEventNotification,
    )
    from stripe.events._v2_money_management_received_credit_failed_event import (
        V2MoneyManagementReceivedCreditFailedEvent as V2MoneyManagementReceivedCreditFailedEvent,
        V2MoneyManagementReceivedCreditFailedEventNotification as V2MoneyManagementReceivedCreditFailedEventNotification,
    )
    from stripe.events._v2_money_management_received_credit_returned_event import (
        V2MoneyManagementReceivedCreditReturnedEvent as V2MoneyManagementReceivedCreditReturnedEvent,
        V2MoneyManagementReceivedCreditReturnedEventNotification as V2MoneyManagementReceivedCreditReturnedEventNotification,
    )
    from stripe.events._v2_money_management_received_credit_succeeded_event import (
        V2MoneyManagementReceivedCreditSucceededEvent as V2MoneyManagementReceivedCreditSucceededEvent,
        V2MoneyManagementReceivedCreditSucceededEventNotification as V2MoneyManagementReceivedCreditSucceededEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_canceled_event import (
        V2MoneyManagementReceivedDebitCanceledEvent as V2MoneyManagementReceivedDebitCanceledEvent,
        V2MoneyManagementReceivedDebitCanceledEventNotification as V2MoneyManagementReceivedDebitCanceledEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_created_event import (
        V2MoneyManagementReceivedDebitCreatedEvent as V2MoneyManagementReceivedDebitCreatedEvent,
        V2MoneyManagementReceivedDebitCreatedEventNotification as V2MoneyManagementReceivedDebitCreatedEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_failed_event import (
        V2MoneyManagementReceivedDebitFailedEvent as V2MoneyManagementReceivedDebitFailedEvent,
        V2MoneyManagementReceivedDebitFailedEventNotification as V2MoneyManagementReceivedDebitFailedEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_mandate_canceled_event import (
        V2MoneyManagementReceivedDebitMandateCanceledEvent as V2MoneyManagementReceivedDebitMandateCanceledEvent,
        V2MoneyManagementReceivedDebitMandateCanceledEventNotification as V2MoneyManagementReceivedDebitMandateCanceledEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_mandate_created_event import (
        V2MoneyManagementReceivedDebitMandateCreatedEvent as V2MoneyManagementReceivedDebitMandateCreatedEvent,
        V2MoneyManagementReceivedDebitMandateCreatedEventNotification as V2MoneyManagementReceivedDebitMandateCreatedEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_mandate_expired_event import (
        V2MoneyManagementReceivedDebitMandateExpiredEvent as V2MoneyManagementReceivedDebitMandateExpiredEvent,
        V2MoneyManagementReceivedDebitMandateExpiredEventNotification as V2MoneyManagementReceivedDebitMandateExpiredEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_mandate_pending_cancellation_event import (
        V2MoneyManagementReceivedDebitMandatePendingCancellationEvent as V2MoneyManagementReceivedDebitMandatePendingCancellationEvent,
        V2MoneyManagementReceivedDebitMandatePendingCancellationEventNotification as V2MoneyManagementReceivedDebitMandatePendingCancellationEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_mandate_updated_event import (
        V2MoneyManagementReceivedDebitMandateUpdatedEvent as V2MoneyManagementReceivedDebitMandateUpdatedEvent,
        V2MoneyManagementReceivedDebitMandateUpdatedEventNotification as V2MoneyManagementReceivedDebitMandateUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_pending_event import (
        V2MoneyManagementReceivedDebitPendingEvent as V2MoneyManagementReceivedDebitPendingEvent,
        V2MoneyManagementReceivedDebitPendingEventNotification as V2MoneyManagementReceivedDebitPendingEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_scheduled_event import (
        V2MoneyManagementReceivedDebitScheduledEvent as V2MoneyManagementReceivedDebitScheduledEvent,
        V2MoneyManagementReceivedDebitScheduledEventNotification as V2MoneyManagementReceivedDebitScheduledEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_succeeded_event import (
        V2MoneyManagementReceivedDebitSucceededEvent as V2MoneyManagementReceivedDebitSucceededEvent,
        V2MoneyManagementReceivedDebitSucceededEventNotification as V2MoneyManagementReceivedDebitSucceededEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_updated_event import (
        V2MoneyManagementReceivedDebitUpdatedEvent as V2MoneyManagementReceivedDebitUpdatedEvent,
        V2MoneyManagementReceivedDebitUpdatedEventNotification as V2MoneyManagementReceivedDebitUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_recipient_verification_created_event import (
        V2MoneyManagementRecipientVerificationCreatedEvent as V2MoneyManagementRecipientVerificationCreatedEvent,
        V2MoneyManagementRecipientVerificationCreatedEventNotification as V2MoneyManagementRecipientVerificationCreatedEventNotification,
    )
    from stripe.events._v2_money_management_recipient_verification_updated_event import (
        V2MoneyManagementRecipientVerificationUpdatedEvent as V2MoneyManagementRecipientVerificationUpdatedEvent,
        V2MoneyManagementRecipientVerificationUpdatedEventNotification as V2MoneyManagementRecipientVerificationUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_reward_program_reward_earned_event import (
        V2MoneyManagementRewardProgramRewardEarnedEvent as V2MoneyManagementRewardProgramRewardEarnedEvent,
        V2MoneyManagementRewardProgramRewardEarnedEventNotification as V2MoneyManagementRewardProgramRewardEarnedEventNotification,
    )
    from stripe.events._v2_money_management_reward_program_reward_reversed_event import (
        V2MoneyManagementRewardProgramRewardReversedEvent as V2MoneyManagementRewardProgramRewardReversedEvent,
        V2MoneyManagementRewardProgramRewardReversedEventNotification as V2MoneyManagementRewardProgramRewardReversedEventNotification,
    )
    from stripe.events._v2_money_management_spending_mandate_canceled_event import (
        V2MoneyManagementSpendingMandateCanceledEvent as V2MoneyManagementSpendingMandateCanceledEvent,
        V2MoneyManagementSpendingMandateCanceledEventNotification as V2MoneyManagementSpendingMandateCanceledEventNotification,
    )
    from stripe.events._v2_money_management_spending_mandate_created_event import (
        V2MoneyManagementSpendingMandateCreatedEvent as V2MoneyManagementSpendingMandateCreatedEvent,
        V2MoneyManagementSpendingMandateCreatedEventNotification as V2MoneyManagementSpendingMandateCreatedEventNotification,
    )
    from stripe.events._v2_money_management_spending_mandate_expired_event import (
        V2MoneyManagementSpendingMandateExpiredEvent as V2MoneyManagementSpendingMandateExpiredEvent,
        V2MoneyManagementSpendingMandateExpiredEventNotification as V2MoneyManagementSpendingMandateExpiredEventNotification,
    )
    from stripe.events._v2_money_management_spending_mandate_pending_cancellation_event import (
        V2MoneyManagementSpendingMandatePendingCancellationEvent as V2MoneyManagementSpendingMandatePendingCancellationEvent,
        V2MoneyManagementSpendingMandatePendingCancellationEventNotification as V2MoneyManagementSpendingMandatePendingCancellationEventNotification,
    )
    from stripe.events._v2_money_management_spending_mandate_updated_event import (
        V2MoneyManagementSpendingMandateUpdatedEvent as V2MoneyManagementSpendingMandateUpdatedEvent,
        V2MoneyManagementSpendingMandateUpdatedEventNotification as V2MoneyManagementSpendingMandateUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_transaction_created_event import (
        V2MoneyManagementTransactionCreatedEvent as V2MoneyManagementTransactionCreatedEvent,
        V2MoneyManagementTransactionCreatedEventNotification as V2MoneyManagementTransactionCreatedEventNotification,
    )
    from stripe.events._v2_money_management_transaction_updated_event import (
        V2MoneyManagementTransactionUpdatedEvent as V2MoneyManagementTransactionUpdatedEvent,
        V2MoneyManagementTransactionUpdatedEventNotification as V2MoneyManagementTransactionUpdatedEventNotification,
    )
    from stripe.events._v2_orchestrated_commerce_agreement_confirmed_event import (
        V2OrchestratedCommerceAgreementConfirmedEvent as V2OrchestratedCommerceAgreementConfirmedEvent,
        V2OrchestratedCommerceAgreementConfirmedEventNotification as V2OrchestratedCommerceAgreementConfirmedEventNotification,
    )
    from stripe.events._v2_orchestrated_commerce_agreement_created_event import (
        V2OrchestratedCommerceAgreementCreatedEvent as V2OrchestratedCommerceAgreementCreatedEvent,
        V2OrchestratedCommerceAgreementCreatedEventNotification as V2OrchestratedCommerceAgreementCreatedEventNotification,
    )
    from stripe.events._v2_orchestrated_commerce_agreement_partially_confirmed_event import (
        V2OrchestratedCommerceAgreementPartiallyConfirmedEvent as V2OrchestratedCommerceAgreementPartiallyConfirmedEvent,
        V2OrchestratedCommerceAgreementPartiallyConfirmedEventNotification as V2OrchestratedCommerceAgreementPartiallyConfirmedEventNotification,
    )
    from stripe.events._v2_orchestrated_commerce_agreement_terminated_event import (
        V2OrchestratedCommerceAgreementTerminatedEvent as V2OrchestratedCommerceAgreementTerminatedEvent,
        V2OrchestratedCommerceAgreementTerminatedEventNotification as V2OrchestratedCommerceAgreementTerminatedEventNotification,
    )
    from stripe.events._v2_payments_off_session_payment_attempt_failed_event import (
        V2PaymentsOffSessionPaymentAttemptFailedEvent as V2PaymentsOffSessionPaymentAttemptFailedEvent,
        V2PaymentsOffSessionPaymentAttemptFailedEventNotification as V2PaymentsOffSessionPaymentAttemptFailedEventNotification,
    )
    from stripe.events._v2_payments_off_session_payment_attempt_started_event import (
        V2PaymentsOffSessionPaymentAttemptStartedEvent as V2PaymentsOffSessionPaymentAttemptStartedEvent,
        V2PaymentsOffSessionPaymentAttemptStartedEventNotification as V2PaymentsOffSessionPaymentAttemptStartedEventNotification,
    )
    from stripe.events._v2_payments_off_session_payment_canceled_event import (
        V2PaymentsOffSessionPaymentCanceledEvent as V2PaymentsOffSessionPaymentCanceledEvent,
        V2PaymentsOffSessionPaymentCanceledEventNotification as V2PaymentsOffSessionPaymentCanceledEventNotification,
    )
    from stripe.events._v2_payments_off_session_payment_created_event import (
        V2PaymentsOffSessionPaymentCreatedEvent as V2PaymentsOffSessionPaymentCreatedEvent,
        V2PaymentsOffSessionPaymentCreatedEventNotification as V2PaymentsOffSessionPaymentCreatedEventNotification,
    )
    from stripe.events._v2_payments_off_session_payment_failed_event import (
        V2PaymentsOffSessionPaymentFailedEvent as V2PaymentsOffSessionPaymentFailedEvent,
        V2PaymentsOffSessionPaymentFailedEventNotification as V2PaymentsOffSessionPaymentFailedEventNotification,
    )
    from stripe.events._v2_payments_off_session_payment_paused_event import (
        V2PaymentsOffSessionPaymentPausedEvent as V2PaymentsOffSessionPaymentPausedEvent,
        V2PaymentsOffSessionPaymentPausedEventNotification as V2PaymentsOffSessionPaymentPausedEventNotification,
    )
    from stripe.events._v2_payments_off_session_payment_resumed_event import (
        V2PaymentsOffSessionPaymentResumedEvent as V2PaymentsOffSessionPaymentResumedEvent,
        V2PaymentsOffSessionPaymentResumedEventNotification as V2PaymentsOffSessionPaymentResumedEventNotification,
    )
    from stripe.events._v2_payments_off_session_payment_succeeded_event import (
        V2PaymentsOffSessionPaymentSucceededEvent as V2PaymentsOffSessionPaymentSucceededEvent,
        V2PaymentsOffSessionPaymentSucceededEventNotification as V2PaymentsOffSessionPaymentSucceededEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_canceled_event import (
        V2PaymentsSettlementAllocationIntentCanceledEvent as V2PaymentsSettlementAllocationIntentCanceledEvent,
        V2PaymentsSettlementAllocationIntentCanceledEventNotification as V2PaymentsSettlementAllocationIntentCanceledEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_created_event import (
        V2PaymentsSettlementAllocationIntentCreatedEvent as V2PaymentsSettlementAllocationIntentCreatedEvent,
        V2PaymentsSettlementAllocationIntentCreatedEventNotification as V2PaymentsSettlementAllocationIntentCreatedEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_errored_event import (
        V2PaymentsSettlementAllocationIntentErroredEvent as V2PaymentsSettlementAllocationIntentErroredEvent,
        V2PaymentsSettlementAllocationIntentErroredEventNotification as V2PaymentsSettlementAllocationIntentErroredEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_funds_not_received_event import (
        V2PaymentsSettlementAllocationIntentFundsNotReceivedEvent as V2PaymentsSettlementAllocationIntentFundsNotReceivedEvent,
        V2PaymentsSettlementAllocationIntentFundsNotReceivedEventNotification as V2PaymentsSettlementAllocationIntentFundsNotReceivedEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_matched_event import (
        V2PaymentsSettlementAllocationIntentMatchedEvent as V2PaymentsSettlementAllocationIntentMatchedEvent,
        V2PaymentsSettlementAllocationIntentMatchedEventNotification as V2PaymentsSettlementAllocationIntentMatchedEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_not_found_event import (
        V2PaymentsSettlementAllocationIntentNotFoundEvent as V2PaymentsSettlementAllocationIntentNotFoundEvent,
        V2PaymentsSettlementAllocationIntentNotFoundEventNotification as V2PaymentsSettlementAllocationIntentNotFoundEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_settled_event import (
        V2PaymentsSettlementAllocationIntentSettledEvent as V2PaymentsSettlementAllocationIntentSettledEvent,
        V2PaymentsSettlementAllocationIntentSettledEventNotification as V2PaymentsSettlementAllocationIntentSettledEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_split_canceled_event import (
        V2PaymentsSettlementAllocationIntentSplitCanceledEvent as V2PaymentsSettlementAllocationIntentSplitCanceledEvent,
        V2PaymentsSettlementAllocationIntentSplitCanceledEventNotification as V2PaymentsSettlementAllocationIntentSplitCanceledEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_split_created_event import (
        V2PaymentsSettlementAllocationIntentSplitCreatedEvent as V2PaymentsSettlementAllocationIntentSplitCreatedEvent,
        V2PaymentsSettlementAllocationIntentSplitCreatedEventNotification as V2PaymentsSettlementAllocationIntentSplitCreatedEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_split_settled_event import (
        V2PaymentsSettlementAllocationIntentSplitSettledEvent as V2PaymentsSettlementAllocationIntentSplitSettledEvent,
        V2PaymentsSettlementAllocationIntentSplitSettledEventNotification as V2PaymentsSettlementAllocationIntentSplitSettledEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_submitted_event import (
        V2PaymentsSettlementAllocationIntentSubmittedEvent as V2PaymentsSettlementAllocationIntentSubmittedEvent,
        V2PaymentsSettlementAllocationIntentSubmittedEventNotification as V2PaymentsSettlementAllocationIntentSubmittedEventNotification,
    )
    from stripe.events._v2_reporting_report_run_created_event import (
        V2ReportingReportRunCreatedEvent as V2ReportingReportRunCreatedEvent,
        V2ReportingReportRunCreatedEventNotification as V2ReportingReportRunCreatedEventNotification,
    )
    from stripe.events._v2_reporting_report_run_failed_event import (
        V2ReportingReportRunFailedEvent as V2ReportingReportRunFailedEvent,
        V2ReportingReportRunFailedEventNotification as V2ReportingReportRunFailedEventNotification,
    )
    from stripe.events._v2_reporting_report_run_succeeded_event import (
        V2ReportingReportRunSucceededEvent as V2ReportingReportRunSucceededEvent,
        V2ReportingReportRunSucceededEventNotification as V2ReportingReportRunSucceededEventNotification,
    )
    from stripe.events._v2_reporting_report_run_updated_event import (
        V2ReportingReportRunUpdatedEvent as V2ReportingReportRunUpdatedEvent,
        V2ReportingReportRunUpdatedEventNotification as V2ReportingReportRunUpdatedEventNotification,
    )
    from stripe.events._v2_risk_evaluation_outcome_delinquency_ready_event import (
        V2RiskEvaluationOutcomeDelinquencyReadyEvent as V2RiskEvaluationOutcomeDelinquencyReadyEvent,
        V2RiskEvaluationOutcomeDelinquencyReadyEventNotification as V2RiskEvaluationOutcomeDelinquencyReadyEventNotification,
    )
    from stripe.events._v2_signals_account_evaluation_complete_event import (
        V2SignalsAccountEvaluationCompleteEvent as V2SignalsAccountEvaluationCompleteEvent,
        V2SignalsAccountEvaluationCompleteEventNotification as V2SignalsAccountEvaluationCompleteEventNotification,
    )
    from stripe.events._v2_signals_account_signal_customer_risk_ready_event import (
        V2SignalsAccountSignalCustomerRiskReadyEvent as V2SignalsAccountSignalCustomerRiskReadyEvent,
        V2SignalsAccountSignalCustomerRiskReadyEventNotification as V2SignalsAccountSignalCustomerRiskReadyEventNotification,
    )
    from stripe.events._v2_signals_account_signal_fraudulent_merchant_ready_event import (
        V2SignalsAccountSignalFraudulentMerchantReadyEvent as V2SignalsAccountSignalFraudulentMerchantReadyEvent,
        V2SignalsAccountSignalFraudulentMerchantReadyEventNotification as V2SignalsAccountSignalFraudulentMerchantReadyEventNotification,
    )
    from stripe.events._v2_signals_account_signal_fraudulent_website_ready_event import (
        V2SignalsAccountSignalFraudulentWebsiteReadyEvent as V2SignalsAccountSignalFraudulentWebsiteReadyEvent,
        V2SignalsAccountSignalFraudulentWebsiteReadyEventNotification as V2SignalsAccountSignalFraudulentWebsiteReadyEventNotification,
    )
    from stripe.events._v2_signals_account_signal_merchant_delinquency_ready_event import (
        V2SignalsAccountSignalMerchantDelinquencyReadyEvent as V2SignalsAccountSignalMerchantDelinquencyReadyEvent,
        V2SignalsAccountSignalMerchantDelinquencyReadyEventNotification as V2SignalsAccountSignalMerchantDelinquencyReadyEventNotification,
    )
    from stripe.events._v2_signals_account_signal_payment_delinquency_exposure_ready_event import (
        V2SignalsAccountSignalPaymentDelinquencyExposureReadyEvent as V2SignalsAccountSignalPaymentDelinquencyExposureReadyEvent,
        V2SignalsAccountSignalPaymentDelinquencyExposureReadyEventNotification as V2SignalsAccountSignalPaymentDelinquencyExposureReadyEventNotification,
    )
    from stripe.events._v2_signals_payment_retry_evaluation_canceled_event import (
        V2SignalsPaymentRetryEvaluationCanceledEvent as V2SignalsPaymentRetryEvaluationCanceledEvent,
        V2SignalsPaymentRetryEvaluationCanceledEventNotification as V2SignalsPaymentRetryEvaluationCanceledEventNotification,
    )
    from stripe.events._v2_signals_payment_retry_evaluation_completed_event import (
        V2SignalsPaymentRetryEvaluationCompletedEvent as V2SignalsPaymentRetryEvaluationCompletedEvent,
        V2SignalsPaymentRetryEvaluationCompletedEventNotification as V2SignalsPaymentRetryEvaluationCompletedEventNotification,
    )
    from stripe.events._v2_signals_payment_retry_evaluation_created_event import (
        V2SignalsPaymentRetryEvaluationCreatedEvent as V2SignalsPaymentRetryEvaluationCreatedEvent,
        V2SignalsPaymentRetryEvaluationCreatedEventNotification as V2SignalsPaymentRetryEvaluationCreatedEventNotification,
    )
    from stripe.events._v2_signals_payment_retry_evaluation_expired_event import (
        V2SignalsPaymentRetryEvaluationExpiredEvent as V2SignalsPaymentRetryEvaluationExpiredEvent,
        V2SignalsPaymentRetryEvaluationExpiredEventNotification as V2SignalsPaymentRetryEvaluationExpiredEventNotification,
    )
    from stripe.events._v2_signals_payment_retry_evaluation_updated_event import (
        V2SignalsPaymentRetryEvaluationUpdatedEvent as V2SignalsPaymentRetryEvaluationUpdatedEvent,
        V2SignalsPaymentRetryEvaluationUpdatedEventNotification as V2SignalsPaymentRetryEvaluationUpdatedEventNotification,
    )
    from stripe.events._v2_signals_payment_retry_evaluations_retry_recommended_event import (
        V2SignalsPaymentRetryEvaluationsRetryRecommendedEvent as V2SignalsPaymentRetryEvaluationsRetryRecommendedEvent,
        V2SignalsPaymentRetryEvaluationsRetryRecommendedEventNotification as V2SignalsPaymentRetryEvaluationsRetryRecommendedEventNotification,
    )

# name -> (import_target, is_submodule)
_import_map = {
    "ALL_EVENT_NOTIFICATIONS": ("stripe.events._event_classes", False),
    "V1AccountApplicationAuthorizedEvent": (
        "stripe.events._v1_account_application_authorized_event",
        False,
    ),
    "V1AccountApplicationAuthorizedEventNotification": (
        "stripe.events._v1_account_application_authorized_event",
        False,
    ),
    "V1AccountApplicationDeauthorizedEvent": (
        "stripe.events._v1_account_application_deauthorized_event",
        False,
    ),
    "V1AccountApplicationDeauthorizedEventNotification": (
        "stripe.events._v1_account_application_deauthorized_event",
        False,
    ),
    "V1AccountBusinessTypeChangedEvent": (
        "stripe.events._v1_account_business_type_changed_event",
        False,
    ),
    "V1AccountBusinessTypeChangedEventNotification": (
        "stripe.events._v1_account_business_type_changed_event",
        False,
    ),
    "V1AccountDetailsSubmittedEvent": (
        "stripe.events._v1_account_details_submitted_event",
        False,
    ),
    "V1AccountDetailsSubmittedEventNotification": (
        "stripe.events._v1_account_details_submitted_event",
        False,
    ),
    "V1AccountExternalAccountCreatedEvent": (
        "stripe.events._v1_account_external_account_created_event",
        False,
    ),
    "V1AccountExternalAccountCreatedEventNotification": (
        "stripe.events._v1_account_external_account_created_event",
        False,
    ),
    "V1AccountExternalAccountDefaultForCurrencyChangedEvent": (
        "stripe.events._v1_account_external_account_default_for_currency_changed_event",
        False,
    ),
    "V1AccountExternalAccountDefaultForCurrencyChangedEventNotification": (
        "stripe.events._v1_account_external_account_default_for_currency_changed_event",
        False,
    ),
    "V1AccountExternalAccountDeletedEvent": (
        "stripe.events._v1_account_external_account_deleted_event",
        False,
    ),
    "V1AccountExternalAccountDeletedEventNotification": (
        "stripe.events._v1_account_external_account_deleted_event",
        False,
    ),
    "V1AccountExternalAccountErroredEvent": (
        "stripe.events._v1_account_external_account_errored_event",
        False,
    ),
    "V1AccountExternalAccountErroredEventNotification": (
        "stripe.events._v1_account_external_account_errored_event",
        False,
    ),
    "V1AccountExternalAccountPayoutMethodAddedEvent": (
        "stripe.events._v1_account_external_account_payout_method_added_event",
        False,
    ),
    "V1AccountExternalAccountPayoutMethodAddedEventNotification": (
        "stripe.events._v1_account_external_account_payout_method_added_event",
        False,
    ),
    "V1AccountExternalAccountPayoutMethodRemovedEvent": (
        "stripe.events._v1_account_external_account_payout_method_removed_event",
        False,
    ),
    "V1AccountExternalAccountPayoutMethodRemovedEventNotification": (
        "stripe.events._v1_account_external_account_payout_method_removed_event",
        False,
    ),
    "V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent": (
        "stripe.events._v1_account_external_account_tokenized_account_number_deactivated_event",
        False,
    ),
    "V1AccountExternalAccountTokenizedAccountNumberDeactivatedEventNotification": (
        "stripe.events._v1_account_external_account_tokenized_account_number_deactivated_event",
        False,
    ),
    "V1AccountExternalAccountUpdatedEvent": (
        "stripe.events._v1_account_external_account_updated_event",
        False,
    ),
    "V1AccountExternalAccountUpdatedEventNotification": (
        "stripe.events._v1_account_external_account_updated_event",
        False,
    ),
    "V1AccountExternalAccountVerificationFailedEvent": (
        "stripe.events._v1_account_external_account_verification_failed_event",
        False,
    ),
    "V1AccountExternalAccountVerificationFailedEventNotification": (
        "stripe.events._v1_account_external_account_verification_failed_event",
        False,
    ),
    "V1AccountRequirementsChangedEvent": (
        "stripe.events._v1_account_requirements_changed_event",
        False,
    ),
    "V1AccountRequirementsChangedEventNotification": (
        "stripe.events._v1_account_requirements_changed_event",
        False,
    ),
    "V1AccountSignalsIncludingDelinquencyCreatedEvent": (
        "stripe.events._v1_account_signals_including_delinquency_created_event",
        False,
    ),
    "V1AccountSignalsIncludingDelinquencyCreatedEventNotification": (
        "stripe.events._v1_account_signals_including_delinquency_created_event",
        False,
    ),
    "V1AccountTosAcceptanceChangedEvent": (
        "stripe.events._v1_account_tos_acceptance_changed_event",
        False,
    ),
    "V1AccountTosAcceptanceChangedEventNotification": (
        "stripe.events._v1_account_tos_acceptance_changed_event",
        False,
    ),
    "V1AccountUpdatedEvent": (
        "stripe.events._v1_account_updated_event",
        False,
    ),
    "V1AccountUpdatedEventNotification": (
        "stripe.events._v1_account_updated_event",
        False,
    ),
    "V1ApplicationFeeCreatedEvent": (
        "stripe.events._v1_application_fee_created_event",
        False,
    ),
    "V1ApplicationFeeCreatedEventNotification": (
        "stripe.events._v1_application_fee_created_event",
        False,
    ),
    "V1ApplicationFeeRefundUpdatedEvent": (
        "stripe.events._v1_application_fee_refund_updated_event",
        False,
    ),
    "V1ApplicationFeeRefundUpdatedEventNotification": (
        "stripe.events._v1_application_fee_refund_updated_event",
        False,
    ),
    "V1ApplicationFeeRefundedEvent": (
        "stripe.events._v1_application_fee_refunded_event",
        False,
    ),
    "V1ApplicationFeeRefundedEventNotification": (
        "stripe.events._v1_application_fee_refunded_event",
        False,
    ),
    "V1BalanceAvailableEvent": (
        "stripe.events._v1_balance_available_event",
        False,
    ),
    "V1BalanceAvailableEventNotification": (
        "stripe.events._v1_balance_available_event",
        False,
    ),
    "V1BalanceSettingsUpdatedEvent": (
        "stripe.events._v1_balance_settings_updated_event",
        False,
    ),
    "V1BalanceSettingsUpdatedEventNotification": (
        "stripe.events._v1_balance_settings_updated_event",
        False,
    ),
    "V1BillingAlertTriggeredEvent": (
        "stripe.events._v1_billing_alert_triggered_event",
        False,
    ),
    "V1BillingAlertTriggeredEventNotification": (
        "stripe.events._v1_billing_alert_triggered_event",
        False,
    ),
    "V1BillingCreditBalanceTransactionCreatedEvent": (
        "stripe.events._v1_billing_credit_balance_transaction_created_event",
        False,
    ),
    "V1BillingCreditBalanceTransactionCreatedEventNotification": (
        "stripe.events._v1_billing_credit_balance_transaction_created_event",
        False,
    ),
    "V1BillingCreditGrantCreatedEvent": (
        "stripe.events._v1_billing_credit_grant_created_event",
        False,
    ),
    "V1BillingCreditGrantCreatedEventNotification": (
        "stripe.events._v1_billing_credit_grant_created_event",
        False,
    ),
    "V1BillingCreditGrantExpiresAtChangedEvent": (
        "stripe.events._v1_billing_credit_grant_expires_at_changed_event",
        False,
    ),
    "V1BillingCreditGrantExpiresAtChangedEventNotification": (
        "stripe.events._v1_billing_credit_grant_expires_at_changed_event",
        False,
    ),
    "V1BillingCreditGrantUpdatedEvent": (
        "stripe.events._v1_billing_credit_grant_updated_event",
        False,
    ),
    "V1BillingCreditGrantUpdatedEventNotification": (
        "stripe.events._v1_billing_credit_grant_updated_event",
        False,
    ),
    "V1BillingCreditGrantVoidedEvent": (
        "stripe.events._v1_billing_credit_grant_voided_event",
        False,
    ),
    "V1BillingCreditGrantVoidedEventNotification": (
        "stripe.events._v1_billing_credit_grant_voided_event",
        False,
    ),
    "V1BillingMeterCreatedEvent": (
        "stripe.events._v1_billing_meter_created_event",
        False,
    ),
    "V1BillingMeterCreatedEventNotification": (
        "stripe.events._v1_billing_meter_created_event",
        False,
    ),
    "V1BillingMeterDeactivatedEvent": (
        "stripe.events._v1_billing_meter_deactivated_event",
        False,
    ),
    "V1BillingMeterDeactivatedEventNotification": (
        "stripe.events._v1_billing_meter_deactivated_event",
        False,
    ),
    "V1BillingMeterErrorReportTriggeredEvent": (
        "stripe.events._v1_billing_meter_error_report_triggered_event",
        False,
    ),
    "V1BillingMeterErrorReportTriggeredEventNotification": (
        "stripe.events._v1_billing_meter_error_report_triggered_event",
        False,
    ),
    "V1BillingMeterNoMeterFoundEvent": (
        "stripe.events._v1_billing_meter_no_meter_found_event",
        False,
    ),
    "V1BillingMeterNoMeterFoundEventNotification": (
        "stripe.events._v1_billing_meter_no_meter_found_event",
        False,
    ),
    "V1BillingMeterReactivatedEvent": (
        "stripe.events._v1_billing_meter_reactivated_event",
        False,
    ),
    "V1BillingMeterReactivatedEventNotification": (
        "stripe.events._v1_billing_meter_reactivated_event",
        False,
    ),
    "V1BillingMeterUpdatedEvent": (
        "stripe.events._v1_billing_meter_updated_event",
        False,
    ),
    "V1BillingMeterUpdatedEventNotification": (
        "stripe.events._v1_billing_meter_updated_event",
        False,
    ),
    "V1BillingPortalConfigurationCreatedEvent": (
        "stripe.events._v1_billing_portal_configuration_created_event",
        False,
    ),
    "V1BillingPortalConfigurationCreatedEventNotification": (
        "stripe.events._v1_billing_portal_configuration_created_event",
        False,
    ),
    "V1BillingPortalConfigurationDeactivatedEvent": (
        "stripe.events._v1_billing_portal_configuration_deactivated_event",
        False,
    ),
    "V1BillingPortalConfigurationDeactivatedEventNotification": (
        "stripe.events._v1_billing_portal_configuration_deactivated_event",
        False,
    ),
    "V1BillingPortalConfigurationFeaturesChangedEvent": (
        "stripe.events._v1_billing_portal_configuration_features_changed_event",
        False,
    ),
    "V1BillingPortalConfigurationFeaturesChangedEventNotification": (
        "stripe.events._v1_billing_portal_configuration_features_changed_event",
        False,
    ),
    "V1BillingPortalConfigurationReactivatedEvent": (
        "stripe.events._v1_billing_portal_configuration_reactivated_event",
        False,
    ),
    "V1BillingPortalConfigurationReactivatedEventNotification": (
        "stripe.events._v1_billing_portal_configuration_reactivated_event",
        False,
    ),
    "V1BillingPortalConfigurationUpdatedEvent": (
        "stripe.events._v1_billing_portal_configuration_updated_event",
        False,
    ),
    "V1BillingPortalConfigurationUpdatedEventNotification": (
        "stripe.events._v1_billing_portal_configuration_updated_event",
        False,
    ),
    "V1BillingPortalSessionCreatedEvent": (
        "stripe.events._v1_billing_portal_session_created_event",
        False,
    ),
    "V1BillingPortalSessionCreatedEventNotification": (
        "stripe.events._v1_billing_portal_session_created_event",
        False,
    ),
    "V1CapabilityActiveEvent": (
        "stripe.events._v1_capability_active_event",
        False,
    ),
    "V1CapabilityActiveEventNotification": (
        "stripe.events._v1_capability_active_event",
        False,
    ),
    "V1CapabilityInactiveEvent": (
        "stripe.events._v1_capability_inactive_event",
        False,
    ),
    "V1CapabilityInactiveEventNotification": (
        "stripe.events._v1_capability_inactive_event",
        False,
    ),
    "V1CapabilityRequirementsChangedEvent": (
        "stripe.events._v1_capability_requirements_changed_event",
        False,
    ),
    "V1CapabilityRequirementsChangedEventNotification": (
        "stripe.events._v1_capability_requirements_changed_event",
        False,
    ),
    "V1CapabilityUnrequestedEvent": (
        "stripe.events._v1_capability_unrequested_event",
        False,
    ),
    "V1CapabilityUnrequestedEventNotification": (
        "stripe.events._v1_capability_unrequested_event",
        False,
    ),
    "V1CapabilityUpdatedEvent": (
        "stripe.events._v1_capability_updated_event",
        False,
    ),
    "V1CapabilityUpdatedEventNotification": (
        "stripe.events._v1_capability_updated_event",
        False,
    ),
    "V1CashBalanceFundsAvailableEvent": (
        "stripe.events._v1_cash_balance_funds_available_event",
        False,
    ),
    "V1CashBalanceFundsAvailableEventNotification": (
        "stripe.events._v1_cash_balance_funds_available_event",
        False,
    ),
    "V1ChargeBalanceTransactionCreatedEvent": (
        "stripe.events._v1_charge_balance_transaction_created_event",
        False,
    ),
    "V1ChargeBalanceTransactionCreatedEventNotification": (
        "stripe.events._v1_charge_balance_transaction_created_event",
        False,
    ),
    "V1ChargeCapturedEvent": (
        "stripe.events._v1_charge_captured_event",
        False,
    ),
    "V1ChargeCapturedEventNotification": (
        "stripe.events._v1_charge_captured_event",
        False,
    ),
    "V1ChargeDisputeAppealNeedsResponseEvent": (
        "stripe.events._v1_charge_dispute_appeal_needs_response_event",
        False,
    ),
    "V1ChargeDisputeAppealNeedsResponseEventNotification": (
        "stripe.events._v1_charge_dispute_appeal_needs_response_event",
        False,
    ),
    "V1ChargeDisputeAppealUnderReviewEvent": (
        "stripe.events._v1_charge_dispute_appeal_under_review_event",
        False,
    ),
    "V1ChargeDisputeAppealUnderReviewEventNotification": (
        "stripe.events._v1_charge_dispute_appeal_under_review_event",
        False,
    ),
    "V1ChargeDisputeClosedEvent": (
        "stripe.events._v1_charge_dispute_closed_event",
        False,
    ),
    "V1ChargeDisputeClosedEventNotification": (
        "stripe.events._v1_charge_dispute_closed_event",
        False,
    ),
    "V1ChargeDisputeCreatedEvent": (
        "stripe.events._v1_charge_dispute_created_event",
        False,
    ),
    "V1ChargeDisputeCreatedEventNotification": (
        "stripe.events._v1_charge_dispute_created_event",
        False,
    ),
    "V1ChargeDisputeEnhancedEligibilityChangedEvent": (
        "stripe.events._v1_charge_dispute_enhanced_eligibility_changed_event",
        False,
    ),
    "V1ChargeDisputeEnhancedEligibilityChangedEventNotification": (
        "stripe.events._v1_charge_dispute_enhanced_eligibility_changed_event",
        False,
    ),
    "V1ChargeDisputeEvidenceDueByChangedEvent": (
        "stripe.events._v1_charge_dispute_evidence_due_by_changed_event",
        False,
    ),
    "V1ChargeDisputeEvidenceDueByChangedEventNotification": (
        "stripe.events._v1_charge_dispute_evidence_due_by_changed_event",
        False,
    ),
    "V1ChargeDisputeFundsReinstatedEvent": (
        "stripe.events._v1_charge_dispute_funds_reinstated_event",
        False,
    ),
    "V1ChargeDisputeFundsReinstatedEventNotification": (
        "stripe.events._v1_charge_dispute_funds_reinstated_event",
        False,
    ),
    "V1ChargeDisputeFundsWithdrawnEvent": (
        "stripe.events._v1_charge_dispute_funds_withdrawn_event",
        False,
    ),
    "V1ChargeDisputeFundsWithdrawnEventNotification": (
        "stripe.events._v1_charge_dispute_funds_withdrawn_event",
        False,
    ),
    "V1ChargeDisputeLostEvent": (
        "stripe.events._v1_charge_dispute_lost_event",
        False,
    ),
    "V1ChargeDisputeLostEventNotification": (
        "stripe.events._v1_charge_dispute_lost_event",
        False,
    ),
    "V1ChargeDisputeNeedsResponseEvent": (
        "stripe.events._v1_charge_dispute_needs_response_event",
        False,
    ),
    "V1ChargeDisputeNeedsResponseEventNotification": (
        "stripe.events._v1_charge_dispute_needs_response_event",
        False,
    ),
    "V1ChargeDisputePreventedEvent": (
        "stripe.events._v1_charge_dispute_prevented_event",
        False,
    ),
    "V1ChargeDisputePreventedEventNotification": (
        "stripe.events._v1_charge_dispute_prevented_event",
        False,
    ),
    "V1ChargeDisputeSmartDisputesAvailableEvent": (
        "stripe.events._v1_charge_dispute_smart_disputes_available_event",
        False,
    ),
    "V1ChargeDisputeSmartDisputesAvailableEventNotification": (
        "stripe.events._v1_charge_dispute_smart_disputes_available_event",
        False,
    ),
    "V1ChargeDisputeSmartDisputesRequiresEvidenceEvent": (
        "stripe.events._v1_charge_dispute_smart_disputes_requires_evidence_event",
        False,
    ),
    "V1ChargeDisputeSmartDisputesRequiresEvidenceEventNotification": (
        "stripe.events._v1_charge_dispute_smart_disputes_requires_evidence_event",
        False,
    ),
    "V1ChargeDisputeSmartDisputesUnavailableEvent": (
        "stripe.events._v1_charge_dispute_smart_disputes_unavailable_event",
        False,
    ),
    "V1ChargeDisputeSmartDisputesUnavailableEventNotification": (
        "stripe.events._v1_charge_dispute_smart_disputes_unavailable_event",
        False,
    ),
    "V1ChargeDisputeUnderReviewEvent": (
        "stripe.events._v1_charge_dispute_under_review_event",
        False,
    ),
    "V1ChargeDisputeUnderReviewEventNotification": (
        "stripe.events._v1_charge_dispute_under_review_event",
        False,
    ),
    "V1ChargeDisputeUpdatedEvent": (
        "stripe.events._v1_charge_dispute_updated_event",
        False,
    ),
    "V1ChargeDisputeUpdatedEventNotification": (
        "stripe.events._v1_charge_dispute_updated_event",
        False,
    ),
    "V1ChargeDisputeWarningClosedEvent": (
        "stripe.events._v1_charge_dispute_warning_closed_event",
        False,
    ),
    "V1ChargeDisputeWarningClosedEventNotification": (
        "stripe.events._v1_charge_dispute_warning_closed_event",
        False,
    ),
    "V1ChargeDisputeWarningNeedsResponseEvent": (
        "stripe.events._v1_charge_dispute_warning_needs_response_event",
        False,
    ),
    "V1ChargeDisputeWarningNeedsResponseEventNotification": (
        "stripe.events._v1_charge_dispute_warning_needs_response_event",
        False,
    ),
    "V1ChargeDisputeWarningUnderReviewEvent": (
        "stripe.events._v1_charge_dispute_warning_under_review_event",
        False,
    ),
    "V1ChargeDisputeWarningUnderReviewEventNotification": (
        "stripe.events._v1_charge_dispute_warning_under_review_event",
        False,
    ),
    "V1ChargeDisputeWonEvent": (
        "stripe.events._v1_charge_dispute_won_event",
        False,
    ),
    "V1ChargeDisputeWonEventNotification": (
        "stripe.events._v1_charge_dispute_won_event",
        False,
    ),
    "V1ChargeDisputedEvent": (
        "stripe.events._v1_charge_disputed_event",
        False,
    ),
    "V1ChargeDisputedEventNotification": (
        "stripe.events._v1_charge_disputed_event",
        False,
    ),
    "V1ChargeExpiredEvent": ("stripe.events._v1_charge_expired_event", False),
    "V1ChargeExpiredEventNotification": (
        "stripe.events._v1_charge_expired_event",
        False,
    ),
    "V1ChargeFailedEvent": ("stripe.events._v1_charge_failed_event", False),
    "V1ChargeFailedEventNotification": (
        "stripe.events._v1_charge_failed_event",
        False,
    ),
    "V1ChargeFraudDetailsUpdatedEvent": (
        "stripe.events._v1_charge_fraud_details_updated_event",
        False,
    ),
    "V1ChargeFraudDetailsUpdatedEventNotification": (
        "stripe.events._v1_charge_fraud_details_updated_event",
        False,
    ),
    "V1ChargePendingEvent": ("stripe.events._v1_charge_pending_event", False),
    "V1ChargePendingEventNotification": (
        "stripe.events._v1_charge_pending_event",
        False,
    ),
    "V1ChargeReauthorizationFailedEvent": (
        "stripe.events._v1_charge_reauthorization_failed_event",
        False,
    ),
    "V1ChargeReauthorizationFailedEventNotification": (
        "stripe.events._v1_charge_reauthorization_failed_event",
        False,
    ),
    "V1ChargeReauthorizationSucceededEvent": (
        "stripe.events._v1_charge_reauthorization_succeeded_event",
        False,
    ),
    "V1ChargeReauthorizationSucceededEventNotification": (
        "stripe.events._v1_charge_reauthorization_succeeded_event",
        False,
    ),
    "V1ChargeRefundUpdatedEvent": (
        "stripe.events._v1_charge_refund_updated_event",
        False,
    ),
    "V1ChargeRefundUpdatedEventNotification": (
        "stripe.events._v1_charge_refund_updated_event",
        False,
    ),
    "V1ChargeRefundedEvent": (
        "stripe.events._v1_charge_refunded_event",
        False,
    ),
    "V1ChargeRefundedEventNotification": (
        "stripe.events._v1_charge_refunded_event",
        False,
    ),
    "V1ChargeSucceededEvent": (
        "stripe.events._v1_charge_succeeded_event",
        False,
    ),
    "V1ChargeSucceededEventNotification": (
        "stripe.events._v1_charge_succeeded_event",
        False,
    ),
    "V1ChargeUpdatedEvent": ("stripe.events._v1_charge_updated_event", False),
    "V1ChargeUpdatedEventNotification": (
        "stripe.events._v1_charge_updated_event",
        False,
    ),
    "V1CheckoutSessionAsyncPaymentFailedEvent": (
        "stripe.events._v1_checkout_session_async_payment_failed_event",
        False,
    ),
    "V1CheckoutSessionAsyncPaymentFailedEventNotification": (
        "stripe.events._v1_checkout_session_async_payment_failed_event",
        False,
    ),
    "V1CheckoutSessionAsyncPaymentSucceededEvent": (
        "stripe.events._v1_checkout_session_async_payment_succeeded_event",
        False,
    ),
    "V1CheckoutSessionAsyncPaymentSucceededEventNotification": (
        "stripe.events._v1_checkout_session_async_payment_succeeded_event",
        False,
    ),
    "V1CheckoutSessionCompletedEvent": (
        "stripe.events._v1_checkout_session_completed_event",
        False,
    ),
    "V1CheckoutSessionCompletedEventNotification": (
        "stripe.events._v1_checkout_session_completed_event",
        False,
    ),
    "V1CheckoutSessionCreatedEvent": (
        "stripe.events._v1_checkout_session_created_event",
        False,
    ),
    "V1CheckoutSessionCreatedEventNotification": (
        "stripe.events._v1_checkout_session_created_event",
        False,
    ),
    "V1CheckoutSessionExpiredEvent": (
        "stripe.events._v1_checkout_session_expired_event",
        False,
    ),
    "V1CheckoutSessionExpiredEventNotification": (
        "stripe.events._v1_checkout_session_expired_event",
        False,
    ),
    "V1ClimateOrderCanceledEvent": (
        "stripe.events._v1_climate_order_canceled_event",
        False,
    ),
    "V1ClimateOrderCanceledEventNotification": (
        "stripe.events._v1_climate_order_canceled_event",
        False,
    ),
    "V1ClimateOrderCreatedEvent": (
        "stripe.events._v1_climate_order_created_event",
        False,
    ),
    "V1ClimateOrderCreatedEventNotification": (
        "stripe.events._v1_climate_order_created_event",
        False,
    ),
    "V1ClimateOrderDelayedEvent": (
        "stripe.events._v1_climate_order_delayed_event",
        False,
    ),
    "V1ClimateOrderDelayedEventNotification": (
        "stripe.events._v1_climate_order_delayed_event",
        False,
    ),
    "V1ClimateOrderDeliveredEvent": (
        "stripe.events._v1_climate_order_delivered_event",
        False,
    ),
    "V1ClimateOrderDeliveredEventNotification": (
        "stripe.events._v1_climate_order_delivered_event",
        False,
    ),
    "V1ClimateOrderProductSubstitutedEvent": (
        "stripe.events._v1_climate_order_product_substituted_event",
        False,
    ),
    "V1ClimateOrderProductSubstitutedEventNotification": (
        "stripe.events._v1_climate_order_product_substituted_event",
        False,
    ),
    "V1ClimateProductCreatedEvent": (
        "stripe.events._v1_climate_product_created_event",
        False,
    ),
    "V1ClimateProductCreatedEventNotification": (
        "stripe.events._v1_climate_product_created_event",
        False,
    ),
    "V1ClimateProductPricingUpdatedEvent": (
        "stripe.events._v1_climate_product_pricing_updated_event",
        False,
    ),
    "V1ClimateProductPricingUpdatedEventNotification": (
        "stripe.events._v1_climate_product_pricing_updated_event",
        False,
    ),
    "V1CouponCreatedEvent": ("stripe.events._v1_coupon_created_event", False),
    "V1CouponCreatedEventNotification": (
        "stripe.events._v1_coupon_created_event",
        False,
    ),
    "V1CouponDeletedEvent": ("stripe.events._v1_coupon_deleted_event", False),
    "V1CouponDeletedEventNotification": (
        "stripe.events._v1_coupon_deleted_event",
        False,
    ),
    "V1CouponUpdatedEvent": ("stripe.events._v1_coupon_updated_event", False),
    "V1CouponUpdatedEventNotification": (
        "stripe.events._v1_coupon_updated_event",
        False,
    ),
    "V1CreditNoteCreatedEvent": (
        "stripe.events._v1_credit_note_created_event",
        False,
    ),
    "V1CreditNoteCreatedEventNotification": (
        "stripe.events._v1_credit_note_created_event",
        False,
    ),
    "V1CreditNoteUpdatedEvent": (
        "stripe.events._v1_credit_note_updated_event",
        False,
    ),
    "V1CreditNoteUpdatedEventNotification": (
        "stripe.events._v1_credit_note_updated_event",
        False,
    ),
    "V1CreditNoteVoidedEvent": (
        "stripe.events._v1_credit_note_voided_event",
        False,
    ),
    "V1CreditNoteVoidedEventNotification": (
        "stripe.events._v1_credit_note_voided_event",
        False,
    ),
    "V1CustomerAddressChangedEvent": (
        "stripe.events._v1_customer_address_changed_event",
        False,
    ),
    "V1CustomerAddressChangedEventNotification": (
        "stripe.events._v1_customer_address_changed_event",
        False,
    ),
    "V1CustomerCashBalanceTransactionCreatedEvent": (
        "stripe.events._v1_customer_cash_balance_transaction_created_event",
        False,
    ),
    "V1CustomerCashBalanceTransactionCreatedEventNotification": (
        "stripe.events._v1_customer_cash_balance_transaction_created_event",
        False,
    ),
    "V1CustomerCreatedEvent": (
        "stripe.events._v1_customer_created_event",
        False,
    ),
    "V1CustomerCreatedEventNotification": (
        "stripe.events._v1_customer_created_event",
        False,
    ),
    "V1CustomerDefaultSourceChangedEvent": (
        "stripe.events._v1_customer_default_source_changed_event",
        False,
    ),
    "V1CustomerDefaultSourceChangedEventNotification": (
        "stripe.events._v1_customer_default_source_changed_event",
        False,
    ),
    "V1CustomerDeletedEvent": (
        "stripe.events._v1_customer_deleted_event",
        False,
    ),
    "V1CustomerDeletedEventNotification": (
        "stripe.events._v1_customer_deleted_event",
        False,
    ),
    "V1CustomerDelinquentEvent": (
        "stripe.events._v1_customer_delinquent_event",
        False,
    ),
    "V1CustomerDelinquentEventNotification": (
        "stripe.events._v1_customer_delinquent_event",
        False,
    ),
    "V1CustomerDiscountSourceChangedEvent": (
        "stripe.events._v1_customer_discount_source_changed_event",
        False,
    ),
    "V1CustomerDiscountSourceChangedEventNotification": (
        "stripe.events._v1_customer_discount_source_changed_event",
        False,
    ),
    "V1CustomerInvoiceSettingsChangedEvent": (
        "stripe.events._v1_customer_invoice_settings_changed_event",
        False,
    ),
    "V1CustomerInvoiceSettingsChangedEventNotification": (
        "stripe.events._v1_customer_invoice_settings_changed_event",
        False,
    ),
    "V1CustomerNoLongerDelinquentEvent": (
        "stripe.events._v1_customer_no_longer_delinquent_event",
        False,
    ),
    "V1CustomerNoLongerDelinquentEventNotification": (
        "stripe.events._v1_customer_no_longer_delinquent_event",
        False,
    ),
    "V1CustomerNoLongerTaxExemptEvent": (
        "stripe.events._v1_customer_no_longer_tax_exempt_event",
        False,
    ),
    "V1CustomerNoLongerTaxExemptEventNotification": (
        "stripe.events._v1_customer_no_longer_tax_exempt_event",
        False,
    ),
    "V1CustomerSourceErroredEvent": (
        "stripe.events._v1_customer_source_errored_event",
        False,
    ),
    "V1CustomerSourceErroredEventNotification": (
        "stripe.events._v1_customer_source_errored_event",
        False,
    ),
    "V1CustomerSourceExpirationChangedEvent": (
        "stripe.events._v1_customer_source_expiration_changed_event",
        False,
    ),
    "V1CustomerSourceExpirationChangedEventNotification": (
        "stripe.events._v1_customer_source_expiration_changed_event",
        False,
    ),
    "V1CustomerSourceTokenizedAccountNumberDeactivatedEvent": (
        "stripe.events._v1_customer_source_tokenized_account_number_deactivated_event",
        False,
    ),
    "V1CustomerSourceTokenizedAccountNumberDeactivatedEventNotification": (
        "stripe.events._v1_customer_source_tokenized_account_number_deactivated_event",
        False,
    ),
    "V1CustomerSourceValidatedEvent": (
        "stripe.events._v1_customer_source_validated_event",
        False,
    ),
    "V1CustomerSourceValidatedEventNotification": (
        "stripe.events._v1_customer_source_validated_event",
        False,
    ),
    "V1CustomerSourceVerificationFailedEvent": (
        "stripe.events._v1_customer_source_verification_failed_event",
        False,
    ),
    "V1CustomerSourceVerificationFailedEventNotification": (
        "stripe.events._v1_customer_source_verification_failed_event",
        False,
    ),
    "V1CustomerSourceVerifiedEvent": (
        "stripe.events._v1_customer_source_verified_event",
        False,
    ),
    "V1CustomerSourceVerifiedEventNotification": (
        "stripe.events._v1_customer_source_verified_event",
        False,
    ),
    "V1CustomerSubscriptionActiveEvent": (
        "stripe.events._v1_customer_subscription_active_event",
        False,
    ),
    "V1CustomerSubscriptionActiveEventNotification": (
        "stripe.events._v1_customer_subscription_active_event",
        False,
    ),
    "V1CustomerSubscriptionCancelAtChangedEvent": (
        "stripe.events._v1_customer_subscription_cancel_at_changed_event",
        False,
    ),
    "V1CustomerSubscriptionCancelAtChangedEventNotification": (
        "stripe.events._v1_customer_subscription_cancel_at_changed_event",
        False,
    ),
    "V1CustomerSubscriptionCreatedEvent": (
        "stripe.events._v1_customer_subscription_created_event",
        False,
    ),
    "V1CustomerSubscriptionCreatedEventNotification": (
        "stripe.events._v1_customer_subscription_created_event",
        False,
    ),
    "V1CustomerSubscriptionDefaultPaymentMethodChangedEvent": (
        "stripe.events._v1_customer_subscription_default_payment_method_changed_event",
        False,
    ),
    "V1CustomerSubscriptionDefaultPaymentMethodChangedEventNotification": (
        "stripe.events._v1_customer_subscription_default_payment_method_changed_event",
        False,
    ),
    "V1CustomerSubscriptionDeletedEvent": (
        "stripe.events._v1_customer_subscription_deleted_event",
        False,
    ),
    "V1CustomerSubscriptionDeletedEventNotification": (
        "stripe.events._v1_customer_subscription_deleted_event",
        False,
    ),
    "V1CustomerSubscriptionIncompleteEvent": (
        "stripe.events._v1_customer_subscription_incomplete_event",
        False,
    ),
    "V1CustomerSubscriptionIncompleteEventNotification": (
        "stripe.events._v1_customer_subscription_incomplete_event",
        False,
    ),
    "V1CustomerSubscriptionIncompleteExpiredEvent": (
        "stripe.events._v1_customer_subscription_incomplete_expired_event",
        False,
    ),
    "V1CustomerSubscriptionIncompleteExpiredEventNotification": (
        "stripe.events._v1_customer_subscription_incomplete_expired_event",
        False,
    ),
    "V1CustomerSubscriptionItemAddedEvent": (
        "stripe.events._v1_customer_subscription_item_added_event",
        False,
    ),
    "V1CustomerSubscriptionItemAddedEventNotification": (
        "stripe.events._v1_customer_subscription_item_added_event",
        False,
    ),
    "V1CustomerSubscriptionItemPriceChangedEvent": (
        "stripe.events._v1_customer_subscription_item_price_changed_event",
        False,
    ),
    "V1CustomerSubscriptionItemPriceChangedEventNotification": (
        "stripe.events._v1_customer_subscription_item_price_changed_event",
        False,
    ),
    "V1CustomerSubscriptionItemQuantityChangedEvent": (
        "stripe.events._v1_customer_subscription_item_quantity_changed_event",
        False,
    ),
    "V1CustomerSubscriptionItemQuantityChangedEventNotification": (
        "stripe.events._v1_customer_subscription_item_quantity_changed_event",
        False,
    ),
    "V1CustomerSubscriptionItemRemovedEvent": (
        "stripe.events._v1_customer_subscription_item_removed_event",
        False,
    ),
    "V1CustomerSubscriptionItemRemovedEventNotification": (
        "stripe.events._v1_customer_subscription_item_removed_event",
        False,
    ),
    "V1CustomerSubscriptionItemTaxRatesChangedEvent": (
        "stripe.events._v1_customer_subscription_item_tax_rates_changed_event",
        False,
    ),
    "V1CustomerSubscriptionItemTaxRatesChangedEventNotification": (
        "stripe.events._v1_customer_subscription_item_tax_rates_changed_event",
        False,
    ),
    "V1CustomerSubscriptionPastDueEvent": (
        "stripe.events._v1_customer_subscription_past_due_event",
        False,
    ),
    "V1CustomerSubscriptionPastDueEventNotification": (
        "stripe.events._v1_customer_subscription_past_due_event",
        False,
    ),
    "V1CustomerSubscriptionPausedEvent": (
        "stripe.events._v1_customer_subscription_paused_event",
        False,
    ),
    "V1CustomerSubscriptionPausedEventNotification": (
        "stripe.events._v1_customer_subscription_paused_event",
        False,
    ),
    "V1CustomerSubscriptionPendingUpdateAppliedEvent": (
        "stripe.events._v1_customer_subscription_pending_update_applied_event",
        False,
    ),
    "V1CustomerSubscriptionPendingUpdateAppliedEventNotification": (
        "stripe.events._v1_customer_subscription_pending_update_applied_event",
        False,
    ),
    "V1CustomerSubscriptionPendingUpdateExpiredEvent": (
        "stripe.events._v1_customer_subscription_pending_update_expired_event",
        False,
    ),
    "V1CustomerSubscriptionPendingUpdateExpiredEventNotification": (
        "stripe.events._v1_customer_subscription_pending_update_expired_event",
        False,
    ),
    "V1CustomerSubscriptionResumedEvent": (
        "stripe.events._v1_customer_subscription_resumed_event",
        False,
    ),
    "V1CustomerSubscriptionResumedEventNotification": (
        "stripe.events._v1_customer_subscription_resumed_event",
        False,
    ),
    "V1CustomerSubscriptionTrialEndChangedEvent": (
        "stripe.events._v1_customer_subscription_trial_end_changed_event",
        False,
    ),
    "V1CustomerSubscriptionTrialEndChangedEventNotification": (
        "stripe.events._v1_customer_subscription_trial_end_changed_event",
        False,
    ),
    "V1CustomerSubscriptionTrialWillEndEvent": (
        "stripe.events._v1_customer_subscription_trial_will_end_event",
        False,
    ),
    "V1CustomerSubscriptionTrialWillEndEventNotification": (
        "stripe.events._v1_customer_subscription_trial_will_end_event",
        False,
    ),
    "V1CustomerSubscriptionTrialingEvent": (
        "stripe.events._v1_customer_subscription_trialing_event",
        False,
    ),
    "V1CustomerSubscriptionTrialingEventNotification": (
        "stripe.events._v1_customer_subscription_trialing_event",
        False,
    ),
    "V1CustomerSubscriptionUnpaidEvent": (
        "stripe.events._v1_customer_subscription_unpaid_event",
        False,
    ),
    "V1CustomerSubscriptionUnpaidEventNotification": (
        "stripe.events._v1_customer_subscription_unpaid_event",
        False,
    ),
    "V1CustomerSubscriptionUpdatedEvent": (
        "stripe.events._v1_customer_subscription_updated_event",
        False,
    ),
    "V1CustomerSubscriptionUpdatedEventNotification": (
        "stripe.events._v1_customer_subscription_updated_event",
        False,
    ),
    "V1CustomerTaxExemptEvent": (
        "stripe.events._v1_customer_tax_exempt_event",
        False,
    ),
    "V1CustomerTaxExemptEventNotification": (
        "stripe.events._v1_customer_tax_exempt_event",
        False,
    ),
    "V1CustomerTaxExemptReverseEvent": (
        "stripe.events._v1_customer_tax_exempt_reverse_event",
        False,
    ),
    "V1CustomerTaxExemptReverseEventNotification": (
        "stripe.events._v1_customer_tax_exempt_reverse_event",
        False,
    ),
    "V1CustomerTaxIdCreatedEvent": (
        "stripe.events._v1_customer_tax_id_created_event",
        False,
    ),
    "V1CustomerTaxIdCreatedEventNotification": (
        "stripe.events._v1_customer_tax_id_created_event",
        False,
    ),
    "V1CustomerTaxIdDeletedEvent": (
        "stripe.events._v1_customer_tax_id_deleted_event",
        False,
    ),
    "V1CustomerTaxIdDeletedEventNotification": (
        "stripe.events._v1_customer_tax_id_deleted_event",
        False,
    ),
    "V1CustomerTaxIdUnavailableEvent": (
        "stripe.events._v1_customer_tax_id_unavailable_event",
        False,
    ),
    "V1CustomerTaxIdUnavailableEventNotification": (
        "stripe.events._v1_customer_tax_id_unavailable_event",
        False,
    ),
    "V1CustomerTaxIdUnverifiedEvent": (
        "stripe.events._v1_customer_tax_id_unverified_event",
        False,
    ),
    "V1CustomerTaxIdUnverifiedEventNotification": (
        "stripe.events._v1_customer_tax_id_unverified_event",
        False,
    ),
    "V1CustomerTaxIdUpdatedEvent": (
        "stripe.events._v1_customer_tax_id_updated_event",
        False,
    ),
    "V1CustomerTaxIdUpdatedEventNotification": (
        "stripe.events._v1_customer_tax_id_updated_event",
        False,
    ),
    "V1CustomerTaxIdVerifiedEvent": (
        "stripe.events._v1_customer_tax_id_verified_event",
        False,
    ),
    "V1CustomerTaxIdVerifiedEventNotification": (
        "stripe.events._v1_customer_tax_id_verified_event",
        False,
    ),
    "V1CustomerUpdatedEvent": (
        "stripe.events._v1_customer_updated_event",
        False,
    ),
    "V1CustomerUpdatedEventNotification": (
        "stripe.events._v1_customer_updated_event",
        False,
    ),
    "V1EntitlementsActiveEntitlementSummaryEntitlementAddedEvent": (
        "stripe.events._v1_entitlements_active_entitlement_summary_entitlement_added_event",
        False,
    ),
    "V1EntitlementsActiveEntitlementSummaryEntitlementAddedEventNotification": (
        "stripe.events._v1_entitlements_active_entitlement_summary_entitlement_added_event",
        False,
    ),
    "V1EntitlementsActiveEntitlementSummaryEntitlementRemovedEvent": (
        "stripe.events._v1_entitlements_active_entitlement_summary_entitlement_removed_event",
        False,
    ),
    "V1EntitlementsActiveEntitlementSummaryEntitlementRemovedEventNotification": (
        "stripe.events._v1_entitlements_active_entitlement_summary_entitlement_removed_event",
        False,
    ),
    "V1EntitlementsActiveEntitlementSummaryUpdatedEvent": (
        "stripe.events._v1_entitlements_active_entitlement_summary_updated_event",
        False,
    ),
    "V1EntitlementsActiveEntitlementSummaryUpdatedEventNotification": (
        "stripe.events._v1_entitlements_active_entitlement_summary_updated_event",
        False,
    ),
    "V1FileCreatedEvent": ("stripe.events._v1_file_created_event", False),
    "V1FileCreatedEventNotification": (
        "stripe.events._v1_file_created_event",
        False,
    ),
    "V1FinancialConnectionsAccountAccountNumbersUpdatedEvent": (
        "stripe.events._v1_financial_connections_account_account_numbers_updated_event",
        False,
    ),
    "V1FinancialConnectionsAccountAccountNumbersUpdatedEventNotification": (
        "stripe.events._v1_financial_connections_account_account_numbers_updated_event",
        False,
    ),
    "V1FinancialConnectionsAccountBalanceRefreshFailedEvent": (
        "stripe.events._v1_financial_connections_account_balance_refresh_failed_event",
        False,
    ),
    "V1FinancialConnectionsAccountBalanceRefreshFailedEventNotification": (
        "stripe.events._v1_financial_connections_account_balance_refresh_failed_event",
        False,
    ),
    "V1FinancialConnectionsAccountBalanceRefreshSucceededEvent": (
        "stripe.events._v1_financial_connections_account_balance_refresh_succeeded_event",
        False,
    ),
    "V1FinancialConnectionsAccountBalanceRefreshSucceededEventNotification": (
        "stripe.events._v1_financial_connections_account_balance_refresh_succeeded_event",
        False,
    ),
    "V1FinancialConnectionsAccountCreatedEvent": (
        "stripe.events._v1_financial_connections_account_created_event",
        False,
    ),
    "V1FinancialConnectionsAccountCreatedEventNotification": (
        "stripe.events._v1_financial_connections_account_created_event",
        False,
    ),
    "V1FinancialConnectionsAccountDeactivatedEvent": (
        "stripe.events._v1_financial_connections_account_deactivated_event",
        False,
    ),
    "V1FinancialConnectionsAccountDeactivatedEventNotification": (
        "stripe.events._v1_financial_connections_account_deactivated_event",
        False,
    ),
    "V1FinancialConnectionsAccountDisconnectedEvent": (
        "stripe.events._v1_financial_connections_account_disconnected_event",
        False,
    ),
    "V1FinancialConnectionsAccountDisconnectedEventNotification": (
        "stripe.events._v1_financial_connections_account_disconnected_event",
        False,
    ),
    "V1FinancialConnectionsAccountExpectedDeactivationDateUpdatedEvent": (
        "stripe.events._v1_financial_connections_account_expected_deactivation_date_updated_event",
        False,
    ),
    "V1FinancialConnectionsAccountExpectedDeactivationDateUpdatedEventNotification": (
        "stripe.events._v1_financial_connections_account_expected_deactivation_date_updated_event",
        False,
    ),
    "V1FinancialConnectionsAccountInferredBalancesRefreshFailedEvent": (
        "stripe.events._v1_financial_connections_account_inferred_balances_refresh_failed_event",
        False,
    ),
    "V1FinancialConnectionsAccountInferredBalancesRefreshFailedEventNotification": (
        "stripe.events._v1_financial_connections_account_inferred_balances_refresh_failed_event",
        False,
    ),
    "V1FinancialConnectionsAccountInferredBalancesRefreshSucceededEvent": (
        "stripe.events._v1_financial_connections_account_inferred_balances_refresh_succeeded_event",
        False,
    ),
    "V1FinancialConnectionsAccountInferredBalancesRefreshSucceededEventNotification": (
        "stripe.events._v1_financial_connections_account_inferred_balances_refresh_succeeded_event",
        False,
    ),
    "V1FinancialConnectionsAccountOwnershipRefreshFailedEvent": (
        "stripe.events._v1_financial_connections_account_ownership_refresh_failed_event",
        False,
    ),
    "V1FinancialConnectionsAccountOwnershipRefreshFailedEventNotification": (
        "stripe.events._v1_financial_connections_account_ownership_refresh_failed_event",
        False,
    ),
    "V1FinancialConnectionsAccountOwnershipRefreshSucceededEvent": (
        "stripe.events._v1_financial_connections_account_ownership_refresh_succeeded_event",
        False,
    ),
    "V1FinancialConnectionsAccountOwnershipRefreshSucceededEventNotification": (
        "stripe.events._v1_financial_connections_account_ownership_refresh_succeeded_event",
        False,
    ),
    "V1FinancialConnectionsAccountReactivatedEvent": (
        "stripe.events._v1_financial_connections_account_reactivated_event",
        False,
    ),
    "V1FinancialConnectionsAccountReactivatedEventNotification": (
        "stripe.events._v1_financial_connections_account_reactivated_event",
        False,
    ),
    "V1FinancialConnectionsAccountRefreshedBalanceEvent": (
        "stripe.events._v1_financial_connections_account_refreshed_balance_event",
        False,
    ),
    "V1FinancialConnectionsAccountRefreshedBalanceEventNotification": (
        "stripe.events._v1_financial_connections_account_refreshed_balance_event",
        False,
    ),
    "V1FinancialConnectionsAccountRefreshedOwnershipEvent": (
        "stripe.events._v1_financial_connections_account_refreshed_ownership_event",
        False,
    ),
    "V1FinancialConnectionsAccountRefreshedOwnershipEventNotification": (
        "stripe.events._v1_financial_connections_account_refreshed_ownership_event",
        False,
    ),
    "V1FinancialConnectionsAccountRefreshedTransactionsEvent": (
        "stripe.events._v1_financial_connections_account_refreshed_transactions_event",
        False,
    ),
    "V1FinancialConnectionsAccountRefreshedTransactionsEventNotification": (
        "stripe.events._v1_financial_connections_account_refreshed_transactions_event",
        False,
    ),
    "V1FinancialConnectionsAccountRiskIntelligenceRefreshFailedEvent": (
        "stripe.events._v1_financial_connections_account_risk_intelligence_refresh_failed_event",
        False,
    ),
    "V1FinancialConnectionsAccountRiskIntelligenceRefreshFailedEventNotification": (
        "stripe.events._v1_financial_connections_account_risk_intelligence_refresh_failed_event",
        False,
    ),
    "V1FinancialConnectionsAccountRiskIntelligenceRefreshSucceededEvent": (
        "stripe.events._v1_financial_connections_account_risk_intelligence_refresh_succeeded_event",
        False,
    ),
    "V1FinancialConnectionsAccountRiskIntelligenceRefreshSucceededEventNotification": (
        "stripe.events._v1_financial_connections_account_risk_intelligence_refresh_succeeded_event",
        False,
    ),
    "V1FinancialConnectionsAccountSupportedPaymentMethodTypesUpdatedEvent": (
        "stripe.events._v1_financial_connections_account_supported_payment_method_types_updated_event",
        False,
    ),
    "V1FinancialConnectionsAccountSupportedPaymentMethodTypesUpdatedEventNotification": (
        "stripe.events._v1_financial_connections_account_supported_payment_method_types_updated_event",
        False,
    ),
    "V1FinancialConnectionsAccountTransactionsRefreshFailedEvent": (
        "stripe.events._v1_financial_connections_account_transactions_refresh_failed_event",
        False,
    ),
    "V1FinancialConnectionsAccountTransactionsRefreshFailedEventNotification": (
        "stripe.events._v1_financial_connections_account_transactions_refresh_failed_event",
        False,
    ),
    "V1FinancialConnectionsAccountTransactionsRefreshSucceededEvent": (
        "stripe.events._v1_financial_connections_account_transactions_refresh_succeeded_event",
        False,
    ),
    "V1FinancialConnectionsAccountTransactionsRefreshSucceededEventNotification": (
        "stripe.events._v1_financial_connections_account_transactions_refresh_succeeded_event",
        False,
    ),
    "V1FinancialConnectionsAccountUpcomingAccountNumberExpiryEvent": (
        "stripe.events._v1_financial_connections_account_upcoming_account_number_expiry_event",
        False,
    ),
    "V1FinancialConnectionsAccountUpcomingAccountNumberExpiryEventNotification": (
        "stripe.events._v1_financial_connections_account_upcoming_account_number_expiry_event",
        False,
    ),
    "V1FinancialConnectionsAccountUpcomingDeactivationEvent": (
        "stripe.events._v1_financial_connections_account_upcoming_deactivation_event",
        False,
    ),
    "V1FinancialConnectionsAccountUpcomingDeactivationEventNotification": (
        "stripe.events._v1_financial_connections_account_upcoming_deactivation_event",
        False,
    ),
    "V1IdentityVerificationSessionCanceledEvent": (
        "stripe.events._v1_identity_verification_session_canceled_event",
        False,
    ),
    "V1IdentityVerificationSessionCanceledEventNotification": (
        "stripe.events._v1_identity_verification_session_canceled_event",
        False,
    ),
    "V1IdentityVerificationSessionCreatedEvent": (
        "stripe.events._v1_identity_verification_session_created_event",
        False,
    ),
    "V1IdentityVerificationSessionCreatedEventNotification": (
        "stripe.events._v1_identity_verification_session_created_event",
        False,
    ),
    "V1IdentityVerificationSessionProcessingEvent": (
        "stripe.events._v1_identity_verification_session_processing_event",
        False,
    ),
    "V1IdentityVerificationSessionProcessingEventNotification": (
        "stripe.events._v1_identity_verification_session_processing_event",
        False,
    ),
    "V1IdentityVerificationSessionRedactedEvent": (
        "stripe.events._v1_identity_verification_session_redacted_event",
        False,
    ),
    "V1IdentityVerificationSessionRedactedEventNotification": (
        "stripe.events._v1_identity_verification_session_redacted_event",
        False,
    ),
    "V1IdentityVerificationSessionRequiresInputEvent": (
        "stripe.events._v1_identity_verification_session_requires_input_event",
        False,
    ),
    "V1IdentityVerificationSessionRequiresInputEventNotification": (
        "stripe.events._v1_identity_verification_session_requires_input_event",
        False,
    ),
    "V1IdentityVerificationSessionVerifiedEvent": (
        "stripe.events._v1_identity_verification_session_verified_event",
        False,
    ),
    "V1IdentityVerificationSessionVerifiedEventNotification": (
        "stripe.events._v1_identity_verification_session_verified_event",
        False,
    ),
    "V1InvoiceCreatedEvent": (
        "stripe.events._v1_invoice_created_event",
        False,
    ),
    "V1InvoiceCreatedEventNotification": (
        "stripe.events._v1_invoice_created_event",
        False,
    ),
    "V1InvoiceDeletedEvent": (
        "stripe.events._v1_invoice_deleted_event",
        False,
    ),
    "V1InvoiceDeletedEventNotification": (
        "stripe.events._v1_invoice_deleted_event",
        False,
    ),
    "V1InvoiceDiscountAddedEvent": (
        "stripe.events._v1_invoice_discount_added_event",
        False,
    ),
    "V1InvoiceDiscountAddedEventNotification": (
        "stripe.events._v1_invoice_discount_added_event",
        False,
    ),
    "V1InvoiceDiscountRemovedEvent": (
        "stripe.events._v1_invoice_discount_removed_event",
        False,
    ),
    "V1InvoiceDiscountRemovedEventNotification": (
        "stripe.events._v1_invoice_discount_removed_event",
        False,
    ),
    "V1InvoiceFinalizationFailedEvent": (
        "stripe.events._v1_invoice_finalization_failed_event",
        False,
    ),
    "V1InvoiceFinalizationFailedEventNotification": (
        "stripe.events._v1_invoice_finalization_failed_event",
        False,
    ),
    "V1InvoiceFinalizedEvent": (
        "stripe.events._v1_invoice_finalized_event",
        False,
    ),
    "V1InvoiceFinalizedEventNotification": (
        "stripe.events._v1_invoice_finalized_event",
        False,
    ),
    "V1InvoiceLineItemAddedEvent": (
        "stripe.events._v1_invoice_line_item_added_event",
        False,
    ),
    "V1InvoiceLineItemAddedEventNotification": (
        "stripe.events._v1_invoice_line_item_added_event",
        False,
    ),
    "V1InvoiceLineItemPricingChangedEvent": (
        "stripe.events._v1_invoice_line_item_pricing_changed_event",
        False,
    ),
    "V1InvoiceLineItemPricingChangedEventNotification": (
        "stripe.events._v1_invoice_line_item_pricing_changed_event",
        False,
    ),
    "V1InvoiceLineItemQuantityChangedEvent": (
        "stripe.events._v1_invoice_line_item_quantity_changed_event",
        False,
    ),
    "V1InvoiceLineItemQuantityChangedEventNotification": (
        "stripe.events._v1_invoice_line_item_quantity_changed_event",
        False,
    ),
    "V1InvoiceLineItemRemovedEvent": (
        "stripe.events._v1_invoice_line_item_removed_event",
        False,
    ),
    "V1InvoiceLineItemRemovedEventNotification": (
        "stripe.events._v1_invoice_line_item_removed_event",
        False,
    ),
    "V1InvoiceMarkedUncollectibleEvent": (
        "stripe.events._v1_invoice_marked_uncollectible_event",
        False,
    ),
    "V1InvoiceMarkedUncollectibleEventNotification": (
        "stripe.events._v1_invoice_marked_uncollectible_event",
        False,
    ),
    "V1InvoiceOverdueEvent": (
        "stripe.events._v1_invoice_overdue_event",
        False,
    ),
    "V1InvoiceOverdueEventNotification": (
        "stripe.events._v1_invoice_overdue_event",
        False,
    ),
    "V1InvoiceOverpaidEvent": (
        "stripe.events._v1_invoice_overpaid_event",
        False,
    ),
    "V1InvoiceOverpaidEventNotification": (
        "stripe.events._v1_invoice_overpaid_event",
        False,
    ),
    "V1InvoicePaidEvent": ("stripe.events._v1_invoice_paid_event", False),
    "V1InvoicePaidEventNotification": (
        "stripe.events._v1_invoice_paid_event",
        False,
    ),
    "V1InvoicePaymentActionRequiredEvent": (
        "stripe.events._v1_invoice_payment_action_required_event",
        False,
    ),
    "V1InvoicePaymentActionRequiredEventNotification": (
        "stripe.events._v1_invoice_payment_action_required_event",
        False,
    ),
    "V1InvoicePaymentAttemptRequiredEvent": (
        "stripe.events._v1_invoice_payment_attempt_required_event",
        False,
    ),
    "V1InvoicePaymentAttemptRequiredEventNotification": (
        "stripe.events._v1_invoice_payment_attempt_required_event",
        False,
    ),
    "V1InvoicePaymentCanceledEvent": (
        "stripe.events._v1_invoice_payment_canceled_event",
        False,
    ),
    "V1InvoicePaymentCanceledEventNotification": (
        "stripe.events._v1_invoice_payment_canceled_event",
        False,
    ),
    "V1InvoicePaymentFailedEvent": (
        "stripe.events._v1_invoice_payment_failed_event",
        False,
    ),
    "V1InvoicePaymentFailedEventNotification": (
        "stripe.events._v1_invoice_payment_failed_event",
        False,
    ),
    "V1InvoicePaymentOpenEvent": (
        "stripe.events._v1_invoice_payment_open_event",
        False,
    ),
    "V1InvoicePaymentOpenEventNotification": (
        "stripe.events._v1_invoice_payment_open_event",
        False,
    ),
    "V1InvoicePaymentPaidEvent": (
        "stripe.events._v1_invoice_payment_paid_event",
        False,
    ),
    "V1InvoicePaymentPaidEventNotification": (
        "stripe.events._v1_invoice_payment_paid_event",
        False,
    ),
    "V1InvoicePaymentSucceededEvent": (
        "stripe.events._v1_invoice_payment_succeeded_event",
        False,
    ),
    "V1InvoicePaymentSucceededEventNotification": (
        "stripe.events._v1_invoice_payment_succeeded_event",
        False,
    ),
    "V1InvoiceSentEvent": ("stripe.events._v1_invoice_sent_event", False),
    "V1InvoiceSentEventNotification": (
        "stripe.events._v1_invoice_sent_event",
        False,
    ),
    "V1InvoiceUpcomingEvent": (
        "stripe.events._v1_invoice_upcoming_event",
        False,
    ),
    "V1InvoiceUpcomingEventNotification": (
        "stripe.events._v1_invoice_upcoming_event",
        False,
    ),
    "V1InvoiceUpdatedEvent": (
        "stripe.events._v1_invoice_updated_event",
        False,
    ),
    "V1InvoiceUpdatedEventNotification": (
        "stripe.events._v1_invoice_updated_event",
        False,
    ),
    "V1InvoiceVoidedEvent": ("stripe.events._v1_invoice_voided_event", False),
    "V1InvoiceVoidedEventNotification": (
        "stripe.events._v1_invoice_voided_event",
        False,
    ),
    "V1InvoiceWillBeDueEvent": (
        "stripe.events._v1_invoice_will_be_due_event",
        False,
    ),
    "V1InvoiceWillBeDueEventNotification": (
        "stripe.events._v1_invoice_will_be_due_event",
        False,
    ),
    "V1InvoiceitemAmountChangedEvent": (
        "stripe.events._v1_invoiceitem_amount_changed_event",
        False,
    ),
    "V1InvoiceitemAmountChangedEventNotification": (
        "stripe.events._v1_invoiceitem_amount_changed_event",
        False,
    ),
    "V1InvoiceitemCreatedEvent": (
        "stripe.events._v1_invoiceitem_created_event",
        False,
    ),
    "V1InvoiceitemCreatedEventNotification": (
        "stripe.events._v1_invoiceitem_created_event",
        False,
    ),
    "V1InvoiceitemDeletedEvent": (
        "stripe.events._v1_invoiceitem_deleted_event",
        False,
    ),
    "V1InvoiceitemDeletedEventNotification": (
        "stripe.events._v1_invoiceitem_deleted_event",
        False,
    ),
    "V1InvoiceitemDiscountAddedEvent": (
        "stripe.events._v1_invoiceitem_discount_added_event",
        False,
    ),
    "V1InvoiceitemDiscountAddedEventNotification": (
        "stripe.events._v1_invoiceitem_discount_added_event",
        False,
    ),
    "V1InvoiceitemDiscountRemovedEvent": (
        "stripe.events._v1_invoiceitem_discount_removed_event",
        False,
    ),
    "V1InvoiceitemDiscountRemovedEventNotification": (
        "stripe.events._v1_invoiceitem_discount_removed_event",
        False,
    ),
    "V1IssuingAuthorizationClosedEvent": (
        "stripe.events._v1_issuing_authorization_closed_event",
        False,
    ),
    "V1IssuingAuthorizationClosedEventNotification": (
        "stripe.events._v1_issuing_authorization_closed_event",
        False,
    ),
    "V1IssuingAuthorizationCreatedEvent": (
        "stripe.events._v1_issuing_authorization_created_event",
        False,
    ),
    "V1IssuingAuthorizationCreatedEventNotification": (
        "stripe.events._v1_issuing_authorization_created_event",
        False,
    ),
    "V1IssuingAuthorizationExpiredEvent": (
        "stripe.events._v1_issuing_authorization_expired_event",
        False,
    ),
    "V1IssuingAuthorizationExpiredEventNotification": (
        "stripe.events._v1_issuing_authorization_expired_event",
        False,
    ),
    "V1IssuingAuthorizationRequestEvent": (
        "stripe.events._v1_issuing_authorization_request_event",
        False,
    ),
    "V1IssuingAuthorizationRequestEventNotification": (
        "stripe.events._v1_issuing_authorization_request_event",
        False,
    ),
    "V1IssuingAuthorizationReversedEvent": (
        "stripe.events._v1_issuing_authorization_reversed_event",
        False,
    ),
    "V1IssuingAuthorizationReversedEventNotification": (
        "stripe.events._v1_issuing_authorization_reversed_event",
        False,
    ),
    "V1IssuingAuthorizationUpdatedEvent": (
        "stripe.events._v1_issuing_authorization_updated_event",
        False,
    ),
    "V1IssuingAuthorizationUpdatedEventNotification": (
        "stripe.events._v1_issuing_authorization_updated_event",
        False,
    ),
    "V1IssuingCardActivatedEvent": (
        "stripe.events._v1_issuing_card_activated_event",
        False,
    ),
    "V1IssuingCardActivatedEventNotification": (
        "stripe.events._v1_issuing_card_activated_event",
        False,
    ),
    "V1IssuingCardCanceledEvent": (
        "stripe.events._v1_issuing_card_canceled_event",
        False,
    ),
    "V1IssuingCardCanceledEventNotification": (
        "stripe.events._v1_issuing_card_canceled_event",
        False,
    ),
    "V1IssuingCardCardDeliveredEvent": (
        "stripe.events._v1_issuing_card_card_delivered_event",
        False,
    ),
    "V1IssuingCardCardDeliveredEventNotification": (
        "stripe.events._v1_issuing_card_card_delivered_event",
        False,
    ),
    "V1IssuingCardCardDeliveryFailedEvent": (
        "stripe.events._v1_issuing_card_card_delivery_failed_event",
        False,
    ),
    "V1IssuingCardCardDeliveryFailedEventNotification": (
        "stripe.events._v1_issuing_card_card_delivery_failed_event",
        False,
    ),
    "V1IssuingCardCardReturnedEvent": (
        "stripe.events._v1_issuing_card_card_returned_event",
        False,
    ),
    "V1IssuingCardCardReturnedEventNotification": (
        "stripe.events._v1_issuing_card_card_returned_event",
        False,
    ),
    "V1IssuingCardCardShippedEvent": (
        "stripe.events._v1_issuing_card_card_shipped_event",
        False,
    ),
    "V1IssuingCardCardShippedEventNotification": (
        "stripe.events._v1_issuing_card_card_shipped_event",
        False,
    ),
    "V1IssuingCardCreatedEvent": (
        "stripe.events._v1_issuing_card_created_event",
        False,
    ),
    "V1IssuingCardCreatedEventNotification": (
        "stripe.events._v1_issuing_card_created_event",
        False,
    ),
    "V1IssuingCardDeactivatedEvent": (
        "stripe.events._v1_issuing_card_deactivated_event",
        False,
    ),
    "V1IssuingCardDeactivatedEventNotification": (
        "stripe.events._v1_issuing_card_deactivated_event",
        False,
    ),
    "V1IssuingCardOfflinePinActiveEvent": (
        "stripe.events._v1_issuing_card_offline_pin_active_event",
        False,
    ),
    "V1IssuingCardOfflinePinActiveEventNotification": (
        "stripe.events._v1_issuing_card_offline_pin_active_event",
        False,
    ),
    "V1IssuingCardOfflinePinBlockedEvent": (
        "stripe.events._v1_issuing_card_offline_pin_blocked_event",
        False,
    ),
    "V1IssuingCardOfflinePinBlockedEventNotification": (
        "stripe.events._v1_issuing_card_offline_pin_blocked_event",
        False,
    ),
    "V1IssuingCardOfflinePinUpdatingEvent": (
        "stripe.events._v1_issuing_card_offline_pin_updating_event",
        False,
    ),
    "V1IssuingCardOfflinePinUpdatingEventNotification": (
        "stripe.events._v1_issuing_card_offline_pin_updating_event",
        False,
    ),
    "V1IssuingCardOnlinePinActiveEvent": (
        "stripe.events._v1_issuing_card_online_pin_active_event",
        False,
    ),
    "V1IssuingCardOnlinePinActiveEventNotification": (
        "stripe.events._v1_issuing_card_online_pin_active_event",
        False,
    ),
    "V1IssuingCardOnlinePinBlockedEvent": (
        "stripe.events._v1_issuing_card_online_pin_blocked_event",
        False,
    ),
    "V1IssuingCardOnlinePinBlockedEventNotification": (
        "stripe.events._v1_issuing_card_online_pin_blocked_event",
        False,
    ),
    "V1IssuingCardReplacedEvent": (
        "stripe.events._v1_issuing_card_replaced_event",
        False,
    ),
    "V1IssuingCardReplacedEventNotification": (
        "stripe.events._v1_issuing_card_replaced_event",
        False,
    ),
    "V1IssuingCardUpdatedEvent": (
        "stripe.events._v1_issuing_card_updated_event",
        False,
    ),
    "V1IssuingCardUpdatedEventNotification": (
        "stripe.events._v1_issuing_card_updated_event",
        False,
    ),
    "V1IssuingCardholderActivatedEvent": (
        "stripe.events._v1_issuing_cardholder_activated_event",
        False,
    ),
    "V1IssuingCardholderActivatedEventNotification": (
        "stripe.events._v1_issuing_cardholder_activated_event",
        False,
    ),
    "V1IssuingCardholderBillingAddressChangedEvent": (
        "stripe.events._v1_issuing_cardholder_billing_address_changed_event",
        False,
    ),
    "V1IssuingCardholderBillingAddressChangedEventNotification": (
        "stripe.events._v1_issuing_cardholder_billing_address_changed_event",
        False,
    ),
    "V1IssuingCardholderBlockedEvent": (
        "stripe.events._v1_issuing_cardholder_blocked_event",
        False,
    ),
    "V1IssuingCardholderBlockedEventNotification": (
        "stripe.events._v1_issuing_cardholder_blocked_event",
        False,
    ),
    "V1IssuingCardholderCreatedEvent": (
        "stripe.events._v1_issuing_cardholder_created_event",
        False,
    ),
    "V1IssuingCardholderCreatedEventNotification": (
        "stripe.events._v1_issuing_cardholder_created_event",
        False,
    ),
    "V1IssuingCardholderDeactivatedEvent": (
        "stripe.events._v1_issuing_cardholder_deactivated_event",
        False,
    ),
    "V1IssuingCardholderDeactivatedEventNotification": (
        "stripe.events._v1_issuing_cardholder_deactivated_event",
        False,
    ),
    "V1IssuingCardholderRequirementsChangedEvent": (
        "stripe.events._v1_issuing_cardholder_requirements_changed_event",
        False,
    ),
    "V1IssuingCardholderRequirementsChangedEventNotification": (
        "stripe.events._v1_issuing_cardholder_requirements_changed_event",
        False,
    ),
    "V1IssuingCardholderSpendingControlsChangedEvent": (
        "stripe.events._v1_issuing_cardholder_spending_controls_changed_event",
        False,
    ),
    "V1IssuingCardholderSpendingControlsChangedEventNotification": (
        "stripe.events._v1_issuing_cardholder_spending_controls_changed_event",
        False,
    ),
    "V1IssuingCardholderUpdatedEvent": (
        "stripe.events._v1_issuing_cardholder_updated_event",
        False,
    ),
    "V1IssuingCardholderUpdatedEventNotification": (
        "stripe.events._v1_issuing_cardholder_updated_event",
        False,
    ),
    "V1IssuingDisputeClosedEvent": (
        "stripe.events._v1_issuing_dispute_closed_event",
        False,
    ),
    "V1IssuingDisputeClosedEventNotification": (
        "stripe.events._v1_issuing_dispute_closed_event",
        False,
    ),
    "V1IssuingDisputeCreatedEvent": (
        "stripe.events._v1_issuing_dispute_created_event",
        False,
    ),
    "V1IssuingDisputeCreatedEventNotification": (
        "stripe.events._v1_issuing_dispute_created_event",
        False,
    ),
    "V1IssuingDisputeExpiredEvent": (
        "stripe.events._v1_issuing_dispute_expired_event",
        False,
    ),
    "V1IssuingDisputeExpiredEventNotification": (
        "stripe.events._v1_issuing_dispute_expired_event",
        False,
    ),
    "V1IssuingDisputeFundsReinstatedEvent": (
        "stripe.events._v1_issuing_dispute_funds_reinstated_event",
        False,
    ),
    "V1IssuingDisputeFundsReinstatedEventNotification": (
        "stripe.events._v1_issuing_dispute_funds_reinstated_event",
        False,
    ),
    "V1IssuingDisputeFundsRescindedEvent": (
        "stripe.events._v1_issuing_dispute_funds_rescinded_event",
        False,
    ),
    "V1IssuingDisputeFundsRescindedEventNotification": (
        "stripe.events._v1_issuing_dispute_funds_rescinded_event",
        False,
    ),
    "V1IssuingDisputeLostEvent": (
        "stripe.events._v1_issuing_dispute_lost_event",
        False,
    ),
    "V1IssuingDisputeLostEventNotification": (
        "stripe.events._v1_issuing_dispute_lost_event",
        False,
    ),
    "V1IssuingDisputeSubmittedEvent": (
        "stripe.events._v1_issuing_dispute_submitted_event",
        False,
    ),
    "V1IssuingDisputeSubmittedEventNotification": (
        "stripe.events._v1_issuing_dispute_submitted_event",
        False,
    ),
    "V1IssuingDisputeUpdatedEvent": (
        "stripe.events._v1_issuing_dispute_updated_event",
        False,
    ),
    "V1IssuingDisputeUpdatedEventNotification": (
        "stripe.events._v1_issuing_dispute_updated_event",
        False,
    ),
    "V1IssuingDisputeWonEvent": (
        "stripe.events._v1_issuing_dispute_won_event",
        False,
    ),
    "V1IssuingDisputeWonEventNotification": (
        "stripe.events._v1_issuing_dispute_won_event",
        False,
    ),
    "V1IssuingPersonalizationDesignActivatedEvent": (
        "stripe.events._v1_issuing_personalization_design_activated_event",
        False,
    ),
    "V1IssuingPersonalizationDesignActivatedEventNotification": (
        "stripe.events._v1_issuing_personalization_design_activated_event",
        False,
    ),
    "V1IssuingPersonalizationDesignCreatedEvent": (
        "stripe.events._v1_issuing_personalization_design_created_event",
        False,
    ),
    "V1IssuingPersonalizationDesignCreatedEventNotification": (
        "stripe.events._v1_issuing_personalization_design_created_event",
        False,
    ),
    "V1IssuingPersonalizationDesignDeactivatedEvent": (
        "stripe.events._v1_issuing_personalization_design_deactivated_event",
        False,
    ),
    "V1IssuingPersonalizationDesignDeactivatedEventNotification": (
        "stripe.events._v1_issuing_personalization_design_deactivated_event",
        False,
    ),
    "V1IssuingPersonalizationDesignRejectedEvent": (
        "stripe.events._v1_issuing_personalization_design_rejected_event",
        False,
    ),
    "V1IssuingPersonalizationDesignRejectedEventNotification": (
        "stripe.events._v1_issuing_personalization_design_rejected_event",
        False,
    ),
    "V1IssuingPersonalizationDesignUpdatedEvent": (
        "stripe.events._v1_issuing_personalization_design_updated_event",
        False,
    ),
    "V1IssuingPersonalizationDesignUpdatedEventNotification": (
        "stripe.events._v1_issuing_personalization_design_updated_event",
        False,
    ),
    "V1IssuingTokenActivatedEvent": (
        "stripe.events._v1_issuing_token_activated_event",
        False,
    ),
    "V1IssuingTokenActivatedEventNotification": (
        "stripe.events._v1_issuing_token_activated_event",
        False,
    ),
    "V1IssuingTokenCreatedEvent": (
        "stripe.events._v1_issuing_token_created_event",
        False,
    ),
    "V1IssuingTokenCreatedEventNotification": (
        "stripe.events._v1_issuing_token_created_event",
        False,
    ),
    "V1IssuingTokenDeletedEvent": (
        "stripe.events._v1_issuing_token_deleted_event",
        False,
    ),
    "V1IssuingTokenDeletedEventNotification": (
        "stripe.events._v1_issuing_token_deleted_event",
        False,
    ),
    "V1IssuingTokenMigratedEvent": (
        "stripe.events._v1_issuing_token_migrated_event",
        False,
    ),
    "V1IssuingTokenMigratedEventNotification": (
        "stripe.events._v1_issuing_token_migrated_event",
        False,
    ),
    "V1IssuingTokenSuspendedEvent": (
        "stripe.events._v1_issuing_token_suspended_event",
        False,
    ),
    "V1IssuingTokenSuspendedEventNotification": (
        "stripe.events._v1_issuing_token_suspended_event",
        False,
    ),
    "V1IssuingTokenUpdatedEvent": (
        "stripe.events._v1_issuing_token_updated_event",
        False,
    ),
    "V1IssuingTokenUpdatedEventNotification": (
        "stripe.events._v1_issuing_token_updated_event",
        False,
    ),
    "V1IssuingTransactionCreatedEvent": (
        "stripe.events._v1_issuing_transaction_created_event",
        False,
    ),
    "V1IssuingTransactionCreatedEventNotification": (
        "stripe.events._v1_issuing_transaction_created_event",
        False,
    ),
    "V1IssuingTransactionDisputeLinkedEvent": (
        "stripe.events._v1_issuing_transaction_dispute_linked_event",
        False,
    ),
    "V1IssuingTransactionDisputeLinkedEventNotification": (
        "stripe.events._v1_issuing_transaction_dispute_linked_event",
        False,
    ),
    "V1IssuingTransactionPurchaseDetailsReceiptUpdatedEvent": (
        "stripe.events._v1_issuing_transaction_purchase_details_receipt_updated_event",
        False,
    ),
    "V1IssuingTransactionPurchaseDetailsReceiptUpdatedEventNotification": (
        "stripe.events._v1_issuing_transaction_purchase_details_receipt_updated_event",
        False,
    ),
    "V1IssuingTransactionUpdatedEvent": (
        "stripe.events._v1_issuing_transaction_updated_event",
        False,
    ),
    "V1IssuingTransactionUpdatedEventNotification": (
        "stripe.events._v1_issuing_transaction_updated_event",
        False,
    ),
    "V1MandateActiveEvent": ("stripe.events._v1_mandate_active_event", False),
    "V1MandateActiveEventNotification": (
        "stripe.events._v1_mandate_active_event",
        False,
    ),
    "V1MandateInactiveEvent": (
        "stripe.events._v1_mandate_inactive_event",
        False,
    ),
    "V1MandateInactiveEventNotification": (
        "stripe.events._v1_mandate_inactive_event",
        False,
    ),
    "V1MandatePendingEvent": (
        "stripe.events._v1_mandate_pending_event",
        False,
    ),
    "V1MandatePendingEventNotification": (
        "stripe.events._v1_mandate_pending_event",
        False,
    ),
    "V1MandateUpdatedEvent": (
        "stripe.events._v1_mandate_updated_event",
        False,
    ),
    "V1MandateUpdatedEventNotification": (
        "stripe.events._v1_mandate_updated_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent": (
        "stripe.events._v1_payment_attempt_record_entry_anomalous_guaranteed_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryAnomalousGuaranteedEventNotification": (
        "stripe.events._v1_payment_attempt_record_entry_anomalous_guaranteed_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryAuthenticatedEvent": (
        "stripe.events._v1_payment_attempt_record_entry_authenticated_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryAuthenticatedEventNotification": (
        "stripe.events._v1_payment_attempt_record_entry_authenticated_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryAuthorizedEvent": (
        "stripe.events._v1_payment_attempt_record_entry_authorized_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryAuthorizedEventNotification": (
        "stripe.events._v1_payment_attempt_record_entry_authorized_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryCanceledEvent": (
        "stripe.events._v1_payment_attempt_record_entry_canceled_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryCanceledEventNotification": (
        "stripe.events._v1_payment_attempt_record_entry_canceled_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryCaptureInitiatedEvent": (
        "stripe.events._v1_payment_attempt_record_entry_capture_initiated_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryCaptureInitiatedEventNotification": (
        "stripe.events._v1_payment_attempt_record_entry_capture_initiated_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryCaptureSettledEvent": (
        "stripe.events._v1_payment_attempt_record_entry_capture_settled_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryCaptureSettledEventNotification": (
        "stripe.events._v1_payment_attempt_record_entry_capture_settled_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryFailedEvent": (
        "stripe.events._v1_payment_attempt_record_entry_failed_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryFailedEventNotification": (
        "stripe.events._v1_payment_attempt_record_entry_failed_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryGuaranteedEvent": (
        "stripe.events._v1_payment_attempt_record_entry_guaranteed_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryGuaranteedEventNotification": (
        "stripe.events._v1_payment_attempt_record_entry_guaranteed_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryInitiatedEvent": (
        "stripe.events._v1_payment_attempt_record_entry_initiated_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryInitiatedEventNotification": (
        "stripe.events._v1_payment_attempt_record_entry_initiated_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryRefundFailedEvent": (
        "stripe.events._v1_payment_attempt_record_entry_refund_failed_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryRefundFailedEventNotification": (
        "stripe.events._v1_payment_attempt_record_entry_refund_failed_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryRefundInitiatedEvent": (
        "stripe.events._v1_payment_attempt_record_entry_refund_initiated_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryRefundInitiatedEventNotification": (
        "stripe.events._v1_payment_attempt_record_entry_refund_initiated_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryRefundedEvent": (
        "stripe.events._v1_payment_attempt_record_entry_refunded_event",
        False,
    ),
    "V1PaymentAttemptRecordEntryRefundedEventNotification": (
        "stripe.events._v1_payment_attempt_record_entry_refunded_event",
        False,
    ),
    "V1PaymentIntentAmountCapturableUpdatedEvent": (
        "stripe.events._v1_payment_intent_amount_capturable_updated_event",
        False,
    ),
    "V1PaymentIntentAmountCapturableUpdatedEventNotification": (
        "stripe.events._v1_payment_intent_amount_capturable_updated_event",
        False,
    ),
    "V1PaymentIntentCanceledEvent": (
        "stripe.events._v1_payment_intent_canceled_event",
        False,
    ),
    "V1PaymentIntentCanceledEventNotification": (
        "stripe.events._v1_payment_intent_canceled_event",
        False,
    ),
    "V1PaymentIntentCreatedEvent": (
        "stripe.events._v1_payment_intent_created_event",
        False,
    ),
    "V1PaymentIntentCreatedEventNotification": (
        "stripe.events._v1_payment_intent_created_event",
        False,
    ),
    "V1PaymentIntentPartiallyFundedEvent": (
        "stripe.events._v1_payment_intent_partially_funded_event",
        False,
    ),
    "V1PaymentIntentPartiallyFundedEventNotification": (
        "stripe.events._v1_payment_intent_partially_funded_event",
        False,
    ),
    "V1PaymentIntentPaymentFailedEvent": (
        "stripe.events._v1_payment_intent_payment_failed_event",
        False,
    ),
    "V1PaymentIntentPaymentFailedEventNotification": (
        "stripe.events._v1_payment_intent_payment_failed_event",
        False,
    ),
    "V1PaymentIntentProcessingEvent": (
        "stripe.events._v1_payment_intent_processing_event",
        False,
    ),
    "V1PaymentIntentProcessingEventNotification": (
        "stripe.events._v1_payment_intent_processing_event",
        False,
    ),
    "V1PaymentIntentRequiresActionEvent": (
        "stripe.events._v1_payment_intent_requires_action_event",
        False,
    ),
    "V1PaymentIntentRequiresActionEventNotification": (
        "stripe.events._v1_payment_intent_requires_action_event",
        False,
    ),
    "V1PaymentIntentRequiresCaptureEvent": (
        "stripe.events._v1_payment_intent_requires_capture_event",
        False,
    ),
    "V1PaymentIntentRequiresCaptureEventNotification": (
        "stripe.events._v1_payment_intent_requires_capture_event",
        False,
    ),
    "V1PaymentIntentRequiresReauthorizationEvent": (
        "stripe.events._v1_payment_intent_requires_reauthorization_event",
        False,
    ),
    "V1PaymentIntentRequiresReauthorizationEventNotification": (
        "stripe.events._v1_payment_intent_requires_reauthorization_event",
        False,
    ),
    "V1PaymentIntentSucceededEvent": (
        "stripe.events._v1_payment_intent_succeeded_event",
        False,
    ),
    "V1PaymentIntentSucceededEventNotification": (
        "stripe.events._v1_payment_intent_succeeded_event",
        False,
    ),
    "V1PaymentLinkActivatedEvent": (
        "stripe.events._v1_payment_link_activated_event",
        False,
    ),
    "V1PaymentLinkActivatedEventNotification": (
        "stripe.events._v1_payment_link_activated_event",
        False,
    ),
    "V1PaymentLinkCreatedEvent": (
        "stripe.events._v1_payment_link_created_event",
        False,
    ),
    "V1PaymentLinkCreatedEventNotification": (
        "stripe.events._v1_payment_link_created_event",
        False,
    ),
    "V1PaymentLinkDeactivatedEvent": (
        "stripe.events._v1_payment_link_deactivated_event",
        False,
    ),
    "V1PaymentLinkDeactivatedEventNotification": (
        "stripe.events._v1_payment_link_deactivated_event",
        False,
    ),
    "V1PaymentLinkUpdatedEvent": (
        "stripe.events._v1_payment_link_updated_event",
        False,
    ),
    "V1PaymentLinkUpdatedEventNotification": (
        "stripe.events._v1_payment_link_updated_event",
        False,
    ),
    "V1PaymentMethodAllowRedisplayChangedEvent": (
        "stripe.events._v1_payment_method_allow_redisplay_changed_event",
        False,
    ),
    "V1PaymentMethodAllowRedisplayChangedEventNotification": (
        "stripe.events._v1_payment_method_allow_redisplay_changed_event",
        False,
    ),
    "V1PaymentMethodAttachedEvent": (
        "stripe.events._v1_payment_method_attached_event",
        False,
    ),
    "V1PaymentMethodAttachedEventNotification": (
        "stripe.events._v1_payment_method_attached_event",
        False,
    ),
    "V1PaymentMethodAutomaticallyUpdatedEvent": (
        "stripe.events._v1_payment_method_automatically_updated_event",
        False,
    ),
    "V1PaymentMethodAutomaticallyUpdatedEventNotification": (
        "stripe.events._v1_payment_method_automatically_updated_event",
        False,
    ),
    "V1PaymentMethodCreatedEvent": (
        "stripe.events._v1_payment_method_created_event",
        False,
    ),
    "V1PaymentMethodCreatedEventNotification": (
        "stripe.events._v1_payment_method_created_event",
        False,
    ),
    "V1PaymentMethodDetachedEvent": (
        "stripe.events._v1_payment_method_detached_event",
        False,
    ),
    "V1PaymentMethodDetachedEventNotification": (
        "stripe.events._v1_payment_method_detached_event",
        False,
    ),
    "V1PaymentMethodUpdatedEvent": (
        "stripe.events._v1_payment_method_updated_event",
        False,
    ),
    "V1PaymentMethodUpdatedEventNotification": (
        "stripe.events._v1_payment_method_updated_event",
        False,
    ),
    "V1PayoutCanceledEvent": (
        "stripe.events._v1_payout_canceled_event",
        False,
    ),
    "V1PayoutCanceledEventNotification": (
        "stripe.events._v1_payout_canceled_event",
        False,
    ),
    "V1PayoutCreatedEvent": ("stripe.events._v1_payout_created_event", False),
    "V1PayoutCreatedEventNotification": (
        "stripe.events._v1_payout_created_event",
        False,
    ),
    "V1PayoutFailedEvent": ("stripe.events._v1_payout_failed_event", False),
    "V1PayoutFailedEventNotification": (
        "stripe.events._v1_payout_failed_event",
        False,
    ),
    "V1PayoutInTransitEvent": (
        "stripe.events._v1_payout_in_transit_event",
        False,
    ),
    "V1PayoutInTransitEventNotification": (
        "stripe.events._v1_payout_in_transit_event",
        False,
    ),
    "V1PayoutPaidEvent": ("stripe.events._v1_payout_paid_event", False),
    "V1PayoutPaidEventNotification": (
        "stripe.events._v1_payout_paid_event",
        False,
    ),
    "V1PayoutReconciliationCompletedEvent": (
        "stripe.events._v1_payout_reconciliation_completed_event",
        False,
    ),
    "V1PayoutReconciliationCompletedEventNotification": (
        "stripe.events._v1_payout_reconciliation_completed_event",
        False,
    ),
    "V1PayoutUpdatedEvent": ("stripe.events._v1_payout_updated_event", False),
    "V1PayoutUpdatedEventNotification": (
        "stripe.events._v1_payout_updated_event",
        False,
    ),
    "V1PersonAddressChangedEvent": (
        "stripe.events._v1_person_address_changed_event",
        False,
    ),
    "V1PersonAddressChangedEventNotification": (
        "stripe.events._v1_person_address_changed_event",
        False,
    ),
    "V1PersonCreatedEvent": ("stripe.events._v1_person_created_event", False),
    "V1PersonCreatedEventNotification": (
        "stripe.events._v1_person_created_event",
        False,
    ),
    "V1PersonDeletedEvent": ("stripe.events._v1_person_deleted_event", False),
    "V1PersonDeletedEventNotification": (
        "stripe.events._v1_person_deleted_event",
        False,
    ),
    "V1PersonIdNumberChangedEvent": (
        "stripe.events._v1_person_id_number_changed_event",
        False,
    ),
    "V1PersonIdNumberChangedEventNotification": (
        "stripe.events._v1_person_id_number_changed_event",
        False,
    ),
    "V1PersonRelationshipChangedEvent": (
        "stripe.events._v1_person_relationship_changed_event",
        False,
    ),
    "V1PersonRelationshipChangedEventNotification": (
        "stripe.events._v1_person_relationship_changed_event",
        False,
    ),
    "V1PersonRequirementsChangedEvent": (
        "stripe.events._v1_person_requirements_changed_event",
        False,
    ),
    "V1PersonRequirementsChangedEventNotification": (
        "stripe.events._v1_person_requirements_changed_event",
        False,
    ),
    "V1PersonUpdatedEvent": ("stripe.events._v1_person_updated_event", False),
    "V1PersonUpdatedEventNotification": (
        "stripe.events._v1_person_updated_event",
        False,
    ),
    "V1PlanCreatedEvent": ("stripe.events._v1_plan_created_event", False),
    "V1PlanCreatedEventNotification": (
        "stripe.events._v1_plan_created_event",
        False,
    ),
    "V1PlanDeletedEvent": ("stripe.events._v1_plan_deleted_event", False),
    "V1PlanDeletedEventNotification": (
        "stripe.events._v1_plan_deleted_event",
        False,
    ),
    "V1PlanUpdatedEvent": ("stripe.events._v1_plan_updated_event", False),
    "V1PlanUpdatedEventNotification": (
        "stripe.events._v1_plan_updated_event",
        False,
    ),
    "V1PriceActivatedEvent": (
        "stripe.events._v1_price_activated_event",
        False,
    ),
    "V1PriceActivatedEventNotification": (
        "stripe.events._v1_price_activated_event",
        False,
    ),
    "V1PriceCreatedEvent": ("stripe.events._v1_price_created_event", False),
    "V1PriceCreatedEventNotification": (
        "stripe.events._v1_price_created_event",
        False,
    ),
    "V1PriceDeactivatedEvent": (
        "stripe.events._v1_price_deactivated_event",
        False,
    ),
    "V1PriceDeactivatedEventNotification": (
        "stripe.events._v1_price_deactivated_event",
        False,
    ),
    "V1PriceDeletedEvent": ("stripe.events._v1_price_deleted_event", False),
    "V1PriceDeletedEventNotification": (
        "stripe.events._v1_price_deleted_event",
        False,
    ),
    "V1PriceLookupKeyChangedEvent": (
        "stripe.events._v1_price_lookup_key_changed_event",
        False,
    ),
    "V1PriceLookupKeyChangedEventNotification": (
        "stripe.events._v1_price_lookup_key_changed_event",
        False,
    ),
    "V1PriceTaxBehaviorChangedEvent": (
        "stripe.events._v1_price_tax_behavior_changed_event",
        False,
    ),
    "V1PriceTaxBehaviorChangedEventNotification": (
        "stripe.events._v1_price_tax_behavior_changed_event",
        False,
    ),
    "V1PriceUpdatedEvent": ("stripe.events._v1_price_updated_event", False),
    "V1PriceUpdatedEventNotification": (
        "stripe.events._v1_price_updated_event",
        False,
    ),
    "V1ProductActivatedEvent": (
        "stripe.events._v1_product_activated_event",
        False,
    ),
    "V1ProductActivatedEventNotification": (
        "stripe.events._v1_product_activated_event",
        False,
    ),
    "V1ProductCreatedEvent": (
        "stripe.events._v1_product_created_event",
        False,
    ),
    "V1ProductCreatedEventNotification": (
        "stripe.events._v1_product_created_event",
        False,
    ),
    "V1ProductDeactivatedEvent": (
        "stripe.events._v1_product_deactivated_event",
        False,
    ),
    "V1ProductDeactivatedEventNotification": (
        "stripe.events._v1_product_deactivated_event",
        False,
    ),
    "V1ProductDefaultPriceChangedEvent": (
        "stripe.events._v1_product_default_price_changed_event",
        False,
    ),
    "V1ProductDefaultPriceChangedEventNotification": (
        "stripe.events._v1_product_default_price_changed_event",
        False,
    ),
    "V1ProductDeletedEvent": (
        "stripe.events._v1_product_deleted_event",
        False,
    ),
    "V1ProductDeletedEventNotification": (
        "stripe.events._v1_product_deleted_event",
        False,
    ),
    "V1ProductTaxCodeChangedEvent": (
        "stripe.events._v1_product_tax_code_changed_event",
        False,
    ),
    "V1ProductTaxCodeChangedEventNotification": (
        "stripe.events._v1_product_tax_code_changed_event",
        False,
    ),
    "V1ProductUpdatedEvent": (
        "stripe.events._v1_product_updated_event",
        False,
    ),
    "V1ProductUpdatedEventNotification": (
        "stripe.events._v1_product_updated_event",
        False,
    ),
    "V1PromotionCodeCreatedEvent": (
        "stripe.events._v1_promotion_code_created_event",
        False,
    ),
    "V1PromotionCodeCreatedEventNotification": (
        "stripe.events._v1_promotion_code_created_event",
        False,
    ),
    "V1PromotionCodeFullyRedeemedEvent": (
        "stripe.events._v1_promotion_code_fully_redeemed_event",
        False,
    ),
    "V1PromotionCodeFullyRedeemedEventNotification": (
        "stripe.events._v1_promotion_code_fully_redeemed_event",
        False,
    ),
    "V1PromotionCodeUpdatedEvent": (
        "stripe.events._v1_promotion_code_updated_event",
        False,
    ),
    "V1PromotionCodeUpdatedEventNotification": (
        "stripe.events._v1_promotion_code_updated_event",
        False,
    ),
    "V1QuoteAcceptedEvent": ("stripe.events._v1_quote_accepted_event", False),
    "V1QuoteAcceptedEventNotification": (
        "stripe.events._v1_quote_accepted_event",
        False,
    ),
    "V1QuoteCanceledEvent": ("stripe.events._v1_quote_canceled_event", False),
    "V1QuoteCanceledEventNotification": (
        "stripe.events._v1_quote_canceled_event",
        False,
    ),
    "V1QuoteCreatedEvent": ("stripe.events._v1_quote_created_event", False),
    "V1QuoteCreatedEventNotification": (
        "stripe.events._v1_quote_created_event",
        False,
    ),
    "V1QuoteFinalizedEvent": (
        "stripe.events._v1_quote_finalized_event",
        False,
    ),
    "V1QuoteFinalizedEventNotification": (
        "stripe.events._v1_quote_finalized_event",
        False,
    ),
    "V1RadarEarlyFraudWarningActionableChangedEvent": (
        "stripe.events._v1_radar_early_fraud_warning_actionable_changed_event",
        False,
    ),
    "V1RadarEarlyFraudWarningActionableChangedEventNotification": (
        "stripe.events._v1_radar_early_fraud_warning_actionable_changed_event",
        False,
    ),
    "V1RadarEarlyFraudWarningCreatedEvent": (
        "stripe.events._v1_radar_early_fraud_warning_created_event",
        False,
    ),
    "V1RadarEarlyFraudWarningCreatedEventNotification": (
        "stripe.events._v1_radar_early_fraud_warning_created_event",
        False,
    ),
    "V1RadarEarlyFraudWarningUpdatedEvent": (
        "stripe.events._v1_radar_early_fraud_warning_updated_event",
        False,
    ),
    "V1RadarEarlyFraudWarningUpdatedEventNotification": (
        "stripe.events._v1_radar_early_fraud_warning_updated_event",
        False,
    ),
    "V1RefundCanceledEvent": (
        "stripe.events._v1_refund_canceled_event",
        False,
    ),
    "V1RefundCanceledEventNotification": (
        "stripe.events._v1_refund_canceled_event",
        False,
    ),
    "V1RefundCreatedEvent": ("stripe.events._v1_refund_created_event", False),
    "V1RefundCreatedEventNotification": (
        "stripe.events._v1_refund_created_event",
        False,
    ),
    "V1RefundFailedEvent": ("stripe.events._v1_refund_failed_event", False),
    "V1RefundFailedEventNotification": (
        "stripe.events._v1_refund_failed_event",
        False,
    ),
    "V1RefundPendingEvent": ("stripe.events._v1_refund_pending_event", False),
    "V1RefundPendingEventNotification": (
        "stripe.events._v1_refund_pending_event",
        False,
    ),
    "V1RefundRequiresActionEvent": (
        "stripe.events._v1_refund_requires_action_event",
        False,
    ),
    "V1RefundRequiresActionEventNotification": (
        "stripe.events._v1_refund_requires_action_event",
        False,
    ),
    "V1RefundSucceededEvent": (
        "stripe.events._v1_refund_succeeded_event",
        False,
    ),
    "V1RefundSucceededEventNotification": (
        "stripe.events._v1_refund_succeeded_event",
        False,
    ),
    "V1RefundUpdatedEvent": ("stripe.events._v1_refund_updated_event", False),
    "V1RefundUpdatedEventNotification": (
        "stripe.events._v1_refund_updated_event",
        False,
    ),
    "V1ReportingReportTypeDataAvailableEvent": (
        "stripe.events._v1_reporting_report_type_data_available_event",
        False,
    ),
    "V1ReportingReportTypeDataAvailableEventNotification": (
        "stripe.events._v1_reporting_report_type_data_available_event",
        False,
    ),
    "V1ReserveHoldReleaseScheduleChangedEvent": (
        "stripe.events._v1_reserve_hold_release_schedule_changed_event",
        False,
    ),
    "V1ReserveHoldReleaseScheduleChangedEventNotification": (
        "stripe.events._v1_reserve_hold_release_schedule_changed_event",
        False,
    ),
    "V1ReservePlanPercentChangedEvent": (
        "stripe.events._v1_reserve_plan_percent_changed_event",
        False,
    ),
    "V1ReservePlanPercentChangedEventNotification": (
        "stripe.events._v1_reserve_plan_percent_changed_event",
        False,
    ),
    "V1ReviewApprovedEvent": (
        "stripe.events._v1_review_approved_event",
        False,
    ),
    "V1ReviewApprovedEventNotification": (
        "stripe.events._v1_review_approved_event",
        False,
    ),
    "V1ReviewClosedEvent": ("stripe.events._v1_review_closed_event", False),
    "V1ReviewClosedEventNotification": (
        "stripe.events._v1_review_closed_event",
        False,
    ),
    "V1ReviewOpenedEvent": ("stripe.events._v1_review_opened_event", False),
    "V1ReviewOpenedEventNotification": (
        "stripe.events._v1_review_opened_event",
        False,
    ),
    "V1SetupIntentCanceledEvent": (
        "stripe.events._v1_setup_intent_canceled_event",
        False,
    ),
    "V1SetupIntentCanceledEventNotification": (
        "stripe.events._v1_setup_intent_canceled_event",
        False,
    ),
    "V1SetupIntentCreatedEvent": (
        "stripe.events._v1_setup_intent_created_event",
        False,
    ),
    "V1SetupIntentCreatedEventNotification": (
        "stripe.events._v1_setup_intent_created_event",
        False,
    ),
    "V1SetupIntentProcessingEvent": (
        "stripe.events._v1_setup_intent_processing_event",
        False,
    ),
    "V1SetupIntentProcessingEventNotification": (
        "stripe.events._v1_setup_intent_processing_event",
        False,
    ),
    "V1SetupIntentRequiresActionEvent": (
        "stripe.events._v1_setup_intent_requires_action_event",
        False,
    ),
    "V1SetupIntentRequiresActionEventNotification": (
        "stripe.events._v1_setup_intent_requires_action_event",
        False,
    ),
    "V1SetupIntentRequiresConfirmationEvent": (
        "stripe.events._v1_setup_intent_requires_confirmation_event",
        False,
    ),
    "V1SetupIntentRequiresConfirmationEventNotification": (
        "stripe.events._v1_setup_intent_requires_confirmation_event",
        False,
    ),
    "V1SetupIntentRequiresPaymentMethodEvent": (
        "stripe.events._v1_setup_intent_requires_payment_method_event",
        False,
    ),
    "V1SetupIntentRequiresPaymentMethodEventNotification": (
        "stripe.events._v1_setup_intent_requires_payment_method_event",
        False,
    ),
    "V1SetupIntentSetupFailedEvent": (
        "stripe.events._v1_setup_intent_setup_failed_event",
        False,
    ),
    "V1SetupIntentSetupFailedEventNotification": (
        "stripe.events._v1_setup_intent_setup_failed_event",
        False,
    ),
    "V1SetupIntentSucceededEvent": (
        "stripe.events._v1_setup_intent_succeeded_event",
        False,
    ),
    "V1SetupIntentSucceededEventNotification": (
        "stripe.events._v1_setup_intent_succeeded_event",
        False,
    ),
    "V1SigmaScheduledQueryRunCreatedEvent": (
        "stripe.events._v1_sigma_scheduled_query_run_created_event",
        False,
    ),
    "V1SigmaScheduledQueryRunCreatedEventNotification": (
        "stripe.events._v1_sigma_scheduled_query_run_created_event",
        False,
    ),
    "V1SourceCanceledEvent": (
        "stripe.events._v1_source_canceled_event",
        False,
    ),
    "V1SourceCanceledEventNotification": (
        "stripe.events._v1_source_canceled_event",
        False,
    ),
    "V1SourceChargeableEvent": (
        "stripe.events._v1_source_chargeable_event",
        False,
    ),
    "V1SourceChargeableEventNotification": (
        "stripe.events._v1_source_chargeable_event",
        False,
    ),
    "V1SourceConsumedEvent": (
        "stripe.events._v1_source_consumed_event",
        False,
    ),
    "V1SourceConsumedEventNotification": (
        "stripe.events._v1_source_consumed_event",
        False,
    ),
    "V1SourceFailedEvent": ("stripe.events._v1_source_failed_event", False),
    "V1SourceFailedEventNotification": (
        "stripe.events._v1_source_failed_event",
        False,
    ),
    "V1SourceMandateNotificationPendingEvent": (
        "stripe.events._v1_source_mandate_notification_pending_event",
        False,
    ),
    "V1SourceMandateNotificationPendingEventNotification": (
        "stripe.events._v1_source_mandate_notification_pending_event",
        False,
    ),
    "V1SourceMandateNotificationSubmittedEvent": (
        "stripe.events._v1_source_mandate_notification_submitted_event",
        False,
    ),
    "V1SourceMandateNotificationSubmittedEventNotification": (
        "stripe.events._v1_source_mandate_notification_submitted_event",
        False,
    ),
    "V1SourceMandateRevokedEvent": (
        "stripe.events._v1_source_mandate_revoked_event",
        False,
    ),
    "V1SourceMandateRevokedEventNotification": (
        "stripe.events._v1_source_mandate_revoked_event",
        False,
    ),
    "V1SourcePendingEvent": ("stripe.events._v1_source_pending_event", False),
    "V1SourcePendingEventNotification": (
        "stripe.events._v1_source_pending_event",
        False,
    ),
    "V1SourceRefundAttributesRequiredEvent": (
        "stripe.events._v1_source_refund_attributes_required_event",
        False,
    ),
    "V1SourceRefundAttributesRequiredEventNotification": (
        "stripe.events._v1_source_refund_attributes_required_event",
        False,
    ),
    "V1SourceTransactionFailedEvent": (
        "stripe.events._v1_source_transaction_failed_event",
        False,
    ),
    "V1SourceTransactionFailedEventNotification": (
        "stripe.events._v1_source_transaction_failed_event",
        False,
    ),
    "V1SourceTransactionPendingEvent": (
        "stripe.events._v1_source_transaction_pending_event",
        False,
    ),
    "V1SourceTransactionPendingEventNotification": (
        "stripe.events._v1_source_transaction_pending_event",
        False,
    ),
    "V1SourceTransactionSucceededEvent": (
        "stripe.events._v1_source_transaction_succeeded_event",
        False,
    ),
    "V1SourceTransactionSucceededEventNotification": (
        "stripe.events._v1_source_transaction_succeeded_event",
        False,
    ),
    "V1SubscriptionScheduleAbortedEvent": (
        "stripe.events._v1_subscription_schedule_aborted_event",
        False,
    ),
    "V1SubscriptionScheduleAbortedEventNotification": (
        "stripe.events._v1_subscription_schedule_aborted_event",
        False,
    ),
    "V1SubscriptionScheduleCanceledEvent": (
        "stripe.events._v1_subscription_schedule_canceled_event",
        False,
    ),
    "V1SubscriptionScheduleCanceledEventNotification": (
        "stripe.events._v1_subscription_schedule_canceled_event",
        False,
    ),
    "V1SubscriptionScheduleCompletedEvent": (
        "stripe.events._v1_subscription_schedule_completed_event",
        False,
    ),
    "V1SubscriptionScheduleCompletedEventNotification": (
        "stripe.events._v1_subscription_schedule_completed_event",
        False,
    ),
    "V1SubscriptionScheduleCreatedEvent": (
        "stripe.events._v1_subscription_schedule_created_event",
        False,
    ),
    "V1SubscriptionScheduleCreatedEventNotification": (
        "stripe.events._v1_subscription_schedule_created_event",
        False,
    ),
    "V1SubscriptionScheduleExpiringEvent": (
        "stripe.events._v1_subscription_schedule_expiring_event",
        False,
    ),
    "V1SubscriptionScheduleExpiringEventNotification": (
        "stripe.events._v1_subscription_schedule_expiring_event",
        False,
    ),
    "V1SubscriptionSchedulePhaseAddedEvent": (
        "stripe.events._v1_subscription_schedule_phase_added_event",
        False,
    ),
    "V1SubscriptionSchedulePhaseAddedEventNotification": (
        "stripe.events._v1_subscription_schedule_phase_added_event",
        False,
    ),
    "V1SubscriptionSchedulePhaseDefaultTaxRatesChangedEvent": (
        "stripe.events._v1_subscription_schedule_phase_default_tax_rates_changed_event",
        False,
    ),
    "V1SubscriptionSchedulePhaseDefaultTaxRatesChangedEventNotification": (
        "stripe.events._v1_subscription_schedule_phase_default_tax_rates_changed_event",
        False,
    ),
    "V1SubscriptionSchedulePhaseEndDateChangedEvent": (
        "stripe.events._v1_subscription_schedule_phase_end_date_changed_event",
        False,
    ),
    "V1SubscriptionSchedulePhaseEndDateChangedEventNotification": (
        "stripe.events._v1_subscription_schedule_phase_end_date_changed_event",
        False,
    ),
    "V1SubscriptionSchedulePhaseRemovedEvent": (
        "stripe.events._v1_subscription_schedule_phase_removed_event",
        False,
    ),
    "V1SubscriptionSchedulePhaseRemovedEventNotification": (
        "stripe.events._v1_subscription_schedule_phase_removed_event",
        False,
    ),
    "V1SubscriptionSchedulePhaseStartedEvent": (
        "stripe.events._v1_subscription_schedule_phase_started_event",
        False,
    ),
    "V1SubscriptionSchedulePhaseStartedEventNotification": (
        "stripe.events._v1_subscription_schedule_phase_started_event",
        False,
    ),
    "V1SubscriptionSchedulePhaseTrialEndChangedEvent": (
        "stripe.events._v1_subscription_schedule_phase_trial_end_changed_event",
        False,
    ),
    "V1SubscriptionSchedulePhaseTrialEndChangedEventNotification": (
        "stripe.events._v1_subscription_schedule_phase_trial_end_changed_event",
        False,
    ),
    "V1SubscriptionScheduleReleasedEvent": (
        "stripe.events._v1_subscription_schedule_released_event",
        False,
    ),
    "V1SubscriptionScheduleReleasedEventNotification": (
        "stripe.events._v1_subscription_schedule_released_event",
        False,
    ),
    "V1SubscriptionScheduleUpdatedEvent": (
        "stripe.events._v1_subscription_schedule_updated_event",
        False,
    ),
    "V1SubscriptionScheduleUpdatedEventNotification": (
        "stripe.events._v1_subscription_schedule_updated_event",
        False,
    ),
    "V1TaxRateActivatedEvent": (
        "stripe.events._v1_tax_rate_activated_event",
        False,
    ),
    "V1TaxRateActivatedEventNotification": (
        "stripe.events._v1_tax_rate_activated_event",
        False,
    ),
    "V1TaxRateCreatedEvent": (
        "stripe.events._v1_tax_rate_created_event",
        False,
    ),
    "V1TaxRateCreatedEventNotification": (
        "stripe.events._v1_tax_rate_created_event",
        False,
    ),
    "V1TaxRateDeactivatedEvent": (
        "stripe.events._v1_tax_rate_deactivated_event",
        False,
    ),
    "V1TaxRateDeactivatedEventNotification": (
        "stripe.events._v1_tax_rate_deactivated_event",
        False,
    ),
    "V1TaxRateUpdatedEvent": (
        "stripe.events._v1_tax_rate_updated_event",
        False,
    ),
    "V1TaxRateUpdatedEventNotification": (
        "stripe.events._v1_tax_rate_updated_event",
        False,
    ),
    "V1TaxSettingsActiveEvent": (
        "stripe.events._v1_tax_settings_active_event",
        False,
    ),
    "V1TaxSettingsActiveEventNotification": (
        "stripe.events._v1_tax_settings_active_event",
        False,
    ),
    "V1TaxSettingsPendingEvent": (
        "stripe.events._v1_tax_settings_pending_event",
        False,
    ),
    "V1TaxSettingsPendingEventNotification": (
        "stripe.events._v1_tax_settings_pending_event",
        False,
    ),
    "V1TaxSettingsUpdatedEvent": (
        "stripe.events._v1_tax_settings_updated_event",
        False,
    ),
    "V1TaxSettingsUpdatedEventNotification": (
        "stripe.events._v1_tax_settings_updated_event",
        False,
    ),
    "V1TerminalReaderActionFailedEvent": (
        "stripe.events._v1_terminal_reader_action_failed_event",
        False,
    ),
    "V1TerminalReaderActionFailedEventNotification": (
        "stripe.events._v1_terminal_reader_action_failed_event",
        False,
    ),
    "V1TerminalReaderActionSucceededEvent": (
        "stripe.events._v1_terminal_reader_action_succeeded_event",
        False,
    ),
    "V1TerminalReaderActionSucceededEventNotification": (
        "stripe.events._v1_terminal_reader_action_succeeded_event",
        False,
    ),
    "V1TerminalReaderActionUpdatedEvent": (
        "stripe.events._v1_terminal_reader_action_updated_event",
        False,
    ),
    "V1TerminalReaderActionUpdatedEventNotification": (
        "stripe.events._v1_terminal_reader_action_updated_event",
        False,
    ),
    "V1TestHelpersTestClockAdvancingEvent": (
        "stripe.events._v1_test_helpers_test_clock_advancing_event",
        False,
    ),
    "V1TestHelpersTestClockAdvancingEventNotification": (
        "stripe.events._v1_test_helpers_test_clock_advancing_event",
        False,
    ),
    "V1TestHelpersTestClockCreatedEvent": (
        "stripe.events._v1_test_helpers_test_clock_created_event",
        False,
    ),
    "V1TestHelpersTestClockCreatedEventNotification": (
        "stripe.events._v1_test_helpers_test_clock_created_event",
        False,
    ),
    "V1TestHelpersTestClockDeletedEvent": (
        "stripe.events._v1_test_helpers_test_clock_deleted_event",
        False,
    ),
    "V1TestHelpersTestClockDeletedEventNotification": (
        "stripe.events._v1_test_helpers_test_clock_deleted_event",
        False,
    ),
    "V1TestHelpersTestClockInternalFailureEvent": (
        "stripe.events._v1_test_helpers_test_clock_internal_failure_event",
        False,
    ),
    "V1TestHelpersTestClockInternalFailureEventNotification": (
        "stripe.events._v1_test_helpers_test_clock_internal_failure_event",
        False,
    ),
    "V1TestHelpersTestClockReadyEvent": (
        "stripe.events._v1_test_helpers_test_clock_ready_event",
        False,
    ),
    "V1TestHelpersTestClockReadyEventNotification": (
        "stripe.events._v1_test_helpers_test_clock_ready_event",
        False,
    ),
    "V1TopupCanceledEvent": ("stripe.events._v1_topup_canceled_event", False),
    "V1TopupCanceledEventNotification": (
        "stripe.events._v1_topup_canceled_event",
        False,
    ),
    "V1TopupCreatedEvent": ("stripe.events._v1_topup_created_event", False),
    "V1TopupCreatedEventNotification": (
        "stripe.events._v1_topup_created_event",
        False,
    ),
    "V1TopupFailedEvent": ("stripe.events._v1_topup_failed_event", False),
    "V1TopupFailedEventNotification": (
        "stripe.events._v1_topup_failed_event",
        False,
    ),
    "V1TopupReversedEvent": ("stripe.events._v1_topup_reversed_event", False),
    "V1TopupReversedEventNotification": (
        "stripe.events._v1_topup_reversed_event",
        False,
    ),
    "V1TopupSucceededEvent": (
        "stripe.events._v1_topup_succeeded_event",
        False,
    ),
    "V1TopupSucceededEventNotification": (
        "stripe.events._v1_topup_succeeded_event",
        False,
    ),
    "V1TransferCreatedEvent": (
        "stripe.events._v1_transfer_created_event",
        False,
    ),
    "V1TransferCreatedEventNotification": (
        "stripe.events._v1_transfer_created_event",
        False,
    ),
    "V1TransferReversedEvent": (
        "stripe.events._v1_transfer_reversed_event",
        False,
    ),
    "V1TransferReversedEventNotification": (
        "stripe.events._v1_transfer_reversed_event",
        False,
    ),
    "V1TransferUpdatedEvent": (
        "stripe.events._v1_transfer_updated_event",
        False,
    ),
    "V1TransferUpdatedEventNotification": (
        "stripe.events._v1_transfer_updated_event",
        False,
    ),
    "V1TreasuryReceivedDebitFailedEvent": (
        "stripe.events._v1_treasury_received_debit_failed_event",
        False,
    ),
    "V1TreasuryReceivedDebitFailedEventNotification": (
        "stripe.events._v1_treasury_received_debit_failed_event",
        False,
    ),
    "V1TreasuryReceivedDebitSucceededEvent": (
        "stripe.events._v1_treasury_received_debit_succeeded_event",
        False,
    ),
    "V1TreasuryReceivedDebitSucceededEventNotification": (
        "stripe.events._v1_treasury_received_debit_succeeded_event",
        False,
    ),
    "V2BillingContractActivatedEvent": (
        "stripe.events._v2_billing_contract_activated_event",
        False,
    ),
    "V2BillingContractActivatedEventNotification": (
        "stripe.events._v2_billing_contract_activated_event",
        False,
    ),
    "V2BillingContractCanceledEvent": (
        "stripe.events._v2_billing_contract_canceled_event",
        False,
    ),
    "V2BillingContractCanceledEventNotification": (
        "stripe.events._v2_billing_contract_canceled_event",
        False,
    ),
    "V2BillingContractCollectionBlockedEvent": (
        "stripe.events._v2_billing_contract_collection_blocked_event",
        False,
    ),
    "V2BillingContractCollectionBlockedEventNotification": (
        "stripe.events._v2_billing_contract_collection_blocked_event",
        False,
    ),
    "V2BillingContractCollectionCurrentEvent": (
        "stripe.events._v2_billing_contract_collection_current_event",
        False,
    ),
    "V2BillingContractCollectionCurrentEventNotification": (
        "stripe.events._v2_billing_contract_collection_current_event",
        False,
    ),
    "V2BillingContractCollectionPastDueEvent": (
        "stripe.events._v2_billing_contract_collection_past_due_event",
        False,
    ),
    "V2BillingContractCollectionPastDueEventNotification": (
        "stripe.events._v2_billing_contract_collection_past_due_event",
        False,
    ),
    "V2BillingContractCollectionUnpaidEvent": (
        "stripe.events._v2_billing_contract_collection_unpaid_event",
        False,
    ),
    "V2BillingContractCollectionUnpaidEventNotification": (
        "stripe.events._v2_billing_contract_collection_unpaid_event",
        False,
    ),
    "V2BillingContractCreatedEvent": (
        "stripe.events._v2_billing_contract_created_event",
        False,
    ),
    "V2BillingContractCreatedEventNotification": (
        "stripe.events._v2_billing_contract_created_event",
        False,
    ),
    "V2BillingContractEndedEvent": (
        "stripe.events._v2_billing_contract_ended_event",
        False,
    ),
    "V2BillingContractEndedEventNotification": (
        "stripe.events._v2_billing_contract_ended_event",
        False,
    ),
    "V2BillingContractTermCreatedEvent": (
        "stripe.events._v2_billing_contract_term_created_event",
        False,
    ),
    "V2BillingContractTermCreatedEventNotification": (
        "stripe.events._v2_billing_contract_term_created_event",
        False,
    ),
    "V2BillingContractTermDeletedEvent": (
        "stripe.events._v2_billing_contract_term_deleted_event",
        False,
    ),
    "V2BillingContractTermDeletedEventNotification": (
        "stripe.events._v2_billing_contract_term_deleted_event",
        False,
    ),
    "V2BillingContractTermPricingOverrideEndedEvent": (
        "stripe.events._v2_billing_contract_term_pricing_override_ended_event",
        False,
    ),
    "V2BillingContractTermPricingOverrideEndedEventNotification": (
        "stripe.events._v2_billing_contract_term_pricing_override_ended_event",
        False,
    ),
    "V2BillingContractTermPricingOverrideStartedEvent": (
        "stripe.events._v2_billing_contract_term_pricing_override_started_event",
        False,
    ),
    "V2BillingContractTermPricingOverrideStartedEventNotification": (
        "stripe.events._v2_billing_contract_term_pricing_override_started_event",
        False,
    ),
    "V2BillingContractTermRecurringPriceEndedEvent": (
        "stripe.events._v2_billing_contract_term_recurring_price_ended_event",
        False,
    ),
    "V2BillingContractTermRecurringPriceEndedEventNotification": (
        "stripe.events._v2_billing_contract_term_recurring_price_ended_event",
        False,
    ),
    "V2BillingContractTermRecurringPriceStartedEvent": (
        "stripe.events._v2_billing_contract_term_recurring_price_started_event",
        False,
    ),
    "V2BillingContractTermRecurringPriceStartedEventNotification": (
        "stripe.events._v2_billing_contract_term_recurring_price_started_event",
        False,
    ),
    "V2BillingContractTermScheduledFeeServicePeriodEndedEvent": (
        "stripe.events._v2_billing_contract_term_scheduled_fee_service_period_ended_event",
        False,
    ),
    "V2BillingContractTermScheduledFeeServicePeriodEndedEventNotification": (
        "stripe.events._v2_billing_contract_term_scheduled_fee_service_period_ended_event",
        False,
    ),
    "V2BillingContractTermScheduledFeeServicePeriodStartedEvent": (
        "stripe.events._v2_billing_contract_term_scheduled_fee_service_period_started_event",
        False,
    ),
    "V2BillingContractTermScheduledFeeServicePeriodStartedEventNotification": (
        "stripe.events._v2_billing_contract_term_scheduled_fee_service_period_started_event",
        False,
    ),
    "V2BillingContractTermUpdatedEvent": (
        "stripe.events._v2_billing_contract_term_updated_event",
        False,
    ),
    "V2BillingContractTermUpdatedEventNotification": (
        "stripe.events._v2_billing_contract_term_updated_event",
        False,
    ),
    "V2BillingContractUpdatedEvent": (
        "stripe.events._v2_billing_contract_updated_event",
        False,
    ),
    "V2BillingContractUpdatedEventNotification": (
        "stripe.events._v2_billing_contract_updated_event",
        False,
    ),
    "V2BillingLicenseFeeCreatedEvent": (
        "stripe.events._v2_billing_license_fee_created_event",
        False,
    ),
    "V2BillingLicenseFeeCreatedEventNotification": (
        "stripe.events._v2_billing_license_fee_created_event",
        False,
    ),
    "V2BillingLicenseFeeUpdatedEvent": (
        "stripe.events._v2_billing_license_fee_updated_event",
        False,
    ),
    "V2BillingLicenseFeeUpdatedEventNotification": (
        "stripe.events._v2_billing_license_fee_updated_event",
        False,
    ),
    "V2BillingLicenseFeeVersionCreatedEvent": (
        "stripe.events._v2_billing_license_fee_version_created_event",
        False,
    ),
    "V2BillingLicenseFeeVersionCreatedEventNotification": (
        "stripe.events._v2_billing_license_fee_version_created_event",
        False,
    ),
    "V2BillingLicensedItemCreatedEvent": (
        "stripe.events._v2_billing_licensed_item_created_event",
        False,
    ),
    "V2BillingLicensedItemCreatedEventNotification": (
        "stripe.events._v2_billing_licensed_item_created_event",
        False,
    ),
    "V2BillingLicensedItemUpdatedEvent": (
        "stripe.events._v2_billing_licensed_item_updated_event",
        False,
    ),
    "V2BillingLicensedItemUpdatedEventNotification": (
        "stripe.events._v2_billing_licensed_item_updated_event",
        False,
    ),
    "V2BillingMeteredItemCreatedEvent": (
        "stripe.events._v2_billing_metered_item_created_event",
        False,
    ),
    "V2BillingMeteredItemCreatedEventNotification": (
        "stripe.events._v2_billing_metered_item_created_event",
        False,
    ),
    "V2BillingMeteredItemUpdatedEvent": (
        "stripe.events._v2_billing_metered_item_updated_event",
        False,
    ),
    "V2BillingMeteredItemUpdatedEventNotification": (
        "stripe.events._v2_billing_metered_item_updated_event",
        False,
    ),
    "V2BillingPricingPlanComponentCreatedEvent": (
        "stripe.events._v2_billing_pricing_plan_component_created_event",
        False,
    ),
    "V2BillingPricingPlanComponentCreatedEventNotification": (
        "stripe.events._v2_billing_pricing_plan_component_created_event",
        False,
    ),
    "V2BillingPricingPlanComponentUpdatedEvent": (
        "stripe.events._v2_billing_pricing_plan_component_updated_event",
        False,
    ),
    "V2BillingPricingPlanComponentUpdatedEventNotification": (
        "stripe.events._v2_billing_pricing_plan_component_updated_event",
        False,
    ),
    "V2BillingPricingPlanCreatedEvent": (
        "stripe.events._v2_billing_pricing_plan_created_event",
        False,
    ),
    "V2BillingPricingPlanCreatedEventNotification": (
        "stripe.events._v2_billing_pricing_plan_created_event",
        False,
    ),
    "V2BillingPricingPlanSubscriptionCollectionAwaitingCustomerActionEvent": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_awaiting_customer_action_event",
        False,
    ),
    "V2BillingPricingPlanSubscriptionCollectionAwaitingCustomerActionEventNotification": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_awaiting_customer_action_event",
        False,
    ),
    "V2BillingPricingPlanSubscriptionCollectionCurrentEvent": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_current_event",
        False,
    ),
    "V2BillingPricingPlanSubscriptionCollectionCurrentEventNotification": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_current_event",
        False,
    ),
    "V2BillingPricingPlanSubscriptionCollectionPastDueEvent": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_past_due_event",
        False,
    ),
    "V2BillingPricingPlanSubscriptionCollectionPastDueEventNotification": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_past_due_event",
        False,
    ),
    "V2BillingPricingPlanSubscriptionCollectionPausedEvent": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_paused_event",
        False,
    ),
    "V2BillingPricingPlanSubscriptionCollectionPausedEventNotification": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_paused_event",
        False,
    ),
    "V2BillingPricingPlanSubscriptionCollectionUnpaidEvent": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_unpaid_event",
        False,
    ),
    "V2BillingPricingPlanSubscriptionCollectionUnpaidEventNotification": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_unpaid_event",
        False,
    ),
    "V2BillingPricingPlanSubscriptionServicingActivatedEvent": (
        "stripe.events._v2_billing_pricing_plan_subscription_servicing_activated_event",
        False,
    ),
    "V2BillingPricingPlanSubscriptionServicingActivatedEventNotification": (
        "stripe.events._v2_billing_pricing_plan_subscription_servicing_activated_event",
        False,
    ),
    "V2BillingPricingPlanSubscriptionServicingCanceledEvent": (
        "stripe.events._v2_billing_pricing_plan_subscription_servicing_canceled_event",
        False,
    ),
    "V2BillingPricingPlanSubscriptionServicingCanceledEventNotification": (
        "stripe.events._v2_billing_pricing_plan_subscription_servicing_canceled_event",
        False,
    ),
    "V2BillingPricingPlanSubscriptionServicingPausedEvent": (
        "stripe.events._v2_billing_pricing_plan_subscription_servicing_paused_event",
        False,
    ),
    "V2BillingPricingPlanSubscriptionServicingPausedEventNotification": (
        "stripe.events._v2_billing_pricing_plan_subscription_servicing_paused_event",
        False,
    ),
    "V2BillingPricingPlanUpdatedEvent": (
        "stripe.events._v2_billing_pricing_plan_updated_event",
        False,
    ),
    "V2BillingPricingPlanUpdatedEventNotification": (
        "stripe.events._v2_billing_pricing_plan_updated_event",
        False,
    ),
    "V2BillingPricingPlanVersionCreatedEvent": (
        "stripe.events._v2_billing_pricing_plan_version_created_event",
        False,
    ),
    "V2BillingPricingPlanVersionCreatedEventNotification": (
        "stripe.events._v2_billing_pricing_plan_version_created_event",
        False,
    ),
    "V2BillingRateCardCreatedEvent": (
        "stripe.events._v2_billing_rate_card_created_event",
        False,
    ),
    "V2BillingRateCardCreatedEventNotification": (
        "stripe.events._v2_billing_rate_card_created_event",
        False,
    ),
    "V2BillingRateCardCustomPricingUnitOverageRateCreatedEvent": (
        "stripe.events._v2_billing_rate_card_custom_pricing_unit_overage_rate_created_event",
        False,
    ),
    "V2BillingRateCardCustomPricingUnitOverageRateCreatedEventNotification": (
        "stripe.events._v2_billing_rate_card_custom_pricing_unit_overage_rate_created_event",
        False,
    ),
    "V2BillingRateCardRateCreatedEvent": (
        "stripe.events._v2_billing_rate_card_rate_created_event",
        False,
    ),
    "V2BillingRateCardRateCreatedEventNotification": (
        "stripe.events._v2_billing_rate_card_rate_created_event",
        False,
    ),
    "V2BillingRateCardSubscriptionActivatedEvent": (
        "stripe.events._v2_billing_rate_card_subscription_activated_event",
        False,
    ),
    "V2BillingRateCardSubscriptionActivatedEventNotification": (
        "stripe.events._v2_billing_rate_card_subscription_activated_event",
        False,
    ),
    "V2BillingRateCardSubscriptionCanceledEvent": (
        "stripe.events._v2_billing_rate_card_subscription_canceled_event",
        False,
    ),
    "V2BillingRateCardSubscriptionCanceledEventNotification": (
        "stripe.events._v2_billing_rate_card_subscription_canceled_event",
        False,
    ),
    "V2BillingRateCardSubscriptionCollectionAwaitingCustomerActionEvent": (
        "stripe.events._v2_billing_rate_card_subscription_collection_awaiting_customer_action_event",
        False,
    ),
    "V2BillingRateCardSubscriptionCollectionAwaitingCustomerActionEventNotification": (
        "stripe.events._v2_billing_rate_card_subscription_collection_awaiting_customer_action_event",
        False,
    ),
    "V2BillingRateCardSubscriptionCollectionCurrentEvent": (
        "stripe.events._v2_billing_rate_card_subscription_collection_current_event",
        False,
    ),
    "V2BillingRateCardSubscriptionCollectionCurrentEventNotification": (
        "stripe.events._v2_billing_rate_card_subscription_collection_current_event",
        False,
    ),
    "V2BillingRateCardSubscriptionCollectionPastDueEvent": (
        "stripe.events._v2_billing_rate_card_subscription_collection_past_due_event",
        False,
    ),
    "V2BillingRateCardSubscriptionCollectionPastDueEventNotification": (
        "stripe.events._v2_billing_rate_card_subscription_collection_past_due_event",
        False,
    ),
    "V2BillingRateCardSubscriptionCollectionPausedEvent": (
        "stripe.events._v2_billing_rate_card_subscription_collection_paused_event",
        False,
    ),
    "V2BillingRateCardSubscriptionCollectionPausedEventNotification": (
        "stripe.events._v2_billing_rate_card_subscription_collection_paused_event",
        False,
    ),
    "V2BillingRateCardSubscriptionCollectionUnpaidEvent": (
        "stripe.events._v2_billing_rate_card_subscription_collection_unpaid_event",
        False,
    ),
    "V2BillingRateCardSubscriptionCollectionUnpaidEventNotification": (
        "stripe.events._v2_billing_rate_card_subscription_collection_unpaid_event",
        False,
    ),
    "V2BillingRateCardSubscriptionServicingActivatedEvent": (
        "stripe.events._v2_billing_rate_card_subscription_servicing_activated_event",
        False,
    ),
    "V2BillingRateCardSubscriptionServicingActivatedEventNotification": (
        "stripe.events._v2_billing_rate_card_subscription_servicing_activated_event",
        False,
    ),
    "V2BillingRateCardSubscriptionServicingCanceledEvent": (
        "stripe.events._v2_billing_rate_card_subscription_servicing_canceled_event",
        False,
    ),
    "V2BillingRateCardSubscriptionServicingCanceledEventNotification": (
        "stripe.events._v2_billing_rate_card_subscription_servicing_canceled_event",
        False,
    ),
    "V2BillingRateCardSubscriptionServicingPausedEvent": (
        "stripe.events._v2_billing_rate_card_subscription_servicing_paused_event",
        False,
    ),
    "V2BillingRateCardSubscriptionServicingPausedEventNotification": (
        "stripe.events._v2_billing_rate_card_subscription_servicing_paused_event",
        False,
    ),
    "V2BillingRateCardUpdatedEvent": (
        "stripe.events._v2_billing_rate_card_updated_event",
        False,
    ),
    "V2BillingRateCardUpdatedEventNotification": (
        "stripe.events._v2_billing_rate_card_updated_event",
        False,
    ),
    "V2BillingRateCardVersionCreatedEvent": (
        "stripe.events._v2_billing_rate_card_version_created_event",
        False,
    ),
    "V2BillingRateCardVersionCreatedEventNotification": (
        "stripe.events._v2_billing_rate_card_version_created_event",
        False,
    ),
    "V2CommerceProductCatalogImportsFailedEvent": (
        "stripe.events._v2_commerce_product_catalog_imports_failed_event",
        False,
    ),
    "V2CommerceProductCatalogImportsFailedEventNotification": (
        "stripe.events._v2_commerce_product_catalog_imports_failed_event",
        False,
    ),
    "V2CommerceProductCatalogImportsProcessingEvent": (
        "stripe.events._v2_commerce_product_catalog_imports_processing_event",
        False,
    ),
    "V2CommerceProductCatalogImportsProcessingEventNotification": (
        "stripe.events._v2_commerce_product_catalog_imports_processing_event",
        False,
    ),
    "V2CommerceProductCatalogImportsSucceededEvent": (
        "stripe.events._v2_commerce_product_catalog_imports_succeeded_event",
        False,
    ),
    "V2CommerceProductCatalogImportsSucceededEventNotification": (
        "stripe.events._v2_commerce_product_catalog_imports_succeeded_event",
        False,
    ),
    "V2CommerceProductCatalogImportsSucceededWithErrorsEvent": (
        "stripe.events._v2_commerce_product_catalog_imports_succeeded_with_errors_event",
        False,
    ),
    "V2CommerceProductCatalogImportsSucceededWithErrorsEventNotification": (
        "stripe.events._v2_commerce_product_catalog_imports_succeeded_with_errors_event",
        False,
    ),
    "V2CoreAccountClosedEvent": (
        "stripe.events._v2_core_account_closed_event",
        False,
    ),
    "V2CoreAccountClosedEventNotification": (
        "stripe.events._v2_core_account_closed_event",
        False,
    ),
    "V2CoreAccountConnectedEvent": (
        "stripe.events._v2_core_account_connected_event",
        False,
    ),
    "V2CoreAccountConnectedEventNotification": (
        "stripe.events._v2_core_account_connected_event",
        False,
    ),
    "V2CoreAccountCreatedEvent": (
        "stripe.events._v2_core_account_created_event",
        False,
    ),
    "V2CoreAccountCreatedEventNotification": (
        "stripe.events._v2_core_account_created_event",
        False,
    ),
    "V2CoreAccountDisconnectedEvent": (
        "stripe.events._v2_core_account_disconnected_event",
        False,
    ),
    "V2CoreAccountDisconnectedEventNotification": (
        "stripe.events._v2_core_account_disconnected_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationCardCreatorCapabilityStatusUpdatedEvent": (
        "stripe.events._v2_core_account_including_configuration_card_creator_capability_status_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationCardCreatorCapabilityStatusUpdatedEventNotification": (
        "stripe.events._v2_core_account_including_configuration_card_creator_capability_status_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationCardCreatorUpdatedEvent": (
        "stripe.events._v2_core_account_including_configuration_card_creator_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationCardCreatorUpdatedEventNotification": (
        "stripe.events._v2_core_account_including_configuration_card_creator_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationCustomerCapabilityStatusUpdatedEvent": (
        "stripe.events._v2_core_account_including_configuration_customer_capability_status_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationCustomerCapabilityStatusUpdatedEventNotification": (
        "stripe.events._v2_core_account_including_configuration_customer_capability_status_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationCustomerUpdatedEvent": (
        "stripe.events._v2_core_account_including_configuration_customer_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationCustomerUpdatedEventNotification": (
        "stripe.events._v2_core_account_including_configuration_customer_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent": (
        "stripe.events._v2_core_account_including_configuration_merchant_capability_status_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEventNotification": (
        "stripe.events._v2_core_account_including_configuration_merchant_capability_status_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationMerchantUpdatedEvent": (
        "stripe.events._v2_core_account_including_configuration_merchant_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationMerchantUpdatedEventNotification": (
        "stripe.events._v2_core_account_including_configuration_merchant_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEvent": (
        "stripe.events._v2_core_account_including_configuration_money_manager_capability_status_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEventNotification": (
        "stripe.events._v2_core_account_including_configuration_money_manager_capability_status_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationMoneyManagerUpdatedEvent": (
        "stripe.events._v2_core_account_including_configuration_money_manager_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationMoneyManagerUpdatedEventNotification": (
        "stripe.events._v2_core_account_including_configuration_money_manager_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEvent": (
        "stripe.events._v2_core_account_including_configuration_recipient_capability_status_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEventNotification": (
        "stripe.events._v2_core_account_including_configuration_recipient_capability_status_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationRecipientUpdatedEvent": (
        "stripe.events._v2_core_account_including_configuration_recipient_updated_event",
        False,
    ),
    "V2CoreAccountIncludingConfigurationRecipientUpdatedEventNotification": (
        "stripe.events._v2_core_account_including_configuration_recipient_updated_event",
        False,
    ),
    "V2CoreAccountIncludingDefaultsUpdatedEvent": (
        "stripe.events._v2_core_account_including_defaults_updated_event",
        False,
    ),
    "V2CoreAccountIncludingDefaultsUpdatedEventNotification": (
        "stripe.events._v2_core_account_including_defaults_updated_event",
        False,
    ),
    "V2CoreAccountIncludingFutureRequirementsUpdatedEvent": (
        "stripe.events._v2_core_account_including_future_requirements_updated_event",
        False,
    ),
    "V2CoreAccountIncludingFutureRequirementsUpdatedEventNotification": (
        "stripe.events._v2_core_account_including_future_requirements_updated_event",
        False,
    ),
    "V2CoreAccountIncludingIdentityUpdatedEvent": (
        "stripe.events._v2_core_account_including_identity_updated_event",
        False,
    ),
    "V2CoreAccountIncludingIdentityUpdatedEventNotification": (
        "stripe.events._v2_core_account_including_identity_updated_event",
        False,
    ),
    "V2CoreAccountIncludingRequirementsUpdatedEvent": (
        "stripe.events._v2_core_account_including_requirements_updated_event",
        False,
    ),
    "V2CoreAccountIncludingRequirementsUpdatedEventNotification": (
        "stripe.events._v2_core_account_including_requirements_updated_event",
        False,
    ),
    "V2CoreAccountLinkReturnedEvent": (
        "stripe.events._v2_core_account_link_returned_event",
        False,
    ),
    "V2CoreAccountLinkReturnedEventNotification": (
        "stripe.events._v2_core_account_link_returned_event",
        False,
    ),
    "V2CoreAccountMergeCreatedEvent": (
        "stripe.events._v2_core_account_merge_created_event",
        False,
    ),
    "V2CoreAccountMergeCreatedEventNotification": (
        "stripe.events._v2_core_account_merge_created_event",
        False,
    ),
    "V2CoreAccountMergeFailedEvent": (
        "stripe.events._v2_core_account_merge_failed_event",
        False,
    ),
    "V2CoreAccountMergeFailedEventNotification": (
        "stripe.events._v2_core_account_merge_failed_event",
        False,
    ),
    "V2CoreAccountMergePendingEvent": (
        "stripe.events._v2_core_account_merge_pending_event",
        False,
    ),
    "V2CoreAccountMergePendingEventNotification": (
        "stripe.events._v2_core_account_merge_pending_event",
        False,
    ),
    "V2CoreAccountMergeRevertedEvent": (
        "stripe.events._v2_core_account_merge_reverted_event",
        False,
    ),
    "V2CoreAccountMergeRevertedEventNotification": (
        "stripe.events._v2_core_account_merge_reverted_event",
        False,
    ),
    "V2CoreAccountMergeSucceededEvent": (
        "stripe.events._v2_core_account_merge_succeeded_event",
        False,
    ),
    "V2CoreAccountMergeSucceededEventNotification": (
        "stripe.events._v2_core_account_merge_succeeded_event",
        False,
    ),
    "V2CoreAccountMergeUpdatedEvent": (
        "stripe.events._v2_core_account_merge_updated_event",
        False,
    ),
    "V2CoreAccountMergeUpdatedEventNotification": (
        "stripe.events._v2_core_account_merge_updated_event",
        False,
    ),
    "V2CoreAccountPersonCreatedEvent": (
        "stripe.events._v2_core_account_person_created_event",
        False,
    ),
    "V2CoreAccountPersonCreatedEventNotification": (
        "stripe.events._v2_core_account_person_created_event",
        False,
    ),
    "V2CoreAccountPersonDeletedEvent": (
        "stripe.events._v2_core_account_person_deleted_event",
        False,
    ),
    "V2CoreAccountPersonDeletedEventNotification": (
        "stripe.events._v2_core_account_person_deleted_event",
        False,
    ),
    "V2CoreAccountPersonUpdatedEvent": (
        "stripe.events._v2_core_account_person_updated_event",
        False,
    ),
    "V2CoreAccountPersonUpdatedEventNotification": (
        "stripe.events._v2_core_account_person_updated_event",
        False,
    ),
    "V2CoreAccountSignalsFraudulentWebsiteReadyEvent": (
        "stripe.events._v2_core_account_signals_fraudulent_website_ready_event",
        False,
    ),
    "V2CoreAccountSignalsFraudulentWebsiteReadyEventNotification": (
        "stripe.events._v2_core_account_signals_fraudulent_website_ready_event",
        False,
    ),
    "V2CoreAccountUpdatedEvent": (
        "stripe.events._v2_core_account_updated_event",
        False,
    ),
    "V2CoreAccountUpdatedEventNotification": (
        "stripe.events._v2_core_account_updated_event",
        False,
    ),
    "V2CoreApprovalRequestApprovedEvent": (
        "stripe.events._v2_core_approval_request_approved_event",
        False,
    ),
    "V2CoreApprovalRequestApprovedEventNotification": (
        "stripe.events._v2_core_approval_request_approved_event",
        False,
    ),
    "V2CoreApprovalRequestCanceledEvent": (
        "stripe.events._v2_core_approval_request_canceled_event",
        False,
    ),
    "V2CoreApprovalRequestCanceledEventNotification": (
        "stripe.events._v2_core_approval_request_canceled_event",
        False,
    ),
    "V2CoreApprovalRequestCreatedEvent": (
        "stripe.events._v2_core_approval_request_created_event",
        False,
    ),
    "V2CoreApprovalRequestCreatedEventNotification": (
        "stripe.events._v2_core_approval_request_created_event",
        False,
    ),
    "V2CoreApprovalRequestExpiredEvent": (
        "stripe.events._v2_core_approval_request_expired_event",
        False,
    ),
    "V2CoreApprovalRequestExpiredEventNotification": (
        "stripe.events._v2_core_approval_request_expired_event",
        False,
    ),
    "V2CoreApprovalRequestFailedEvent": (
        "stripe.events._v2_core_approval_request_failed_event",
        False,
    ),
    "V2CoreApprovalRequestFailedEventNotification": (
        "stripe.events._v2_core_approval_request_failed_event",
        False,
    ),
    "V2CoreApprovalRequestRejectedEvent": (
        "stripe.events._v2_core_approval_request_rejected_event",
        False,
    ),
    "V2CoreApprovalRequestRejectedEventNotification": (
        "stripe.events._v2_core_approval_request_rejected_event",
        False,
    ),
    "V2CoreApprovalRequestSucceededEvent": (
        "stripe.events._v2_core_approval_request_succeeded_event",
        False,
    ),
    "V2CoreApprovalRequestSucceededEventNotification": (
        "stripe.events._v2_core_approval_request_succeeded_event",
        False,
    ),
    "V2CoreBatchJobBatchFailedEvent": (
        "stripe.events._v2_core_batch_job_batch_failed_event",
        False,
    ),
    "V2CoreBatchJobBatchFailedEventNotification": (
        "stripe.events._v2_core_batch_job_batch_failed_event",
        False,
    ),
    "V2CoreBatchJobCanceledEvent": (
        "stripe.events._v2_core_batch_job_canceled_event",
        False,
    ),
    "V2CoreBatchJobCanceledEventNotification": (
        "stripe.events._v2_core_batch_job_canceled_event",
        False,
    ),
    "V2CoreBatchJobCompletedEvent": (
        "stripe.events._v2_core_batch_job_completed_event",
        False,
    ),
    "V2CoreBatchJobCompletedEventNotification": (
        "stripe.events._v2_core_batch_job_completed_event",
        False,
    ),
    "V2CoreBatchJobCreatedEvent": (
        "stripe.events._v2_core_batch_job_created_event",
        False,
    ),
    "V2CoreBatchJobCreatedEventNotification": (
        "stripe.events._v2_core_batch_job_created_event",
        False,
    ),
    "V2CoreBatchJobReadyForUploadEvent": (
        "stripe.events._v2_core_batch_job_ready_for_upload_event",
        False,
    ),
    "V2CoreBatchJobReadyForUploadEventNotification": (
        "stripe.events._v2_core_batch_job_ready_for_upload_event",
        False,
    ),
    "V2CoreBatchJobTimeoutEvent": (
        "stripe.events._v2_core_batch_job_timeout_event",
        False,
    ),
    "V2CoreBatchJobTimeoutEventNotification": (
        "stripe.events._v2_core_batch_job_timeout_event",
        False,
    ),
    "V2CoreBatchJobUpdatedEvent": (
        "stripe.events._v2_core_batch_job_updated_event",
        False,
    ),
    "V2CoreBatchJobUpdatedEventNotification": (
        "stripe.events._v2_core_batch_job_updated_event",
        False,
    ),
    "V2CoreBatchJobUploadTimeoutEvent": (
        "stripe.events._v2_core_batch_job_upload_timeout_event",
        False,
    ),
    "V2CoreBatchJobUploadTimeoutEventNotification": (
        "stripe.events._v2_core_batch_job_upload_timeout_event",
        False,
    ),
    "V2CoreBatchJobValidatingEvent": (
        "stripe.events._v2_core_batch_job_validating_event",
        False,
    ),
    "V2CoreBatchJobValidatingEventNotification": (
        "stripe.events._v2_core_batch_job_validating_event",
        False,
    ),
    "V2CoreBatchJobValidationFailedEvent": (
        "stripe.events._v2_core_batch_job_validation_failed_event",
        False,
    ),
    "V2CoreBatchJobValidationFailedEventNotification": (
        "stripe.events._v2_core_batch_job_validation_failed_event",
        False,
    ),
    "V2CoreClaimableSandboxClaimedEvent": (
        "stripe.events._v2_core_claimable_sandbox_claimed_event",
        False,
    ),
    "V2CoreClaimableSandboxClaimedEventNotification": (
        "stripe.events._v2_core_claimable_sandbox_claimed_event",
        False,
    ),
    "V2CoreClaimableSandboxCreatedEvent": (
        "stripe.events._v2_core_claimable_sandbox_created_event",
        False,
    ),
    "V2CoreClaimableSandboxCreatedEventNotification": (
        "stripe.events._v2_core_claimable_sandbox_created_event",
        False,
    ),
    "V2CoreClaimableSandboxExpiredEvent": (
        "stripe.events._v2_core_claimable_sandbox_expired_event",
        False,
    ),
    "V2CoreClaimableSandboxExpiredEventNotification": (
        "stripe.events._v2_core_claimable_sandbox_expired_event",
        False,
    ),
    "V2CoreClaimableSandboxExpiringEvent": (
        "stripe.events._v2_core_claimable_sandbox_expiring_event",
        False,
    ),
    "V2CoreClaimableSandboxExpiringEventNotification": (
        "stripe.events._v2_core_claimable_sandbox_expiring_event",
        False,
    ),
    "V2CoreClaimableSandboxUpdatedEvent": (
        "stripe.events._v2_core_claimable_sandbox_updated_event",
        False,
    ),
    "V2CoreClaimableSandboxUpdatedEventNotification": (
        "stripe.events._v2_core_claimable_sandbox_updated_event",
        False,
    ),
    "V2CoreEventDestinationPingEvent": (
        "stripe.events._v2_core_event_destination_ping_event",
        False,
    ),
    "V2CoreEventDestinationPingEventNotification": (
        "stripe.events._v2_core_event_destination_ping_event",
        False,
    ),
    "V2CoreHealthApiErrorFiringEvent": (
        "stripe.events._v2_core_health_api_error_firing_event",
        False,
    ),
    "V2CoreHealthApiErrorFiringEventNotification": (
        "stripe.events._v2_core_health_api_error_firing_event",
        False,
    ),
    "V2CoreHealthApiErrorResolvedEvent": (
        "stripe.events._v2_core_health_api_error_resolved_event",
        False,
    ),
    "V2CoreHealthApiErrorResolvedEventNotification": (
        "stripe.events._v2_core_health_api_error_resolved_event",
        False,
    ),
    "V2CoreHealthApiLatencyFiringEvent": (
        "stripe.events._v2_core_health_api_latency_firing_event",
        False,
    ),
    "V2CoreHealthApiLatencyFiringEventNotification": (
        "stripe.events._v2_core_health_api_latency_firing_event",
        False,
    ),
    "V2CoreHealthApiLatencyResolvedEvent": (
        "stripe.events._v2_core_health_api_latency_resolved_event",
        False,
    ),
    "V2CoreHealthApiLatencyResolvedEventNotification": (
        "stripe.events._v2_core_health_api_latency_resolved_event",
        False,
    ),
    "V2CoreHealthAuthorizationRateDropFiringEvent": (
        "stripe.events._v2_core_health_authorization_rate_drop_firing_event",
        False,
    ),
    "V2CoreHealthAuthorizationRateDropFiringEventNotification": (
        "stripe.events._v2_core_health_authorization_rate_drop_firing_event",
        False,
    ),
    "V2CoreHealthAuthorizationRateDropResolvedEvent": (
        "stripe.events._v2_core_health_authorization_rate_drop_resolved_event",
        False,
    ),
    "V2CoreHealthAuthorizationRateDropResolvedEventNotification": (
        "stripe.events._v2_core_health_authorization_rate_drop_resolved_event",
        False,
    ),
    "V2CoreHealthCustomPaymentMethodAdapterDegradedFiringEvent": (
        "stripe.events._v2_core_health_custom_payment_method_adapter_degraded_firing_event",
        False,
    ),
    "V2CoreHealthCustomPaymentMethodAdapterDegradedFiringEventNotification": (
        "stripe.events._v2_core_health_custom_payment_method_adapter_degraded_firing_event",
        False,
    ),
    "V2CoreHealthCustomPaymentMethodAdapterDegradedResolvedEvent": (
        "stripe.events._v2_core_health_custom_payment_method_adapter_degraded_resolved_event",
        False,
    ),
    "V2CoreHealthCustomPaymentMethodAdapterDegradedResolvedEventNotification": (
        "stripe.events._v2_core_health_custom_payment_method_adapter_degraded_resolved_event",
        False,
    ),
    "V2CoreHealthElementsErrorFiringEvent": (
        "stripe.events._v2_core_health_elements_error_firing_event",
        False,
    ),
    "V2CoreHealthElementsErrorFiringEventNotification": (
        "stripe.events._v2_core_health_elements_error_firing_event",
        False,
    ),
    "V2CoreHealthElementsErrorResolvedEvent": (
        "stripe.events._v2_core_health_elements_error_resolved_event",
        False,
    ),
    "V2CoreHealthElementsErrorResolvedEventNotification": (
        "stripe.events._v2_core_health_elements_error_resolved_event",
        False,
    ),
    "V2CoreHealthEventGenerationFailureResolvedEvent": (
        "stripe.events._v2_core_health_event_generation_failure_resolved_event",
        False,
    ),
    "V2CoreHealthEventGenerationFailureResolvedEventNotification": (
        "stripe.events._v2_core_health_event_generation_failure_resolved_event",
        False,
    ),
    "V2CoreHealthFraudRateIncreasedEvent": (
        "stripe.events._v2_core_health_fraud_rate_increased_event",
        False,
    ),
    "V2CoreHealthFraudRateIncreasedEventNotification": (
        "stripe.events._v2_core_health_fraud_rate_increased_event",
        False,
    ),
    "V2CoreHealthInvoiceCountDroppedFiringEvent": (
        "stripe.events._v2_core_health_invoice_count_dropped_firing_event",
        False,
    ),
    "V2CoreHealthInvoiceCountDroppedFiringEventNotification": (
        "stripe.events._v2_core_health_invoice_count_dropped_firing_event",
        False,
    ),
    "V2CoreHealthInvoiceCountDroppedResolvedEvent": (
        "stripe.events._v2_core_health_invoice_count_dropped_resolved_event",
        False,
    ),
    "V2CoreHealthInvoiceCountDroppedResolvedEventNotification": (
        "stripe.events._v2_core_health_invoice_count_dropped_resolved_event",
        False,
    ),
    "V2CoreHealthIssuingAuthorizationRequestErrorsFiringEvent": (
        "stripe.events._v2_core_health_issuing_authorization_request_errors_firing_event",
        False,
    ),
    "V2CoreHealthIssuingAuthorizationRequestErrorsFiringEventNotification": (
        "stripe.events._v2_core_health_issuing_authorization_request_errors_firing_event",
        False,
    ),
    "V2CoreHealthIssuingAuthorizationRequestErrorsResolvedEvent": (
        "stripe.events._v2_core_health_issuing_authorization_request_errors_resolved_event",
        False,
    ),
    "V2CoreHealthIssuingAuthorizationRequestErrorsResolvedEventNotification": (
        "stripe.events._v2_core_health_issuing_authorization_request_errors_resolved_event",
        False,
    ),
    "V2CoreHealthIssuingAuthorizationRequestTimeoutFiringEvent": (
        "stripe.events._v2_core_health_issuing_authorization_request_timeout_firing_event",
        False,
    ),
    "V2CoreHealthIssuingAuthorizationRequestTimeoutFiringEventNotification": (
        "stripe.events._v2_core_health_issuing_authorization_request_timeout_firing_event",
        False,
    ),
    "V2CoreHealthIssuingAuthorizationRequestTimeoutResolvedEvent": (
        "stripe.events._v2_core_health_issuing_authorization_request_timeout_resolved_event",
        False,
    ),
    "V2CoreHealthIssuingAuthorizationRequestTimeoutResolvedEventNotification": (
        "stripe.events._v2_core_health_issuing_authorization_request_timeout_resolved_event",
        False,
    ),
    "V2CoreHealthMeterEventSummariesDelayedFiringEvent": (
        "stripe.events._v2_core_health_meter_event_summaries_delayed_firing_event",
        False,
    ),
    "V2CoreHealthMeterEventSummariesDelayedFiringEventNotification": (
        "stripe.events._v2_core_health_meter_event_summaries_delayed_firing_event",
        False,
    ),
    "V2CoreHealthMeterEventSummariesDelayedResolvedEvent": (
        "stripe.events._v2_core_health_meter_event_summaries_delayed_resolved_event",
        False,
    ),
    "V2CoreHealthMeterEventSummariesDelayedResolvedEventNotification": (
        "stripe.events._v2_core_health_meter_event_summaries_delayed_resolved_event",
        False,
    ),
    "V2CoreHealthMetronomeNotificationLatencyFiringEvent": (
        "stripe.events._v2_core_health_metronome_notification_latency_firing_event",
        False,
    ),
    "V2CoreHealthMetronomeNotificationLatencyFiringEventNotification": (
        "stripe.events._v2_core_health_metronome_notification_latency_firing_event",
        False,
    ),
    "V2CoreHealthMetronomeNotificationLatencyResolvedEvent": (
        "stripe.events._v2_core_health_metronome_notification_latency_resolved_event",
        False,
    ),
    "V2CoreHealthMetronomeNotificationLatencyResolvedEventNotification": (
        "stripe.events._v2_core_health_metronome_notification_latency_resolved_event",
        False,
    ),
    "V2CoreHealthPaymentMethodErrorFiringEvent": (
        "stripe.events._v2_core_health_payment_method_error_firing_event",
        False,
    ),
    "V2CoreHealthPaymentMethodErrorFiringEventNotification": (
        "stripe.events._v2_core_health_payment_method_error_firing_event",
        False,
    ),
    "V2CoreHealthPaymentMethodErrorResolvedEvent": (
        "stripe.events._v2_core_health_payment_method_error_resolved_event",
        False,
    ),
    "V2CoreHealthPaymentMethodErrorResolvedEventNotification": (
        "stripe.events._v2_core_health_payment_method_error_resolved_event",
        False,
    ),
    "V2CoreHealthPaymentMethodMaintenanceWindowRescheduledEvent": (
        "stripe.events._v2_core_health_payment_method_maintenance_window_rescheduled_event",
        False,
    ),
    "V2CoreHealthPaymentMethodMaintenanceWindowRescheduledEventNotification": (
        "stripe.events._v2_core_health_payment_method_maintenance_window_rescheduled_event",
        False,
    ),
    "V2CoreHealthPaymentMethodMaintenanceWindowScheduledEvent": (
        "stripe.events._v2_core_health_payment_method_maintenance_window_scheduled_event",
        False,
    ),
    "V2CoreHealthPaymentMethodMaintenanceWindowScheduledEventNotification": (
        "stripe.events._v2_core_health_payment_method_maintenance_window_scheduled_event",
        False,
    ),
    "V2CoreHealthSepaDebitDelayedFiringEvent": (
        "stripe.events._v2_core_health_sepa_debit_delayed_firing_event",
        False,
    ),
    "V2CoreHealthSepaDebitDelayedFiringEventNotification": (
        "stripe.events._v2_core_health_sepa_debit_delayed_firing_event",
        False,
    ),
    "V2CoreHealthSepaDebitDelayedResolvedEvent": (
        "stripe.events._v2_core_health_sepa_debit_delayed_resolved_event",
        False,
    ),
    "V2CoreHealthSepaDebitDelayedResolvedEventNotification": (
        "stripe.events._v2_core_health_sepa_debit_delayed_resolved_event",
        False,
    ),
    "V2CoreHealthTrafficVolumeDropFiringEvent": (
        "stripe.events._v2_core_health_traffic_volume_drop_firing_event",
        False,
    ),
    "V2CoreHealthTrafficVolumeDropFiringEventNotification": (
        "stripe.events._v2_core_health_traffic_volume_drop_firing_event",
        False,
    ),
    "V2CoreHealthTrafficVolumeDropResolvedEvent": (
        "stripe.events._v2_core_health_traffic_volume_drop_resolved_event",
        False,
    ),
    "V2CoreHealthTrafficVolumeDropResolvedEventNotification": (
        "stripe.events._v2_core_health_traffic_volume_drop_resolved_event",
        False,
    ),
    "V2CoreHealthWebhookLatencyFiringEvent": (
        "stripe.events._v2_core_health_webhook_latency_firing_event",
        False,
    ),
    "V2CoreHealthWebhookLatencyFiringEventNotification": (
        "stripe.events._v2_core_health_webhook_latency_firing_event",
        False,
    ),
    "V2CoreHealthWebhookLatencyResolvedEvent": (
        "stripe.events._v2_core_health_webhook_latency_resolved_event",
        False,
    ),
    "V2CoreHealthWebhookLatencyResolvedEventNotification": (
        "stripe.events._v2_core_health_webhook_latency_resolved_event",
        False,
    ),
    "V2CoreVaultNetworkTokenActivatedEvent": (
        "stripe.events._v2_core_vault_network_token_activated_event",
        False,
    ),
    "V2CoreVaultNetworkTokenActivatedEventNotification": (
        "stripe.events._v2_core_vault_network_token_activated_event",
        False,
    ),
    "V2CoreVaultNetworkTokenAuthorizationRequirementsChangedEvent": (
        "stripe.events._v2_core_vault_network_token_authorization_requirements_changed_event",
        False,
    ),
    "V2CoreVaultNetworkTokenAuthorizationRequirementsChangedEventNotification": (
        "stripe.events._v2_core_vault_network_token_authorization_requirements_changed_event",
        False,
    ),
    "V2CoreVaultNetworkTokenDeactivatedEvent": (
        "stripe.events._v2_core_vault_network_token_deactivated_event",
        False,
    ),
    "V2CoreVaultNetworkTokenDeactivatedEventNotification": (
        "stripe.events._v2_core_vault_network_token_deactivated_event",
        False,
    ),
    "V2CoreVaultNetworkTokenDetailsUpdatedEvent": (
        "stripe.events._v2_core_vault_network_token_details_updated_event",
        False,
    ),
    "V2CoreVaultNetworkTokenDetailsUpdatedEventNotification": (
        "stripe.events._v2_core_vault_network_token_details_updated_event",
        False,
    ),
    "V2CoreVaultNetworkTokenSuspendedEvent": (
        "stripe.events._v2_core_vault_network_token_suspended_event",
        False,
    ),
    "V2CoreVaultNetworkTokenSuspendedEventNotification": (
        "stripe.events._v2_core_vault_network_token_suspended_event",
        False,
    ),
    "V2CoreVaultNetworkTokenUnderlyingCardUpdatedEvent": (
        "stripe.events._v2_core_vault_network_token_underlying_card_updated_event",
        False,
    ),
    "V2CoreVaultNetworkTokenUnderlyingCardUpdatedEventNotification": (
        "stripe.events._v2_core_vault_network_token_underlying_card_updated_event",
        False,
    ),
    "V2CoreVaultOutboundRouteCreatedEvent": (
        "stripe.events._v2_core_vault_outbound_route_created_event",
        False,
    ),
    "V2CoreVaultOutboundRouteCreatedEventNotification": (
        "stripe.events._v2_core_vault_outbound_route_created_event",
        False,
    ),
    "V2CoreVaultOutboundRouteDeletedEvent": (
        "stripe.events._v2_core_vault_outbound_route_deleted_event",
        False,
    ),
    "V2CoreVaultOutboundRouteDeletedEventNotification": (
        "stripe.events._v2_core_vault_outbound_route_deleted_event",
        False,
    ),
    "V2CoreVaultOutboundRouteUpdatedEvent": (
        "stripe.events._v2_core_vault_outbound_route_updated_event",
        False,
    ),
    "V2CoreVaultOutboundRouteUpdatedEventNotification": (
        "stripe.events._v2_core_vault_outbound_route_updated_event",
        False,
    ),
    "V2DataQueryRunCreatedEvent": (
        "stripe.events._v2_data_query_run_created_event",
        False,
    ),
    "V2DataQueryRunCreatedEventNotification": (
        "stripe.events._v2_data_query_run_created_event",
        False,
    ),
    "V2DataQueryRunFailedEvent": (
        "stripe.events._v2_data_query_run_failed_event",
        False,
    ),
    "V2DataQueryRunFailedEventNotification": (
        "stripe.events._v2_data_query_run_failed_event",
        False,
    ),
    "V2DataQueryRunSucceededEvent": (
        "stripe.events._v2_data_query_run_succeeded_event",
        False,
    ),
    "V2DataQueryRunSucceededEventNotification": (
        "stripe.events._v2_data_query_run_succeeded_event",
        False,
    ),
    "V2DataQueryRunUpdatedEvent": (
        "stripe.events._v2_data_query_run_updated_event",
        False,
    ),
    "V2DataQueryRunUpdatedEventNotification": (
        "stripe.events._v2_data_query_run_updated_event",
        False,
    ),
    "V2DataReportRunCreatedEvent": (
        "stripe.events._v2_data_report_run_created_event",
        False,
    ),
    "V2DataReportRunCreatedEventNotification": (
        "stripe.events._v2_data_report_run_created_event",
        False,
    ),
    "V2DataReportRunFailedEvent": (
        "stripe.events._v2_data_report_run_failed_event",
        False,
    ),
    "V2DataReportRunFailedEventNotification": (
        "stripe.events._v2_data_report_run_failed_event",
        False,
    ),
    "V2DataReportRunSucceededEvent": (
        "stripe.events._v2_data_report_run_succeeded_event",
        False,
    ),
    "V2DataReportRunSucceededEventNotification": (
        "stripe.events._v2_data_report_run_succeeded_event",
        False,
    ),
    "V2DataReportRunUpdatedEvent": (
        "stripe.events._v2_data_report_run_updated_event",
        False,
    ),
    "V2DataReportRunUpdatedEventNotification": (
        "stripe.events._v2_data_report_run_updated_event",
        False,
    ),
    "V2DataReportingQueryRunCreatedEvent": (
        "stripe.events._v2_data_reporting_query_run_created_event",
        False,
    ),
    "V2DataReportingQueryRunCreatedEventNotification": (
        "stripe.events._v2_data_reporting_query_run_created_event",
        False,
    ),
    "V2DataReportingQueryRunFailedEvent": (
        "stripe.events._v2_data_reporting_query_run_failed_event",
        False,
    ),
    "V2DataReportingQueryRunFailedEventNotification": (
        "stripe.events._v2_data_reporting_query_run_failed_event",
        False,
    ),
    "V2DataReportingQueryRunSucceededEvent": (
        "stripe.events._v2_data_reporting_query_run_succeeded_event",
        False,
    ),
    "V2DataReportingQueryRunSucceededEventNotification": (
        "stripe.events._v2_data_reporting_query_run_succeeded_event",
        False,
    ),
    "V2DataReportingQueryRunUpdatedEvent": (
        "stripe.events._v2_data_reporting_query_run_updated_event",
        False,
    ),
    "V2DataReportingQueryRunUpdatedEventNotification": (
        "stripe.events._v2_data_reporting_query_run_updated_event",
        False,
    ),
    "V2ExtendExtensionRunFailedEvent": (
        "stripe.events._v2_extend_extension_run_failed_event",
        False,
    ),
    "V2ExtendExtensionRunFailedEventNotification": (
        "stripe.events._v2_extend_extension_run_failed_event",
        False,
    ),
    "V2ExtendObjectDefinitionCreatedEvent": (
        "stripe.events._v2_extend_object_definition_created_event",
        False,
    ),
    "V2ExtendObjectDefinitionCreatedEventNotification": (
        "stripe.events._v2_extend_object_definition_created_event",
        False,
    ),
    "V2ExtendObjectDefinitionVersionCreatedEvent": (
        "stripe.events._v2_extend_object_definition_version_created_event",
        False,
    ),
    "V2ExtendObjectDefinitionVersionCreatedEventNotification": (
        "stripe.events._v2_extend_object_definition_version_created_event",
        False,
    ),
    "V2ExtendWorkflowRunFailedEvent": (
        "stripe.events._v2_extend_workflow_run_failed_event",
        False,
    ),
    "V2ExtendWorkflowRunFailedEventNotification": (
        "stripe.events._v2_extend_workflow_run_failed_event",
        False,
    ),
    "V2ExtendWorkflowRunStartedEvent": (
        "stripe.events._v2_extend_workflow_run_started_event",
        False,
    ),
    "V2ExtendWorkflowRunStartedEventNotification": (
        "stripe.events._v2_extend_workflow_run_started_event",
        False,
    ),
    "V2ExtendWorkflowRunSucceededEvent": (
        "stripe.events._v2_extend_workflow_run_succeeded_event",
        False,
    ),
    "V2ExtendWorkflowRunSucceededEventNotification": (
        "stripe.events._v2_extend_workflow_run_succeeded_event",
        False,
    ),
    "V2IamApiKeyCreatedEvent": (
        "stripe.events._v2_iam_api_key_created_event",
        False,
    ),
    "V2IamApiKeyCreatedEventNotification": (
        "stripe.events._v2_iam_api_key_created_event",
        False,
    ),
    "V2IamApiKeyDefaultSecretRevealedEvent": (
        "stripe.events._v2_iam_api_key_default_secret_revealed_event",
        False,
    ),
    "V2IamApiKeyDefaultSecretRevealedEventNotification": (
        "stripe.events._v2_iam_api_key_default_secret_revealed_event",
        False,
    ),
    "V2IamApiKeyExpiredEvent": (
        "stripe.events._v2_iam_api_key_expired_event",
        False,
    ),
    "V2IamApiKeyExpiredEventNotification": (
        "stripe.events._v2_iam_api_key_expired_event",
        False,
    ),
    "V2IamApiKeyPermissionsUpdatedEvent": (
        "stripe.events._v2_iam_api_key_permissions_updated_event",
        False,
    ),
    "V2IamApiKeyPermissionsUpdatedEventNotification": (
        "stripe.events._v2_iam_api_key_permissions_updated_event",
        False,
    ),
    "V2IamApiKeyRotatedEvent": (
        "stripe.events._v2_iam_api_key_rotated_event",
        False,
    ),
    "V2IamApiKeyRotatedEventNotification": (
        "stripe.events._v2_iam_api_key_rotated_event",
        False,
    ),
    "V2IamApiKeyUpdatedEvent": (
        "stripe.events._v2_iam_api_key_updated_event",
        False,
    ),
    "V2IamApiKeyUpdatedEventNotification": (
        "stripe.events._v2_iam_api_key_updated_event",
        False,
    ),
    "V2IamStripeAccessGrantApprovedEvent": (
        "stripe.events._v2_iam_stripe_access_grant_approved_event",
        False,
    ),
    "V2IamStripeAccessGrantApprovedEventNotification": (
        "stripe.events._v2_iam_stripe_access_grant_approved_event",
        False,
    ),
    "V2IamStripeAccessGrantCanceledEvent": (
        "stripe.events._v2_iam_stripe_access_grant_canceled_event",
        False,
    ),
    "V2IamStripeAccessGrantCanceledEventNotification": (
        "stripe.events._v2_iam_stripe_access_grant_canceled_event",
        False,
    ),
    "V2IamStripeAccessGrantDeniedEvent": (
        "stripe.events._v2_iam_stripe_access_grant_denied_event",
        False,
    ),
    "V2IamStripeAccessGrantDeniedEventNotification": (
        "stripe.events._v2_iam_stripe_access_grant_denied_event",
        False,
    ),
    "V2IamStripeAccessGrantRemovedEvent": (
        "stripe.events._v2_iam_stripe_access_grant_removed_event",
        False,
    ),
    "V2IamStripeAccessGrantRemovedEventNotification": (
        "stripe.events._v2_iam_stripe_access_grant_removed_event",
        False,
    ),
    "V2IamStripeAccessGrantRequestedEvent": (
        "stripe.events._v2_iam_stripe_access_grant_requested_event",
        False,
    ),
    "V2IamStripeAccessGrantRequestedEventNotification": (
        "stripe.events._v2_iam_stripe_access_grant_requested_event",
        False,
    ),
    "V2IamStripeAccessGrantUpdatedEvent": (
        "stripe.events._v2_iam_stripe_access_grant_updated_event",
        False,
    ),
    "V2IamStripeAccessGrantUpdatedEventNotification": (
        "stripe.events._v2_iam_stripe_access_grant_updated_event",
        False,
    ),
    "V2MoneyManagementAdjustmentCreatedEvent": (
        "stripe.events._v2_money_management_adjustment_created_event",
        False,
    ),
    "V2MoneyManagementAdjustmentCreatedEventNotification": (
        "stripe.events._v2_money_management_adjustment_created_event",
        False,
    ),
    "V2MoneyManagementDebitDisputeFailedEvent": (
        "stripe.events._v2_money_management_debit_dispute_failed_event",
        False,
    ),
    "V2MoneyManagementDebitDisputeFailedEventNotification": (
        "stripe.events._v2_money_management_debit_dispute_failed_event",
        False,
    ),
    "V2MoneyManagementDebitDisputeSubmittedEvent": (
        "stripe.events._v2_money_management_debit_dispute_submitted_event",
        False,
    ),
    "V2MoneyManagementDebitDisputeSubmittedEventNotification": (
        "stripe.events._v2_money_management_debit_dispute_submitted_event",
        False,
    ),
    "V2MoneyManagementDebitDisputeSucceededEvent": (
        "stripe.events._v2_money_management_debit_dispute_succeeded_event",
        False,
    ),
    "V2MoneyManagementDebitDisputeSucceededEventNotification": (
        "stripe.events._v2_money_management_debit_dispute_succeeded_event",
        False,
    ),
    "V2MoneyManagementDisputeAdjustmentCreatedEvent": (
        "stripe.events._v2_money_management_dispute_adjustment_created_event",
        False,
    ),
    "V2MoneyManagementDisputeAdjustmentCreatedEventNotification": (
        "stripe.events._v2_money_management_dispute_adjustment_created_event",
        False,
    ),
    "V2MoneyManagementDisputeCreatedEvent": (
        "stripe.events._v2_money_management_dispute_created_event",
        False,
    ),
    "V2MoneyManagementDisputeCreatedEventNotification": (
        "stripe.events._v2_money_management_dispute_created_event",
        False,
    ),
    "V2MoneyManagementDisputeLostEvent": (
        "stripe.events._v2_money_management_dispute_lost_event",
        False,
    ),
    "V2MoneyManagementDisputeLostEventNotification": (
        "stripe.events._v2_money_management_dispute_lost_event",
        False,
    ),
    "V2MoneyManagementDisputeUpdatedEvent": (
        "stripe.events._v2_money_management_dispute_updated_event",
        False,
    ),
    "V2MoneyManagementDisputeUpdatedEventNotification": (
        "stripe.events._v2_money_management_dispute_updated_event",
        False,
    ),
    "V2MoneyManagementDisputeWonEvent": (
        "stripe.events._v2_money_management_dispute_won_event",
        False,
    ),
    "V2MoneyManagementDisputeWonEventNotification": (
        "stripe.events._v2_money_management_dispute_won_event",
        False,
    ),
    "V2MoneyManagementEarnedCreditSucceededEvent": (
        "stripe.events._v2_money_management_earned_credit_succeeded_event",
        False,
    ),
    "V2MoneyManagementEarnedCreditSucceededEventNotification": (
        "stripe.events._v2_money_management_earned_credit_succeeded_event",
        False,
    ),
    "V2MoneyManagementFinancialAccountCreatedEvent": (
        "stripe.events._v2_money_management_financial_account_created_event",
        False,
    ),
    "V2MoneyManagementFinancialAccountCreatedEventNotification": (
        "stripe.events._v2_money_management_financial_account_created_event",
        False,
    ),
    "V2MoneyManagementFinancialAccountStatementCreatedEvent": (
        "stripe.events._v2_money_management_financial_account_statement_created_event",
        False,
    ),
    "V2MoneyManagementFinancialAccountStatementCreatedEventNotification": (
        "stripe.events._v2_money_management_financial_account_statement_created_event",
        False,
    ),
    "V2MoneyManagementFinancialAccountStatementRestatedEvent": (
        "stripe.events._v2_money_management_financial_account_statement_restated_event",
        False,
    ),
    "V2MoneyManagementFinancialAccountStatementRestatedEventNotification": (
        "stripe.events._v2_money_management_financial_account_statement_restated_event",
        False,
    ),
    "V2MoneyManagementFinancialAccountUpdatedEvent": (
        "stripe.events._v2_money_management_financial_account_updated_event",
        False,
    ),
    "V2MoneyManagementFinancialAccountUpdatedEventNotification": (
        "stripe.events._v2_money_management_financial_account_updated_event",
        False,
    ),
    "V2MoneyManagementFinancialAccountWalletExportCompletedEvent": (
        "stripe.events._v2_money_management_financial_account_wallet_export_completed_event",
        False,
    ),
    "V2MoneyManagementFinancialAccountWalletExportCompletedEventNotification": (
        "stripe.events._v2_money_management_financial_account_wallet_export_completed_event",
        False,
    ),
    "V2MoneyManagementFinancialAccountWalletExportPendingEvent": (
        "stripe.events._v2_money_management_financial_account_wallet_export_pending_event",
        False,
    ),
    "V2MoneyManagementFinancialAccountWalletExportPendingEventNotification": (
        "stripe.events._v2_money_management_financial_account_wallet_export_pending_event",
        False,
    ),
    "V2MoneyManagementFinancialAccountWalletExportReadyEvent": (
        "stripe.events._v2_money_management_financial_account_wallet_export_ready_event",
        False,
    ),
    "V2MoneyManagementFinancialAccountWalletExportReadyEventNotification": (
        "stripe.events._v2_money_management_financial_account_wallet_export_ready_event",
        False,
    ),
    "V2MoneyManagementFinancialAddressActivatedEvent": (
        "stripe.events._v2_money_management_financial_address_activated_event",
        False,
    ),
    "V2MoneyManagementFinancialAddressActivatedEventNotification": (
        "stripe.events._v2_money_management_financial_address_activated_event",
        False,
    ),
    "V2MoneyManagementFinancialAddressFailedEvent": (
        "stripe.events._v2_money_management_financial_address_failed_event",
        False,
    ),
    "V2MoneyManagementFinancialAddressFailedEventNotification": (
        "stripe.events._v2_money_management_financial_address_failed_event",
        False,
    ),
    "V2MoneyManagementFundingIntentCanceledEvent": (
        "stripe.events._v2_money_management_funding_intent_canceled_event",
        False,
    ),
    "V2MoneyManagementFundingIntentCanceledEventNotification": (
        "stripe.events._v2_money_management_funding_intent_canceled_event",
        False,
    ),
    "V2MoneyManagementFundingIntentCreatedEvent": (
        "stripe.events._v2_money_management_funding_intent_created_event",
        False,
    ),
    "V2MoneyManagementFundingIntentCreatedEventNotification": (
        "stripe.events._v2_money_management_funding_intent_created_event",
        False,
    ),
    "V2MoneyManagementFundingIntentProcessingEvent": (
        "stripe.events._v2_money_management_funding_intent_processing_event",
        False,
    ),
    "V2MoneyManagementFundingIntentProcessingEventNotification": (
        "stripe.events._v2_money_management_funding_intent_processing_event",
        False,
    ),
    "V2MoneyManagementFundingIntentRequiresActionEvent": (
        "stripe.events._v2_money_management_funding_intent_requires_action_event",
        False,
    ),
    "V2MoneyManagementFundingIntentRequiresActionEventNotification": (
        "stripe.events._v2_money_management_funding_intent_requires_action_event",
        False,
    ),
    "V2MoneyManagementFundingIntentRequiresConfirmationEvent": (
        "stripe.events._v2_money_management_funding_intent_requires_confirmation_event",
        False,
    ),
    "V2MoneyManagementFundingIntentRequiresConfirmationEventNotification": (
        "stripe.events._v2_money_management_funding_intent_requires_confirmation_event",
        False,
    ),
    "V2MoneyManagementFundingIntentSucceededEvent": (
        "stripe.events._v2_money_management_funding_intent_succeeded_event",
        False,
    ),
    "V2MoneyManagementFundingIntentSucceededEventNotification": (
        "stripe.events._v2_money_management_funding_intent_succeeded_event",
        False,
    ),
    "V2MoneyManagementFundingIntentUpdatedEvent": (
        "stripe.events._v2_money_management_funding_intent_updated_event",
        False,
    ),
    "V2MoneyManagementFundingIntentUpdatedEventNotification": (
        "stripe.events._v2_money_management_funding_intent_updated_event",
        False,
    ),
    "V2MoneyManagementFundingIntentValidatingEvent": (
        "stripe.events._v2_money_management_funding_intent_validating_event",
        False,
    ),
    "V2MoneyManagementFundingIntentValidatingEventNotification": (
        "stripe.events._v2_money_management_funding_intent_validating_event",
        False,
    ),
    "V2MoneyManagementInboundFundingAvailableEvent": (
        "stripe.events._v2_money_management_inbound_funding_available_event",
        False,
    ),
    "V2MoneyManagementInboundFundingAvailableEventNotification": (
        "stripe.events._v2_money_management_inbound_funding_available_event",
        False,
    ),
    "V2MoneyManagementInboundFundingCheckFailedEvent": (
        "stripe.events._v2_money_management_inbound_funding_check_failed_event",
        False,
    ),
    "V2MoneyManagementInboundFundingCheckFailedEventNotification": (
        "stripe.events._v2_money_management_inbound_funding_check_failed_event",
        False,
    ),
    "V2MoneyManagementInboundFundingCheckProcessingEvent": (
        "stripe.events._v2_money_management_inbound_funding_check_processing_event",
        False,
    ),
    "V2MoneyManagementInboundFundingCheckProcessingEventNotification": (
        "stripe.events._v2_money_management_inbound_funding_check_processing_event",
        False,
    ),
    "V2MoneyManagementInboundFundingCheckQueuedEvent": (
        "stripe.events._v2_money_management_inbound_funding_check_queued_event",
        False,
    ),
    "V2MoneyManagementInboundFundingCheckQueuedEventNotification": (
        "stripe.events._v2_money_management_inbound_funding_check_queued_event",
        False,
    ),
    "V2MoneyManagementInboundFundingCheckReturnedEvent": (
        "stripe.events._v2_money_management_inbound_funding_check_returned_event",
        False,
    ),
    "V2MoneyManagementInboundFundingCheckReturnedEventNotification": (
        "stripe.events._v2_money_management_inbound_funding_check_returned_event",
        False,
    ),
    "V2MoneyManagementInboundFundingCheckSucceededEvent": (
        "stripe.events._v2_money_management_inbound_funding_check_succeeded_event",
        False,
    ),
    "V2MoneyManagementInboundFundingCheckSucceededEventNotification": (
        "stripe.events._v2_money_management_inbound_funding_check_succeeded_event",
        False,
    ),
    "V2MoneyManagementInboundFundingCreatedEvent": (
        "stripe.events._v2_money_management_inbound_funding_created_event",
        False,
    ),
    "V2MoneyManagementInboundFundingCreatedEventNotification": (
        "stripe.events._v2_money_management_inbound_funding_created_event",
        False,
    ),
    "V2MoneyManagementInboundFundingUpdatedEvent": (
        "stripe.events._v2_money_management_inbound_funding_updated_event",
        False,
    ),
    "V2MoneyManagementInboundFundingUpdatedEventNotification": (
        "stripe.events._v2_money_management_inbound_funding_updated_event",
        False,
    ),
    "V2MoneyManagementInboundTransferAvailableEvent": (
        "stripe.events._v2_money_management_inbound_transfer_available_event",
        False,
    ),
    "V2MoneyManagementInboundTransferAvailableEventNotification": (
        "stripe.events._v2_money_management_inbound_transfer_available_event",
        False,
    ),
    "V2MoneyManagementInboundTransferBankDebitFailedEvent": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_failed_event",
        False,
    ),
    "V2MoneyManagementInboundTransferBankDebitFailedEventNotification": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_failed_event",
        False,
    ),
    "V2MoneyManagementInboundTransferBankDebitProcessingEvent": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_processing_event",
        False,
    ),
    "V2MoneyManagementInboundTransferBankDebitProcessingEventNotification": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_processing_event",
        False,
    ),
    "V2MoneyManagementInboundTransferBankDebitQueuedEvent": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_queued_event",
        False,
    ),
    "V2MoneyManagementInboundTransferBankDebitQueuedEventNotification": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_queued_event",
        False,
    ),
    "V2MoneyManagementInboundTransferBankDebitReturnedEvent": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_returned_event",
        False,
    ),
    "V2MoneyManagementInboundTransferBankDebitReturnedEventNotification": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_returned_event",
        False,
    ),
    "V2MoneyManagementInboundTransferBankDebitSucceededEvent": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_succeeded_event",
        False,
    ),
    "V2MoneyManagementInboundTransferBankDebitSucceededEventNotification": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_succeeded_event",
        False,
    ),
    "V2MoneyManagementInboundTransferMandateActivatedEvent": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_activated_event",
        False,
    ),
    "V2MoneyManagementInboundTransferMandateActivatedEventNotification": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_activated_event",
        False,
    ),
    "V2MoneyManagementInboundTransferMandateCreatedEvent": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_created_event",
        False,
    ),
    "V2MoneyManagementInboundTransferMandateCreatedEventNotification": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_created_event",
        False,
    ),
    "V2MoneyManagementInboundTransferMandateExpiredEvent": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_expired_event",
        False,
    ),
    "V2MoneyManagementInboundTransferMandateExpiredEventNotification": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_expired_event",
        False,
    ),
    "V2MoneyManagementInboundTransferMandateRefusedEvent": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_refused_event",
        False,
    ),
    "V2MoneyManagementInboundTransferMandateRefusedEventNotification": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_refused_event",
        False,
    ),
    "V2MoneyManagementInboundTransferMandateRevokedEvent": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_revoked_event",
        False,
    ),
    "V2MoneyManagementInboundTransferMandateRevokedEventNotification": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_revoked_event",
        False,
    ),
    "V2MoneyManagementOutboundPaymentCanceledEvent": (
        "stripe.events._v2_money_management_outbound_payment_canceled_event",
        False,
    ),
    "V2MoneyManagementOutboundPaymentCanceledEventNotification": (
        "stripe.events._v2_money_management_outbound_payment_canceled_event",
        False,
    ),
    "V2MoneyManagementOutboundPaymentCreatedEvent": (
        "stripe.events._v2_money_management_outbound_payment_created_event",
        False,
    ),
    "V2MoneyManagementOutboundPaymentCreatedEventNotification": (
        "stripe.events._v2_money_management_outbound_payment_created_event",
        False,
    ),
    "V2MoneyManagementOutboundPaymentFailedEvent": (
        "stripe.events._v2_money_management_outbound_payment_failed_event",
        False,
    ),
    "V2MoneyManagementOutboundPaymentFailedEventNotification": (
        "stripe.events._v2_money_management_outbound_payment_failed_event",
        False,
    ),
    "V2MoneyManagementOutboundPaymentPostedEvent": (
        "stripe.events._v2_money_management_outbound_payment_posted_event",
        False,
    ),
    "V2MoneyManagementOutboundPaymentPostedEventNotification": (
        "stripe.events._v2_money_management_outbound_payment_posted_event",
        False,
    ),
    "V2MoneyManagementOutboundPaymentReturnedEvent": (
        "stripe.events._v2_money_management_outbound_payment_returned_event",
        False,
    ),
    "V2MoneyManagementOutboundPaymentReturnedEventNotification": (
        "stripe.events._v2_money_management_outbound_payment_returned_event",
        False,
    ),
    "V2MoneyManagementOutboundPaymentUnderReviewEvent": (
        "stripe.events._v2_money_management_outbound_payment_under_review_event",
        False,
    ),
    "V2MoneyManagementOutboundPaymentUnderReviewEventNotification": (
        "stripe.events._v2_money_management_outbound_payment_under_review_event",
        False,
    ),
    "V2MoneyManagementOutboundPaymentUpdatedEvent": (
        "stripe.events._v2_money_management_outbound_payment_updated_event",
        False,
    ),
    "V2MoneyManagementOutboundPaymentUpdatedEventNotification": (
        "stripe.events._v2_money_management_outbound_payment_updated_event",
        False,
    ),
    "V2MoneyManagementOutboundTransferCanceledEvent": (
        "stripe.events._v2_money_management_outbound_transfer_canceled_event",
        False,
    ),
    "V2MoneyManagementOutboundTransferCanceledEventNotification": (
        "stripe.events._v2_money_management_outbound_transfer_canceled_event",
        False,
    ),
    "V2MoneyManagementOutboundTransferCreatedEvent": (
        "stripe.events._v2_money_management_outbound_transfer_created_event",
        False,
    ),
    "V2MoneyManagementOutboundTransferCreatedEventNotification": (
        "stripe.events._v2_money_management_outbound_transfer_created_event",
        False,
    ),
    "V2MoneyManagementOutboundTransferFailedEvent": (
        "stripe.events._v2_money_management_outbound_transfer_failed_event",
        False,
    ),
    "V2MoneyManagementOutboundTransferFailedEventNotification": (
        "stripe.events._v2_money_management_outbound_transfer_failed_event",
        False,
    ),
    "V2MoneyManagementOutboundTransferPostedEvent": (
        "stripe.events._v2_money_management_outbound_transfer_posted_event",
        False,
    ),
    "V2MoneyManagementOutboundTransferPostedEventNotification": (
        "stripe.events._v2_money_management_outbound_transfer_posted_event",
        False,
    ),
    "V2MoneyManagementOutboundTransferReturnedEvent": (
        "stripe.events._v2_money_management_outbound_transfer_returned_event",
        False,
    ),
    "V2MoneyManagementOutboundTransferReturnedEventNotification": (
        "stripe.events._v2_money_management_outbound_transfer_returned_event",
        False,
    ),
    "V2MoneyManagementOutboundTransferUnderReviewEvent": (
        "stripe.events._v2_money_management_outbound_transfer_under_review_event",
        False,
    ),
    "V2MoneyManagementOutboundTransferUnderReviewEventNotification": (
        "stripe.events._v2_money_management_outbound_transfer_under_review_event",
        False,
    ),
    "V2MoneyManagementOutboundTransferUpdatedEvent": (
        "stripe.events._v2_money_management_outbound_transfer_updated_event",
        False,
    ),
    "V2MoneyManagementOutboundTransferUpdatedEventNotification": (
        "stripe.events._v2_money_management_outbound_transfer_updated_event",
        False,
    ),
    "V2MoneyManagementPayoutIntentCanceledEvent": (
        "stripe.events._v2_money_management_payout_intent_canceled_event",
        False,
    ),
    "V2MoneyManagementPayoutIntentCanceledEventNotification": (
        "stripe.events._v2_money_management_payout_intent_canceled_event",
        False,
    ),
    "V2MoneyManagementPayoutIntentCreatedEvent": (
        "stripe.events._v2_money_management_payout_intent_created_event",
        False,
    ),
    "V2MoneyManagementPayoutIntentCreatedEventNotification": (
        "stripe.events._v2_money_management_payout_intent_created_event",
        False,
    ),
    "V2MoneyManagementPayoutIntentPendingEvent": (
        "stripe.events._v2_money_management_payout_intent_pending_event",
        False,
    ),
    "V2MoneyManagementPayoutIntentPendingEventNotification": (
        "stripe.events._v2_money_management_payout_intent_pending_event",
        False,
    ),
    "V2MoneyManagementPayoutIntentPostedEvent": (
        "stripe.events._v2_money_management_payout_intent_posted_event",
        False,
    ),
    "V2MoneyManagementPayoutIntentPostedEventNotification": (
        "stripe.events._v2_money_management_payout_intent_posted_event",
        False,
    ),
    "V2MoneyManagementPayoutIntentProcessingEvent": (
        "stripe.events._v2_money_management_payout_intent_processing_event",
        False,
    ),
    "V2MoneyManagementPayoutIntentProcessingEventNotification": (
        "stripe.events._v2_money_management_payout_intent_processing_event",
        False,
    ),
    "V2MoneyManagementPayoutIntentRequiresActionEvent": (
        "stripe.events._v2_money_management_payout_intent_requires_action_event",
        False,
    ),
    "V2MoneyManagementPayoutIntentRequiresActionEventNotification": (
        "stripe.events._v2_money_management_payout_intent_requires_action_event",
        False,
    ),
    "V2MoneyManagementPayoutIntentUpdatedEvent": (
        "stripe.events._v2_money_management_payout_intent_updated_event",
        False,
    ),
    "V2MoneyManagementPayoutIntentUpdatedEventNotification": (
        "stripe.events._v2_money_management_payout_intent_updated_event",
        False,
    ),
    "V2MoneyManagementPayoutMethodCreatedEvent": (
        "stripe.events._v2_money_management_payout_method_created_event",
        False,
    ),
    "V2MoneyManagementPayoutMethodCreatedEventNotification": (
        "stripe.events._v2_money_management_payout_method_created_event",
        False,
    ),
    "V2MoneyManagementPayoutMethodUpdatedEvent": (
        "stripe.events._v2_money_management_payout_method_updated_event",
        False,
    ),
    "V2MoneyManagementPayoutMethodUpdatedEventNotification": (
        "stripe.events._v2_money_management_payout_method_updated_event",
        False,
    ),
    "V2MoneyManagementReceivedCreditAvailableEvent": (
        "stripe.events._v2_money_management_received_credit_available_event",
        False,
    ),
    "V2MoneyManagementReceivedCreditAvailableEventNotification": (
        "stripe.events._v2_money_management_received_credit_available_event",
        False,
    ),
    "V2MoneyManagementReceivedCreditFailedEvent": (
        "stripe.events._v2_money_management_received_credit_failed_event",
        False,
    ),
    "V2MoneyManagementReceivedCreditFailedEventNotification": (
        "stripe.events._v2_money_management_received_credit_failed_event",
        False,
    ),
    "V2MoneyManagementReceivedCreditReturnedEvent": (
        "stripe.events._v2_money_management_received_credit_returned_event",
        False,
    ),
    "V2MoneyManagementReceivedCreditReturnedEventNotification": (
        "stripe.events._v2_money_management_received_credit_returned_event",
        False,
    ),
    "V2MoneyManagementReceivedCreditSucceededEvent": (
        "stripe.events._v2_money_management_received_credit_succeeded_event",
        False,
    ),
    "V2MoneyManagementReceivedCreditSucceededEventNotification": (
        "stripe.events._v2_money_management_received_credit_succeeded_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitCanceledEvent": (
        "stripe.events._v2_money_management_received_debit_canceled_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitCanceledEventNotification": (
        "stripe.events._v2_money_management_received_debit_canceled_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitCreatedEvent": (
        "stripe.events._v2_money_management_received_debit_created_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitCreatedEventNotification": (
        "stripe.events._v2_money_management_received_debit_created_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitFailedEvent": (
        "stripe.events._v2_money_management_received_debit_failed_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitFailedEventNotification": (
        "stripe.events._v2_money_management_received_debit_failed_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitMandateCanceledEvent": (
        "stripe.events._v2_money_management_received_debit_mandate_canceled_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitMandateCanceledEventNotification": (
        "stripe.events._v2_money_management_received_debit_mandate_canceled_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitMandateCreatedEvent": (
        "stripe.events._v2_money_management_received_debit_mandate_created_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitMandateCreatedEventNotification": (
        "stripe.events._v2_money_management_received_debit_mandate_created_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitMandateExpiredEvent": (
        "stripe.events._v2_money_management_received_debit_mandate_expired_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitMandateExpiredEventNotification": (
        "stripe.events._v2_money_management_received_debit_mandate_expired_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitMandatePendingCancellationEvent": (
        "stripe.events._v2_money_management_received_debit_mandate_pending_cancellation_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitMandatePendingCancellationEventNotification": (
        "stripe.events._v2_money_management_received_debit_mandate_pending_cancellation_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitMandateUpdatedEvent": (
        "stripe.events._v2_money_management_received_debit_mandate_updated_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitMandateUpdatedEventNotification": (
        "stripe.events._v2_money_management_received_debit_mandate_updated_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitPendingEvent": (
        "stripe.events._v2_money_management_received_debit_pending_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitPendingEventNotification": (
        "stripe.events._v2_money_management_received_debit_pending_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitScheduledEvent": (
        "stripe.events._v2_money_management_received_debit_scheduled_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitScheduledEventNotification": (
        "stripe.events._v2_money_management_received_debit_scheduled_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitSucceededEvent": (
        "stripe.events._v2_money_management_received_debit_succeeded_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitSucceededEventNotification": (
        "stripe.events._v2_money_management_received_debit_succeeded_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitUpdatedEvent": (
        "stripe.events._v2_money_management_received_debit_updated_event",
        False,
    ),
    "V2MoneyManagementReceivedDebitUpdatedEventNotification": (
        "stripe.events._v2_money_management_received_debit_updated_event",
        False,
    ),
    "V2MoneyManagementRecipientVerificationCreatedEvent": (
        "stripe.events._v2_money_management_recipient_verification_created_event",
        False,
    ),
    "V2MoneyManagementRecipientVerificationCreatedEventNotification": (
        "stripe.events._v2_money_management_recipient_verification_created_event",
        False,
    ),
    "V2MoneyManagementRecipientVerificationUpdatedEvent": (
        "stripe.events._v2_money_management_recipient_verification_updated_event",
        False,
    ),
    "V2MoneyManagementRecipientVerificationUpdatedEventNotification": (
        "stripe.events._v2_money_management_recipient_verification_updated_event",
        False,
    ),
    "V2MoneyManagementRewardProgramRewardEarnedEvent": (
        "stripe.events._v2_money_management_reward_program_reward_earned_event",
        False,
    ),
    "V2MoneyManagementRewardProgramRewardEarnedEventNotification": (
        "stripe.events._v2_money_management_reward_program_reward_earned_event",
        False,
    ),
    "V2MoneyManagementRewardProgramRewardReversedEvent": (
        "stripe.events._v2_money_management_reward_program_reward_reversed_event",
        False,
    ),
    "V2MoneyManagementRewardProgramRewardReversedEventNotification": (
        "stripe.events._v2_money_management_reward_program_reward_reversed_event",
        False,
    ),
    "V2MoneyManagementSpendingMandateCanceledEvent": (
        "stripe.events._v2_money_management_spending_mandate_canceled_event",
        False,
    ),
    "V2MoneyManagementSpendingMandateCanceledEventNotification": (
        "stripe.events._v2_money_management_spending_mandate_canceled_event",
        False,
    ),
    "V2MoneyManagementSpendingMandateCreatedEvent": (
        "stripe.events._v2_money_management_spending_mandate_created_event",
        False,
    ),
    "V2MoneyManagementSpendingMandateCreatedEventNotification": (
        "stripe.events._v2_money_management_spending_mandate_created_event",
        False,
    ),
    "V2MoneyManagementSpendingMandateExpiredEvent": (
        "stripe.events._v2_money_management_spending_mandate_expired_event",
        False,
    ),
    "V2MoneyManagementSpendingMandateExpiredEventNotification": (
        "stripe.events._v2_money_management_spending_mandate_expired_event",
        False,
    ),
    "V2MoneyManagementSpendingMandatePendingCancellationEvent": (
        "stripe.events._v2_money_management_spending_mandate_pending_cancellation_event",
        False,
    ),
    "V2MoneyManagementSpendingMandatePendingCancellationEventNotification": (
        "stripe.events._v2_money_management_spending_mandate_pending_cancellation_event",
        False,
    ),
    "V2MoneyManagementSpendingMandateUpdatedEvent": (
        "stripe.events._v2_money_management_spending_mandate_updated_event",
        False,
    ),
    "V2MoneyManagementSpendingMandateUpdatedEventNotification": (
        "stripe.events._v2_money_management_spending_mandate_updated_event",
        False,
    ),
    "V2MoneyManagementTransactionCreatedEvent": (
        "stripe.events._v2_money_management_transaction_created_event",
        False,
    ),
    "V2MoneyManagementTransactionCreatedEventNotification": (
        "stripe.events._v2_money_management_transaction_created_event",
        False,
    ),
    "V2MoneyManagementTransactionUpdatedEvent": (
        "stripe.events._v2_money_management_transaction_updated_event",
        False,
    ),
    "V2MoneyManagementTransactionUpdatedEventNotification": (
        "stripe.events._v2_money_management_transaction_updated_event",
        False,
    ),
    "V2OrchestratedCommerceAgreementConfirmedEvent": (
        "stripe.events._v2_orchestrated_commerce_agreement_confirmed_event",
        False,
    ),
    "V2OrchestratedCommerceAgreementConfirmedEventNotification": (
        "stripe.events._v2_orchestrated_commerce_agreement_confirmed_event",
        False,
    ),
    "V2OrchestratedCommerceAgreementCreatedEvent": (
        "stripe.events._v2_orchestrated_commerce_agreement_created_event",
        False,
    ),
    "V2OrchestratedCommerceAgreementCreatedEventNotification": (
        "stripe.events._v2_orchestrated_commerce_agreement_created_event",
        False,
    ),
    "V2OrchestratedCommerceAgreementPartiallyConfirmedEvent": (
        "stripe.events._v2_orchestrated_commerce_agreement_partially_confirmed_event",
        False,
    ),
    "V2OrchestratedCommerceAgreementPartiallyConfirmedEventNotification": (
        "stripe.events._v2_orchestrated_commerce_agreement_partially_confirmed_event",
        False,
    ),
    "V2OrchestratedCommerceAgreementTerminatedEvent": (
        "stripe.events._v2_orchestrated_commerce_agreement_terminated_event",
        False,
    ),
    "V2OrchestratedCommerceAgreementTerminatedEventNotification": (
        "stripe.events._v2_orchestrated_commerce_agreement_terminated_event",
        False,
    ),
    "V2PaymentsOffSessionPaymentAttemptFailedEvent": (
        "stripe.events._v2_payments_off_session_payment_attempt_failed_event",
        False,
    ),
    "V2PaymentsOffSessionPaymentAttemptFailedEventNotification": (
        "stripe.events._v2_payments_off_session_payment_attempt_failed_event",
        False,
    ),
    "V2PaymentsOffSessionPaymentAttemptStartedEvent": (
        "stripe.events._v2_payments_off_session_payment_attempt_started_event",
        False,
    ),
    "V2PaymentsOffSessionPaymentAttemptStartedEventNotification": (
        "stripe.events._v2_payments_off_session_payment_attempt_started_event",
        False,
    ),
    "V2PaymentsOffSessionPaymentCanceledEvent": (
        "stripe.events._v2_payments_off_session_payment_canceled_event",
        False,
    ),
    "V2PaymentsOffSessionPaymentCanceledEventNotification": (
        "stripe.events._v2_payments_off_session_payment_canceled_event",
        False,
    ),
    "V2PaymentsOffSessionPaymentCreatedEvent": (
        "stripe.events._v2_payments_off_session_payment_created_event",
        False,
    ),
    "V2PaymentsOffSessionPaymentCreatedEventNotification": (
        "stripe.events._v2_payments_off_session_payment_created_event",
        False,
    ),
    "V2PaymentsOffSessionPaymentFailedEvent": (
        "stripe.events._v2_payments_off_session_payment_failed_event",
        False,
    ),
    "V2PaymentsOffSessionPaymentFailedEventNotification": (
        "stripe.events._v2_payments_off_session_payment_failed_event",
        False,
    ),
    "V2PaymentsOffSessionPaymentPausedEvent": (
        "stripe.events._v2_payments_off_session_payment_paused_event",
        False,
    ),
    "V2PaymentsOffSessionPaymentPausedEventNotification": (
        "stripe.events._v2_payments_off_session_payment_paused_event",
        False,
    ),
    "V2PaymentsOffSessionPaymentResumedEvent": (
        "stripe.events._v2_payments_off_session_payment_resumed_event",
        False,
    ),
    "V2PaymentsOffSessionPaymentResumedEventNotification": (
        "stripe.events._v2_payments_off_session_payment_resumed_event",
        False,
    ),
    "V2PaymentsOffSessionPaymentSucceededEvent": (
        "stripe.events._v2_payments_off_session_payment_succeeded_event",
        False,
    ),
    "V2PaymentsOffSessionPaymentSucceededEventNotification": (
        "stripe.events._v2_payments_off_session_payment_succeeded_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentCanceledEvent": (
        "stripe.events._v2_payments_settlement_allocation_intent_canceled_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentCanceledEventNotification": (
        "stripe.events._v2_payments_settlement_allocation_intent_canceled_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentCreatedEvent": (
        "stripe.events._v2_payments_settlement_allocation_intent_created_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentCreatedEventNotification": (
        "stripe.events._v2_payments_settlement_allocation_intent_created_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentErroredEvent": (
        "stripe.events._v2_payments_settlement_allocation_intent_errored_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentErroredEventNotification": (
        "stripe.events._v2_payments_settlement_allocation_intent_errored_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentFundsNotReceivedEvent": (
        "stripe.events._v2_payments_settlement_allocation_intent_funds_not_received_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentFundsNotReceivedEventNotification": (
        "stripe.events._v2_payments_settlement_allocation_intent_funds_not_received_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentMatchedEvent": (
        "stripe.events._v2_payments_settlement_allocation_intent_matched_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentMatchedEventNotification": (
        "stripe.events._v2_payments_settlement_allocation_intent_matched_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentNotFoundEvent": (
        "stripe.events._v2_payments_settlement_allocation_intent_not_found_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentNotFoundEventNotification": (
        "stripe.events._v2_payments_settlement_allocation_intent_not_found_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentSettledEvent": (
        "stripe.events._v2_payments_settlement_allocation_intent_settled_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentSettledEventNotification": (
        "stripe.events._v2_payments_settlement_allocation_intent_settled_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentSplitCanceledEvent": (
        "stripe.events._v2_payments_settlement_allocation_intent_split_canceled_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentSplitCanceledEventNotification": (
        "stripe.events._v2_payments_settlement_allocation_intent_split_canceled_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentSplitCreatedEvent": (
        "stripe.events._v2_payments_settlement_allocation_intent_split_created_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentSplitCreatedEventNotification": (
        "stripe.events._v2_payments_settlement_allocation_intent_split_created_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentSplitSettledEvent": (
        "stripe.events._v2_payments_settlement_allocation_intent_split_settled_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentSplitSettledEventNotification": (
        "stripe.events._v2_payments_settlement_allocation_intent_split_settled_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentSubmittedEvent": (
        "stripe.events._v2_payments_settlement_allocation_intent_submitted_event",
        False,
    ),
    "V2PaymentsSettlementAllocationIntentSubmittedEventNotification": (
        "stripe.events._v2_payments_settlement_allocation_intent_submitted_event",
        False,
    ),
    "V2ReportingReportRunCreatedEvent": (
        "stripe.events._v2_reporting_report_run_created_event",
        False,
    ),
    "V2ReportingReportRunCreatedEventNotification": (
        "stripe.events._v2_reporting_report_run_created_event",
        False,
    ),
    "V2ReportingReportRunFailedEvent": (
        "stripe.events._v2_reporting_report_run_failed_event",
        False,
    ),
    "V2ReportingReportRunFailedEventNotification": (
        "stripe.events._v2_reporting_report_run_failed_event",
        False,
    ),
    "V2ReportingReportRunSucceededEvent": (
        "stripe.events._v2_reporting_report_run_succeeded_event",
        False,
    ),
    "V2ReportingReportRunSucceededEventNotification": (
        "stripe.events._v2_reporting_report_run_succeeded_event",
        False,
    ),
    "V2ReportingReportRunUpdatedEvent": (
        "stripe.events._v2_reporting_report_run_updated_event",
        False,
    ),
    "V2ReportingReportRunUpdatedEventNotification": (
        "stripe.events._v2_reporting_report_run_updated_event",
        False,
    ),
    "V2RiskEvaluationOutcomeDelinquencyReadyEvent": (
        "stripe.events._v2_risk_evaluation_outcome_delinquency_ready_event",
        False,
    ),
    "V2RiskEvaluationOutcomeDelinquencyReadyEventNotification": (
        "stripe.events._v2_risk_evaluation_outcome_delinquency_ready_event",
        False,
    ),
    "V2SignalsAccountEvaluationCompleteEvent": (
        "stripe.events._v2_signals_account_evaluation_complete_event",
        False,
    ),
    "V2SignalsAccountEvaluationCompleteEventNotification": (
        "stripe.events._v2_signals_account_evaluation_complete_event",
        False,
    ),
    "V2SignalsAccountSignalCustomerRiskReadyEvent": (
        "stripe.events._v2_signals_account_signal_customer_risk_ready_event",
        False,
    ),
    "V2SignalsAccountSignalCustomerRiskReadyEventNotification": (
        "stripe.events._v2_signals_account_signal_customer_risk_ready_event",
        False,
    ),
    "V2SignalsAccountSignalFraudulentMerchantReadyEvent": (
        "stripe.events._v2_signals_account_signal_fraudulent_merchant_ready_event",
        False,
    ),
    "V2SignalsAccountSignalFraudulentMerchantReadyEventNotification": (
        "stripe.events._v2_signals_account_signal_fraudulent_merchant_ready_event",
        False,
    ),
    "V2SignalsAccountSignalFraudulentWebsiteReadyEvent": (
        "stripe.events._v2_signals_account_signal_fraudulent_website_ready_event",
        False,
    ),
    "V2SignalsAccountSignalFraudulentWebsiteReadyEventNotification": (
        "stripe.events._v2_signals_account_signal_fraudulent_website_ready_event",
        False,
    ),
    "V2SignalsAccountSignalMerchantDelinquencyReadyEvent": (
        "stripe.events._v2_signals_account_signal_merchant_delinquency_ready_event",
        False,
    ),
    "V2SignalsAccountSignalMerchantDelinquencyReadyEventNotification": (
        "stripe.events._v2_signals_account_signal_merchant_delinquency_ready_event",
        False,
    ),
    "V2SignalsAccountSignalPaymentDelinquencyExposureReadyEvent": (
        "stripe.events._v2_signals_account_signal_payment_delinquency_exposure_ready_event",
        False,
    ),
    "V2SignalsAccountSignalPaymentDelinquencyExposureReadyEventNotification": (
        "stripe.events._v2_signals_account_signal_payment_delinquency_exposure_ready_event",
        False,
    ),
    "V2SignalsPaymentRetryEvaluationCanceledEvent": (
        "stripe.events._v2_signals_payment_retry_evaluation_canceled_event",
        False,
    ),
    "V2SignalsPaymentRetryEvaluationCanceledEventNotification": (
        "stripe.events._v2_signals_payment_retry_evaluation_canceled_event",
        False,
    ),
    "V2SignalsPaymentRetryEvaluationCompletedEvent": (
        "stripe.events._v2_signals_payment_retry_evaluation_completed_event",
        False,
    ),
    "V2SignalsPaymentRetryEvaluationCompletedEventNotification": (
        "stripe.events._v2_signals_payment_retry_evaluation_completed_event",
        False,
    ),
    "V2SignalsPaymentRetryEvaluationCreatedEvent": (
        "stripe.events._v2_signals_payment_retry_evaluation_created_event",
        False,
    ),
    "V2SignalsPaymentRetryEvaluationCreatedEventNotification": (
        "stripe.events._v2_signals_payment_retry_evaluation_created_event",
        False,
    ),
    "V2SignalsPaymentRetryEvaluationExpiredEvent": (
        "stripe.events._v2_signals_payment_retry_evaluation_expired_event",
        False,
    ),
    "V2SignalsPaymentRetryEvaluationExpiredEventNotification": (
        "stripe.events._v2_signals_payment_retry_evaluation_expired_event",
        False,
    ),
    "V2SignalsPaymentRetryEvaluationUpdatedEvent": (
        "stripe.events._v2_signals_payment_retry_evaluation_updated_event",
        False,
    ),
    "V2SignalsPaymentRetryEvaluationUpdatedEventNotification": (
        "stripe.events._v2_signals_payment_retry_evaluation_updated_event",
        False,
    ),
    "V2SignalsPaymentRetryEvaluationsRetryRecommendedEvent": (
        "stripe.events._v2_signals_payment_retry_evaluations_retry_recommended_event",
        False,
    ),
    "V2SignalsPaymentRetryEvaluationsRetryRecommendedEventNotification": (
        "stripe.events._v2_signals_payment_retry_evaluations_retry_recommended_event",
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

# The end of the section generated from our OpenAPI spec

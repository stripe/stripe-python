# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from importlib import import_module
from typing import Union
from typing_extensions import TYPE_CHECKING
from stripe.v2.core._event import UnknownEventNotification
from stripe._stripe_object import StripeObject

if TYPE_CHECKING:
    from stripe.events._v1_account_application_authorized_event import (
        V1AccountApplicationAuthorizedEventNotification,
    )
    from stripe.events._v1_account_application_deauthorized_event import (
        V1AccountApplicationDeauthorizedEventNotification,
    )
    from stripe.events._v1_account_business_type_changed_event import (
        V1AccountBusinessTypeChangedEventNotification,
    )
    from stripe.events._v1_account_details_submitted_event import (
        V1AccountDetailsSubmittedEventNotification,
    )
    from stripe.events._v1_account_external_account_created_event import (
        V1AccountExternalAccountCreatedEventNotification,
    )
    from stripe.events._v1_account_external_account_default_for_currency_changed_event import (
        V1AccountExternalAccountDefaultForCurrencyChangedEventNotification,
    )
    from stripe.events._v1_account_external_account_deleted_event import (
        V1AccountExternalAccountDeletedEventNotification,
    )
    from stripe.events._v1_account_external_account_errored_event import (
        V1AccountExternalAccountErroredEventNotification,
    )
    from stripe.events._v1_account_external_account_payout_method_added_event import (
        V1AccountExternalAccountPayoutMethodAddedEventNotification,
    )
    from stripe.events._v1_account_external_account_payout_method_removed_event import (
        V1AccountExternalAccountPayoutMethodRemovedEventNotification,
    )
    from stripe.events._v1_account_external_account_tokenized_account_number_deactivated_event import (
        V1AccountExternalAccountTokenizedAccountNumberDeactivatedEventNotification,
    )
    from stripe.events._v1_account_external_account_updated_event import (
        V1AccountExternalAccountUpdatedEventNotification,
    )
    from stripe.events._v1_account_external_account_verification_failed_event import (
        V1AccountExternalAccountVerificationFailedEventNotification,
    )
    from stripe.events._v1_account_requirements_changed_event import (
        V1AccountRequirementsChangedEventNotification,
    )
    from stripe.events._v1_account_signals_including_delinquency_created_event import (
        V1AccountSignalsIncludingDelinquencyCreatedEventNotification,
    )
    from stripe.events._v1_account_tos_acceptance_changed_event import (
        V1AccountTosAcceptanceChangedEventNotification,
    )
    from stripe.events._v1_account_updated_event import (
        V1AccountUpdatedEventNotification,
    )
    from stripe.events._v1_application_fee_created_event import (
        V1ApplicationFeeCreatedEventNotification,
    )
    from stripe.events._v1_application_fee_refunded_event import (
        V1ApplicationFeeRefundedEventNotification,
    )
    from stripe.events._v1_application_fee_refund_updated_event import (
        V1ApplicationFeeRefundUpdatedEventNotification,
    )
    from stripe.events._v1_balance_available_event import (
        V1BalanceAvailableEventNotification,
    )
    from stripe.events._v1_balance_settings_updated_event import (
        V1BalanceSettingsUpdatedEventNotification,
    )
    from stripe.events._v1_billing_alert_triggered_event import (
        V1BillingAlertTriggeredEventNotification,
    )
    from stripe.events._v1_billing_credit_balance_transaction_created_event import (
        V1BillingCreditBalanceTransactionCreatedEventNotification,
    )
    from stripe.events._v1_billing_credit_grant_created_event import (
        V1BillingCreditGrantCreatedEventNotification,
    )
    from stripe.events._v1_billing_credit_grant_expires_at_changed_event import (
        V1BillingCreditGrantExpiresAtChangedEventNotification,
    )
    from stripe.events._v1_billing_credit_grant_updated_event import (
        V1BillingCreditGrantUpdatedEventNotification,
    )
    from stripe.events._v1_billing_credit_grant_voided_event import (
        V1BillingCreditGrantVoidedEventNotification,
    )
    from stripe.events._v1_billing_meter_created_event import (
        V1BillingMeterCreatedEventNotification,
    )
    from stripe.events._v1_billing_meter_deactivated_event import (
        V1BillingMeterDeactivatedEventNotification,
    )
    from stripe.events._v1_billing_meter_error_report_triggered_event import (
        V1BillingMeterErrorReportTriggeredEventNotification,
    )
    from stripe.events._v1_billing_meter_no_meter_found_event import (
        V1BillingMeterNoMeterFoundEventNotification,
    )
    from stripe.events._v1_billing_meter_reactivated_event import (
        V1BillingMeterReactivatedEventNotification,
    )
    from stripe.events._v1_billing_meter_updated_event import (
        V1BillingMeterUpdatedEventNotification,
    )
    from stripe.events._v1_billing_portal_configuration_created_event import (
        V1BillingPortalConfigurationCreatedEventNotification,
    )
    from stripe.events._v1_billing_portal_configuration_deactivated_event import (
        V1BillingPortalConfigurationDeactivatedEventNotification,
    )
    from stripe.events._v1_billing_portal_configuration_features_changed_event import (
        V1BillingPortalConfigurationFeaturesChangedEventNotification,
    )
    from stripe.events._v1_billing_portal_configuration_reactivated_event import (
        V1BillingPortalConfigurationReactivatedEventNotification,
    )
    from stripe.events._v1_billing_portal_configuration_updated_event import (
        V1BillingPortalConfigurationUpdatedEventNotification,
    )
    from stripe.events._v1_billing_portal_session_created_event import (
        V1BillingPortalSessionCreatedEventNotification,
    )
    from stripe.events._v1_capability_active_event import (
        V1CapabilityActiveEventNotification,
    )
    from stripe.events._v1_capability_inactive_event import (
        V1CapabilityInactiveEventNotification,
    )
    from stripe.events._v1_capability_requirements_changed_event import (
        V1CapabilityRequirementsChangedEventNotification,
    )
    from stripe.events._v1_capability_unrequested_event import (
        V1CapabilityUnrequestedEventNotification,
    )
    from stripe.events._v1_capability_updated_event import (
        V1CapabilityUpdatedEventNotification,
    )
    from stripe.events._v1_cash_balance_funds_available_event import (
        V1CashBalanceFundsAvailableEventNotification,
    )
    from stripe.events._v1_charge_balance_transaction_created_event import (
        V1ChargeBalanceTransactionCreatedEventNotification,
    )
    from stripe.events._v1_charge_captured_event import (
        V1ChargeCapturedEventNotification,
    )
    from stripe.events._v1_charge_dispute_appeal_needs_response_event import (
        V1ChargeDisputeAppealNeedsResponseEventNotification,
    )
    from stripe.events._v1_charge_dispute_appeal_under_review_event import (
        V1ChargeDisputeAppealUnderReviewEventNotification,
    )
    from stripe.events._v1_charge_dispute_closed_event import (
        V1ChargeDisputeClosedEventNotification,
    )
    from stripe.events._v1_charge_dispute_created_event import (
        V1ChargeDisputeCreatedEventNotification,
    )
    from stripe.events._v1_charge_disputed_event import (
        V1ChargeDisputedEventNotification,
    )
    from stripe.events._v1_charge_dispute_enhanced_eligibility_changed_event import (
        V1ChargeDisputeEnhancedEligibilityChangedEventNotification,
    )
    from stripe.events._v1_charge_dispute_evidence_due_by_changed_event import (
        V1ChargeDisputeEvidenceDueByChangedEventNotification,
    )
    from stripe.events._v1_charge_dispute_funds_reinstated_event import (
        V1ChargeDisputeFundsReinstatedEventNotification,
    )
    from stripe.events._v1_charge_dispute_funds_withdrawn_event import (
        V1ChargeDisputeFundsWithdrawnEventNotification,
    )
    from stripe.events._v1_charge_dispute_lost_event import (
        V1ChargeDisputeLostEventNotification,
    )
    from stripe.events._v1_charge_dispute_needs_response_event import (
        V1ChargeDisputeNeedsResponseEventNotification,
    )
    from stripe.events._v1_charge_dispute_prevented_event import (
        V1ChargeDisputePreventedEventNotification,
    )
    from stripe.events._v1_charge_dispute_smart_disputes_available_event import (
        V1ChargeDisputeSmartDisputesAvailableEventNotification,
    )
    from stripe.events._v1_charge_dispute_smart_disputes_requires_evidence_event import (
        V1ChargeDisputeSmartDisputesRequiresEvidenceEventNotification,
    )
    from stripe.events._v1_charge_dispute_smart_disputes_unavailable_event import (
        V1ChargeDisputeSmartDisputesUnavailableEventNotification,
    )
    from stripe.events._v1_charge_dispute_under_review_event import (
        V1ChargeDisputeUnderReviewEventNotification,
    )
    from stripe.events._v1_charge_dispute_updated_event import (
        V1ChargeDisputeUpdatedEventNotification,
    )
    from stripe.events._v1_charge_dispute_warning_closed_event import (
        V1ChargeDisputeWarningClosedEventNotification,
    )
    from stripe.events._v1_charge_dispute_warning_needs_response_event import (
        V1ChargeDisputeWarningNeedsResponseEventNotification,
    )
    from stripe.events._v1_charge_dispute_warning_under_review_event import (
        V1ChargeDisputeWarningUnderReviewEventNotification,
    )
    from stripe.events._v1_charge_dispute_won_event import (
        V1ChargeDisputeWonEventNotification,
    )
    from stripe.events._v1_charge_expired_event import (
        V1ChargeExpiredEventNotification,
    )
    from stripe.events._v1_charge_failed_event import (
        V1ChargeFailedEventNotification,
    )
    from stripe.events._v1_charge_fraud_details_updated_event import (
        V1ChargeFraudDetailsUpdatedEventNotification,
    )
    from stripe.events._v1_charge_pending_event import (
        V1ChargePendingEventNotification,
    )
    from stripe.events._v1_charge_reauthorization_failed_event import (
        V1ChargeReauthorizationFailedEventNotification,
    )
    from stripe.events._v1_charge_reauthorization_succeeded_event import (
        V1ChargeReauthorizationSucceededEventNotification,
    )
    from stripe.events._v1_charge_refunded_event import (
        V1ChargeRefundedEventNotification,
    )
    from stripe.events._v1_charge_refund_updated_event import (
        V1ChargeRefundUpdatedEventNotification,
    )
    from stripe.events._v1_charge_succeeded_event import (
        V1ChargeSucceededEventNotification,
    )
    from stripe.events._v1_charge_updated_event import (
        V1ChargeUpdatedEventNotification,
    )
    from stripe.events._v1_checkout_session_async_payment_failed_event import (
        V1CheckoutSessionAsyncPaymentFailedEventNotification,
    )
    from stripe.events._v1_checkout_session_async_payment_succeeded_event import (
        V1CheckoutSessionAsyncPaymentSucceededEventNotification,
    )
    from stripe.events._v1_checkout_session_completed_event import (
        V1CheckoutSessionCompletedEventNotification,
    )
    from stripe.events._v1_checkout_session_created_event import (
        V1CheckoutSessionCreatedEventNotification,
    )
    from stripe.events._v1_checkout_session_expired_event import (
        V1CheckoutSessionExpiredEventNotification,
    )
    from stripe.events._v1_climate_order_canceled_event import (
        V1ClimateOrderCanceledEventNotification,
    )
    from stripe.events._v1_climate_order_created_event import (
        V1ClimateOrderCreatedEventNotification,
    )
    from stripe.events._v1_climate_order_delayed_event import (
        V1ClimateOrderDelayedEventNotification,
    )
    from stripe.events._v1_climate_order_delivered_event import (
        V1ClimateOrderDeliveredEventNotification,
    )
    from stripe.events._v1_climate_order_product_substituted_event import (
        V1ClimateOrderProductSubstitutedEventNotification,
    )
    from stripe.events._v1_climate_product_created_event import (
        V1ClimateProductCreatedEventNotification,
    )
    from stripe.events._v1_climate_product_pricing_updated_event import (
        V1ClimateProductPricingUpdatedEventNotification,
    )
    from stripe.events._v1_coupon_created_event import (
        V1CouponCreatedEventNotification,
    )
    from stripe.events._v1_coupon_deleted_event import (
        V1CouponDeletedEventNotification,
    )
    from stripe.events._v1_coupon_updated_event import (
        V1CouponUpdatedEventNotification,
    )
    from stripe.events._v1_credit_note_created_event import (
        V1CreditNoteCreatedEventNotification,
    )
    from stripe.events._v1_credit_note_updated_event import (
        V1CreditNoteUpdatedEventNotification,
    )
    from stripe.events._v1_credit_note_voided_event import (
        V1CreditNoteVoidedEventNotification,
    )
    from stripe.events._v1_customer_address_changed_event import (
        V1CustomerAddressChangedEventNotification,
    )
    from stripe.events._v1_customer_cash_balance_transaction_created_event import (
        V1CustomerCashBalanceTransactionCreatedEventNotification,
    )
    from stripe.events._v1_customer_created_event import (
        V1CustomerCreatedEventNotification,
    )
    from stripe.events._v1_customer_default_source_changed_event import (
        V1CustomerDefaultSourceChangedEventNotification,
    )
    from stripe.events._v1_customer_deleted_event import (
        V1CustomerDeletedEventNotification,
    )
    from stripe.events._v1_customer_delinquent_event import (
        V1CustomerDelinquentEventNotification,
    )
    from stripe.events._v1_customer_discount_source_changed_event import (
        V1CustomerDiscountSourceChangedEventNotification,
    )
    from stripe.events._v1_customer_invoice_settings_changed_event import (
        V1CustomerInvoiceSettingsChangedEventNotification,
    )
    from stripe.events._v1_customer_no_longer_delinquent_event import (
        V1CustomerNoLongerDelinquentEventNotification,
    )
    from stripe.events._v1_customer_no_longer_tax_exempt_event import (
        V1CustomerNoLongerTaxExemptEventNotification,
    )
    from stripe.events._v1_customer_source_errored_event import (
        V1CustomerSourceErroredEventNotification,
    )
    from stripe.events._v1_customer_source_expiration_changed_event import (
        V1CustomerSourceExpirationChangedEventNotification,
    )
    from stripe.events._v1_customer_source_tokenized_account_number_deactivated_event import (
        V1CustomerSourceTokenizedAccountNumberDeactivatedEventNotification,
    )
    from stripe.events._v1_customer_source_validated_event import (
        V1CustomerSourceValidatedEventNotification,
    )
    from stripe.events._v1_customer_source_verification_failed_event import (
        V1CustomerSourceVerificationFailedEventNotification,
    )
    from stripe.events._v1_customer_source_verified_event import (
        V1CustomerSourceVerifiedEventNotification,
    )
    from stripe.events._v1_customer_subscription_active_event import (
        V1CustomerSubscriptionActiveEventNotification,
    )
    from stripe.events._v1_customer_subscription_cancel_at_changed_event import (
        V1CustomerSubscriptionCancelAtChangedEventNotification,
    )
    from stripe.events._v1_customer_subscription_created_event import (
        V1CustomerSubscriptionCreatedEventNotification,
    )
    from stripe.events._v1_customer_subscription_default_payment_method_changed_event import (
        V1CustomerSubscriptionDefaultPaymentMethodChangedEventNotification,
    )
    from stripe.events._v1_customer_subscription_deleted_event import (
        V1CustomerSubscriptionDeletedEventNotification,
    )
    from stripe.events._v1_customer_subscription_incomplete_event import (
        V1CustomerSubscriptionIncompleteEventNotification,
    )
    from stripe.events._v1_customer_subscription_incomplete_expired_event import (
        V1CustomerSubscriptionIncompleteExpiredEventNotification,
    )
    from stripe.events._v1_customer_subscription_item_added_event import (
        V1CustomerSubscriptionItemAddedEventNotification,
    )
    from stripe.events._v1_customer_subscription_item_price_changed_event import (
        V1CustomerSubscriptionItemPriceChangedEventNotification,
    )
    from stripe.events._v1_customer_subscription_item_quantity_changed_event import (
        V1CustomerSubscriptionItemQuantityChangedEventNotification,
    )
    from stripe.events._v1_customer_subscription_item_removed_event import (
        V1CustomerSubscriptionItemRemovedEventNotification,
    )
    from stripe.events._v1_customer_subscription_item_tax_rates_changed_event import (
        V1CustomerSubscriptionItemTaxRatesChangedEventNotification,
    )
    from stripe.events._v1_customer_subscription_past_due_event import (
        V1CustomerSubscriptionPastDueEventNotification,
    )
    from stripe.events._v1_customer_subscription_paused_event import (
        V1CustomerSubscriptionPausedEventNotification,
    )
    from stripe.events._v1_customer_subscription_pending_update_applied_event import (
        V1CustomerSubscriptionPendingUpdateAppliedEventNotification,
    )
    from stripe.events._v1_customer_subscription_pending_update_expired_event import (
        V1CustomerSubscriptionPendingUpdateExpiredEventNotification,
    )
    from stripe.events._v1_customer_subscription_resumed_event import (
        V1CustomerSubscriptionResumedEventNotification,
    )
    from stripe.events._v1_customer_subscription_trial_end_changed_event import (
        V1CustomerSubscriptionTrialEndChangedEventNotification,
    )
    from stripe.events._v1_customer_subscription_trialing_event import (
        V1CustomerSubscriptionTrialingEventNotification,
    )
    from stripe.events._v1_customer_subscription_trial_will_end_event import (
        V1CustomerSubscriptionTrialWillEndEventNotification,
    )
    from stripe.events._v1_customer_subscription_unpaid_event import (
        V1CustomerSubscriptionUnpaidEventNotification,
    )
    from stripe.events._v1_customer_subscription_updated_event import (
        V1CustomerSubscriptionUpdatedEventNotification,
    )
    from stripe.events._v1_customer_tax_exempt_event import (
        V1CustomerTaxExemptEventNotification,
    )
    from stripe.events._v1_customer_tax_exempt_reverse_event import (
        V1CustomerTaxExemptReverseEventNotification,
    )
    from stripe.events._v1_customer_tax_id_created_event import (
        V1CustomerTaxIdCreatedEventNotification,
    )
    from stripe.events._v1_customer_tax_id_deleted_event import (
        V1CustomerTaxIdDeletedEventNotification,
    )
    from stripe.events._v1_customer_tax_id_unavailable_event import (
        V1CustomerTaxIdUnavailableEventNotification,
    )
    from stripe.events._v1_customer_tax_id_unverified_event import (
        V1CustomerTaxIdUnverifiedEventNotification,
    )
    from stripe.events._v1_customer_tax_id_updated_event import (
        V1CustomerTaxIdUpdatedEventNotification,
    )
    from stripe.events._v1_customer_tax_id_verified_event import (
        V1CustomerTaxIdVerifiedEventNotification,
    )
    from stripe.events._v1_customer_updated_event import (
        V1CustomerUpdatedEventNotification,
    )
    from stripe.events._v1_entitlements_active_entitlement_summary_entitlement_added_event import (
        V1EntitlementsActiveEntitlementSummaryEntitlementAddedEventNotification,
    )
    from stripe.events._v1_entitlements_active_entitlement_summary_entitlement_removed_event import (
        V1EntitlementsActiveEntitlementSummaryEntitlementRemovedEventNotification,
    )
    from stripe.events._v1_entitlements_active_entitlement_summary_updated_event import (
        V1EntitlementsActiveEntitlementSummaryUpdatedEventNotification,
    )
    from stripe.events._v1_file_created_event import (
        V1FileCreatedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_account_numbers_updated_event import (
        V1FinancialConnectionsAccountAccountNumbersUpdatedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_balance_refresh_failed_event import (
        V1FinancialConnectionsAccountBalanceRefreshFailedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_balance_refresh_succeeded_event import (
        V1FinancialConnectionsAccountBalanceRefreshSucceededEventNotification,
    )
    from stripe.events._v1_financial_connections_account_created_event import (
        V1FinancialConnectionsAccountCreatedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_deactivated_event import (
        V1FinancialConnectionsAccountDeactivatedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_disconnected_event import (
        V1FinancialConnectionsAccountDisconnectedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_expected_deactivation_date_updated_event import (
        V1FinancialConnectionsAccountExpectedDeactivationDateUpdatedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_inferred_balances_refresh_failed_event import (
        V1FinancialConnectionsAccountInferredBalancesRefreshFailedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_inferred_balances_refresh_succeeded_event import (
        V1FinancialConnectionsAccountInferredBalancesRefreshSucceededEventNotification,
    )
    from stripe.events._v1_financial_connections_account_ownership_refresh_failed_event import (
        V1FinancialConnectionsAccountOwnershipRefreshFailedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_ownership_refresh_succeeded_event import (
        V1FinancialConnectionsAccountOwnershipRefreshSucceededEventNotification,
    )
    from stripe.events._v1_financial_connections_account_reactivated_event import (
        V1FinancialConnectionsAccountReactivatedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_refreshed_balance_event import (
        V1FinancialConnectionsAccountRefreshedBalanceEventNotification,
    )
    from stripe.events._v1_financial_connections_account_refreshed_ownership_event import (
        V1FinancialConnectionsAccountRefreshedOwnershipEventNotification,
    )
    from stripe.events._v1_financial_connections_account_refreshed_transactions_event import (
        V1FinancialConnectionsAccountRefreshedTransactionsEventNotification,
    )
    from stripe.events._v1_financial_connections_account_risk_intelligence_refresh_failed_event import (
        V1FinancialConnectionsAccountRiskIntelligenceRefreshFailedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_risk_intelligence_refresh_succeeded_event import (
        V1FinancialConnectionsAccountRiskIntelligenceRefreshSucceededEventNotification,
    )
    from stripe.events._v1_financial_connections_account_supported_payment_method_types_updated_event import (
        V1FinancialConnectionsAccountSupportedPaymentMethodTypesUpdatedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_transactions_refresh_failed_event import (
        V1FinancialConnectionsAccountTransactionsRefreshFailedEventNotification,
    )
    from stripe.events._v1_financial_connections_account_transactions_refresh_succeeded_event import (
        V1FinancialConnectionsAccountTransactionsRefreshSucceededEventNotification,
    )
    from stripe.events._v1_financial_connections_account_upcoming_account_number_expiry_event import (
        V1FinancialConnectionsAccountUpcomingAccountNumberExpiryEventNotification,
    )
    from stripe.events._v1_financial_connections_account_upcoming_deactivation_event import (
        V1FinancialConnectionsAccountUpcomingDeactivationEventNotification,
    )
    from stripe.events._v1_identity_verification_session_canceled_event import (
        V1IdentityVerificationSessionCanceledEventNotification,
    )
    from stripe.events._v1_identity_verification_session_created_event import (
        V1IdentityVerificationSessionCreatedEventNotification,
    )
    from stripe.events._v1_identity_verification_session_processing_event import (
        V1IdentityVerificationSessionProcessingEventNotification,
    )
    from stripe.events._v1_identity_verification_session_redacted_event import (
        V1IdentityVerificationSessionRedactedEventNotification,
    )
    from stripe.events._v1_identity_verification_session_requires_input_event import (
        V1IdentityVerificationSessionRequiresInputEventNotification,
    )
    from stripe.events._v1_identity_verification_session_verified_event import (
        V1IdentityVerificationSessionVerifiedEventNotification,
    )
    from stripe.events._v1_invoice_created_event import (
        V1InvoiceCreatedEventNotification,
    )
    from stripe.events._v1_invoice_deleted_event import (
        V1InvoiceDeletedEventNotification,
    )
    from stripe.events._v1_invoice_discount_added_event import (
        V1InvoiceDiscountAddedEventNotification,
    )
    from stripe.events._v1_invoice_discount_removed_event import (
        V1InvoiceDiscountRemovedEventNotification,
    )
    from stripe.events._v1_invoice_finalization_failed_event import (
        V1InvoiceFinalizationFailedEventNotification,
    )
    from stripe.events._v1_invoice_finalized_event import (
        V1InvoiceFinalizedEventNotification,
    )
    from stripe.events._v1_invoiceitem_amount_changed_event import (
        V1InvoiceitemAmountChangedEventNotification,
    )
    from stripe.events._v1_invoiceitem_created_event import (
        V1InvoiceitemCreatedEventNotification,
    )
    from stripe.events._v1_invoiceitem_deleted_event import (
        V1InvoiceitemDeletedEventNotification,
    )
    from stripe.events._v1_invoiceitem_discount_added_event import (
        V1InvoiceitemDiscountAddedEventNotification,
    )
    from stripe.events._v1_invoiceitem_discount_removed_event import (
        V1InvoiceitemDiscountRemovedEventNotification,
    )
    from stripe.events._v1_invoice_line_item_added_event import (
        V1InvoiceLineItemAddedEventNotification,
    )
    from stripe.events._v1_invoice_line_item_pricing_changed_event import (
        V1InvoiceLineItemPricingChangedEventNotification,
    )
    from stripe.events._v1_invoice_line_item_quantity_changed_event import (
        V1InvoiceLineItemQuantityChangedEventNotification,
    )
    from stripe.events._v1_invoice_line_item_removed_event import (
        V1InvoiceLineItemRemovedEventNotification,
    )
    from stripe.events._v1_invoice_marked_uncollectible_event import (
        V1InvoiceMarkedUncollectibleEventNotification,
    )
    from stripe.events._v1_invoice_overdue_event import (
        V1InvoiceOverdueEventNotification,
    )
    from stripe.events._v1_invoice_overpaid_event import (
        V1InvoiceOverpaidEventNotification,
    )
    from stripe.events._v1_invoice_paid_event import (
        V1InvoicePaidEventNotification,
    )
    from stripe.events._v1_invoice_payment_action_required_event import (
        V1InvoicePaymentActionRequiredEventNotification,
    )
    from stripe.events._v1_invoice_payment_attempt_required_event import (
        V1InvoicePaymentAttemptRequiredEventNotification,
    )
    from stripe.events._v1_invoice_payment_canceled_event import (
        V1InvoicePaymentCanceledEventNotification,
    )
    from stripe.events._v1_invoice_payment_failed_event import (
        V1InvoicePaymentFailedEventNotification,
    )
    from stripe.events._v1_invoice_payment_open_event import (
        V1InvoicePaymentOpenEventNotification,
    )
    from stripe.events._v1_invoice_payment_paid_event import (
        V1InvoicePaymentPaidEventNotification,
    )
    from stripe.events._v1_invoice_payment_succeeded_event import (
        V1InvoicePaymentSucceededEventNotification,
    )
    from stripe.events._v1_invoice_sent_event import (
        V1InvoiceSentEventNotification,
    )
    from stripe.events._v1_invoice_upcoming_event import (
        V1InvoiceUpcomingEventNotification,
    )
    from stripe.events._v1_invoice_updated_event import (
        V1InvoiceUpdatedEventNotification,
    )
    from stripe.events._v1_invoice_voided_event import (
        V1InvoiceVoidedEventNotification,
    )
    from stripe.events._v1_invoice_will_be_due_event import (
        V1InvoiceWillBeDueEventNotification,
    )
    from stripe.events._v1_issuing_authorization_closed_event import (
        V1IssuingAuthorizationClosedEventNotification,
    )
    from stripe.events._v1_issuing_authorization_created_event import (
        V1IssuingAuthorizationCreatedEventNotification,
    )
    from stripe.events._v1_issuing_authorization_expired_event import (
        V1IssuingAuthorizationExpiredEventNotification,
    )
    from stripe.events._v1_issuing_authorization_request_event import (
        V1IssuingAuthorizationRequestEventNotification,
    )
    from stripe.events._v1_issuing_authorization_reversed_event import (
        V1IssuingAuthorizationReversedEventNotification,
    )
    from stripe.events._v1_issuing_authorization_updated_event import (
        V1IssuingAuthorizationUpdatedEventNotification,
    )
    from stripe.events._v1_issuing_card_activated_event import (
        V1IssuingCardActivatedEventNotification,
    )
    from stripe.events._v1_issuing_card_canceled_event import (
        V1IssuingCardCanceledEventNotification,
    )
    from stripe.events._v1_issuing_card_card_delivered_event import (
        V1IssuingCardCardDeliveredEventNotification,
    )
    from stripe.events._v1_issuing_card_card_delivery_failed_event import (
        V1IssuingCardCardDeliveryFailedEventNotification,
    )
    from stripe.events._v1_issuing_card_card_returned_event import (
        V1IssuingCardCardReturnedEventNotification,
    )
    from stripe.events._v1_issuing_card_card_shipped_event import (
        V1IssuingCardCardShippedEventNotification,
    )
    from stripe.events._v1_issuing_card_created_event import (
        V1IssuingCardCreatedEventNotification,
    )
    from stripe.events._v1_issuing_card_deactivated_event import (
        V1IssuingCardDeactivatedEventNotification,
    )
    from stripe.events._v1_issuing_cardholder_activated_event import (
        V1IssuingCardholderActivatedEventNotification,
    )
    from stripe.events._v1_issuing_cardholder_billing_address_changed_event import (
        V1IssuingCardholderBillingAddressChangedEventNotification,
    )
    from stripe.events._v1_issuing_cardholder_blocked_event import (
        V1IssuingCardholderBlockedEventNotification,
    )
    from stripe.events._v1_issuing_cardholder_created_event import (
        V1IssuingCardholderCreatedEventNotification,
    )
    from stripe.events._v1_issuing_cardholder_deactivated_event import (
        V1IssuingCardholderDeactivatedEventNotification,
    )
    from stripe.events._v1_issuing_cardholder_requirements_changed_event import (
        V1IssuingCardholderRequirementsChangedEventNotification,
    )
    from stripe.events._v1_issuing_cardholder_spending_controls_changed_event import (
        V1IssuingCardholderSpendingControlsChangedEventNotification,
    )
    from stripe.events._v1_issuing_cardholder_updated_event import (
        V1IssuingCardholderUpdatedEventNotification,
    )
    from stripe.events._v1_issuing_card_offline_pin_active_event import (
        V1IssuingCardOfflinePinActiveEventNotification,
    )
    from stripe.events._v1_issuing_card_offline_pin_blocked_event import (
        V1IssuingCardOfflinePinBlockedEventNotification,
    )
    from stripe.events._v1_issuing_card_offline_pin_updating_event import (
        V1IssuingCardOfflinePinUpdatingEventNotification,
    )
    from stripe.events._v1_issuing_card_online_pin_active_event import (
        V1IssuingCardOnlinePinActiveEventNotification,
    )
    from stripe.events._v1_issuing_card_online_pin_blocked_event import (
        V1IssuingCardOnlinePinBlockedEventNotification,
    )
    from stripe.events._v1_issuing_card_replaced_event import (
        V1IssuingCardReplacedEventNotification,
    )
    from stripe.events._v1_issuing_card_updated_event import (
        V1IssuingCardUpdatedEventNotification,
    )
    from stripe.events._v1_issuing_dispute_closed_event import (
        V1IssuingDisputeClosedEventNotification,
    )
    from stripe.events._v1_issuing_dispute_created_event import (
        V1IssuingDisputeCreatedEventNotification,
    )
    from stripe.events._v1_issuing_dispute_expired_event import (
        V1IssuingDisputeExpiredEventNotification,
    )
    from stripe.events._v1_issuing_dispute_funds_reinstated_event import (
        V1IssuingDisputeFundsReinstatedEventNotification,
    )
    from stripe.events._v1_issuing_dispute_funds_rescinded_event import (
        V1IssuingDisputeFundsRescindedEventNotification,
    )
    from stripe.events._v1_issuing_dispute_lost_event import (
        V1IssuingDisputeLostEventNotification,
    )
    from stripe.events._v1_issuing_dispute_submitted_event import (
        V1IssuingDisputeSubmittedEventNotification,
    )
    from stripe.events._v1_issuing_dispute_updated_event import (
        V1IssuingDisputeUpdatedEventNotification,
    )
    from stripe.events._v1_issuing_dispute_won_event import (
        V1IssuingDisputeWonEventNotification,
    )
    from stripe.events._v1_issuing_personalization_design_activated_event import (
        V1IssuingPersonalizationDesignActivatedEventNotification,
    )
    from stripe.events._v1_issuing_personalization_design_created_event import (
        V1IssuingPersonalizationDesignCreatedEventNotification,
    )
    from stripe.events._v1_issuing_personalization_design_deactivated_event import (
        V1IssuingPersonalizationDesignDeactivatedEventNotification,
    )
    from stripe.events._v1_issuing_personalization_design_rejected_event import (
        V1IssuingPersonalizationDesignRejectedEventNotification,
    )
    from stripe.events._v1_issuing_personalization_design_updated_event import (
        V1IssuingPersonalizationDesignUpdatedEventNotification,
    )
    from stripe.events._v1_issuing_token_activated_event import (
        V1IssuingTokenActivatedEventNotification,
    )
    from stripe.events._v1_issuing_token_created_event import (
        V1IssuingTokenCreatedEventNotification,
    )
    from stripe.events._v1_issuing_token_deleted_event import (
        V1IssuingTokenDeletedEventNotification,
    )
    from stripe.events._v1_issuing_token_migrated_event import (
        V1IssuingTokenMigratedEventNotification,
    )
    from stripe.events._v1_issuing_token_suspended_event import (
        V1IssuingTokenSuspendedEventNotification,
    )
    from stripe.events._v1_issuing_token_updated_event import (
        V1IssuingTokenUpdatedEventNotification,
    )
    from stripe.events._v1_issuing_transaction_created_event import (
        V1IssuingTransactionCreatedEventNotification,
    )
    from stripe.events._v1_issuing_transaction_dispute_linked_event import (
        V1IssuingTransactionDisputeLinkedEventNotification,
    )
    from stripe.events._v1_issuing_transaction_purchase_details_receipt_updated_event import (
        V1IssuingTransactionPurchaseDetailsReceiptUpdatedEventNotification,
    )
    from stripe.events._v1_issuing_transaction_updated_event import (
        V1IssuingTransactionUpdatedEventNotification,
    )
    from stripe.events._v1_mandate_active_event import (
        V1MandateActiveEventNotification,
    )
    from stripe.events._v1_mandate_inactive_event import (
        V1MandateInactiveEventNotification,
    )
    from stripe.events._v1_mandate_pending_event import (
        V1MandatePendingEventNotification,
    )
    from stripe.events._v1_mandate_updated_event import (
        V1MandateUpdatedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_anomalous_guaranteed_event import (
        V1PaymentAttemptRecordEntryAnomalousGuaranteedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_authenticated_event import (
        V1PaymentAttemptRecordEntryAuthenticatedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_authorized_event import (
        V1PaymentAttemptRecordEntryAuthorizedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_canceled_event import (
        V1PaymentAttemptRecordEntryCanceledEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_capture_initiated_event import (
        V1PaymentAttemptRecordEntryCaptureInitiatedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_capture_settled_event import (
        V1PaymentAttemptRecordEntryCaptureSettledEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_failed_event import (
        V1PaymentAttemptRecordEntryFailedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_guaranteed_event import (
        V1PaymentAttemptRecordEntryGuaranteedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_initiated_event import (
        V1PaymentAttemptRecordEntryInitiatedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_refunded_event import (
        V1PaymentAttemptRecordEntryRefundedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_refund_failed_event import (
        V1PaymentAttemptRecordEntryRefundFailedEventNotification,
    )
    from stripe.events._v1_payment_attempt_record_entry_refund_initiated_event import (
        V1PaymentAttemptRecordEntryRefundInitiatedEventNotification,
    )
    from stripe.events._v1_payment_intent_amount_capturable_updated_event import (
        V1PaymentIntentAmountCapturableUpdatedEventNotification,
    )
    from stripe.events._v1_payment_intent_canceled_event import (
        V1PaymentIntentCanceledEventNotification,
    )
    from stripe.events._v1_payment_intent_created_event import (
        V1PaymentIntentCreatedEventNotification,
    )
    from stripe.events._v1_payment_intent_partially_funded_event import (
        V1PaymentIntentPartiallyFundedEventNotification,
    )
    from stripe.events._v1_payment_intent_payment_failed_event import (
        V1PaymentIntentPaymentFailedEventNotification,
    )
    from stripe.events._v1_payment_intent_processing_event import (
        V1PaymentIntentProcessingEventNotification,
    )
    from stripe.events._v1_payment_intent_requires_action_event import (
        V1PaymentIntentRequiresActionEventNotification,
    )
    from stripe.events._v1_payment_intent_requires_capture_event import (
        V1PaymentIntentRequiresCaptureEventNotification,
    )
    from stripe.events._v1_payment_intent_requires_reauthorization_event import (
        V1PaymentIntentRequiresReauthorizationEventNotification,
    )
    from stripe.events._v1_payment_intent_succeeded_event import (
        V1PaymentIntentSucceededEventNotification,
    )
    from stripe.events._v1_payment_link_activated_event import (
        V1PaymentLinkActivatedEventNotification,
    )
    from stripe.events._v1_payment_link_created_event import (
        V1PaymentLinkCreatedEventNotification,
    )
    from stripe.events._v1_payment_link_deactivated_event import (
        V1PaymentLinkDeactivatedEventNotification,
    )
    from stripe.events._v1_payment_link_updated_event import (
        V1PaymentLinkUpdatedEventNotification,
    )
    from stripe.events._v1_payment_method_allow_redisplay_changed_event import (
        V1PaymentMethodAllowRedisplayChangedEventNotification,
    )
    from stripe.events._v1_payment_method_attached_event import (
        V1PaymentMethodAttachedEventNotification,
    )
    from stripe.events._v1_payment_method_automatically_updated_event import (
        V1PaymentMethodAutomaticallyUpdatedEventNotification,
    )
    from stripe.events._v1_payment_method_created_event import (
        V1PaymentMethodCreatedEventNotification,
    )
    from stripe.events._v1_payment_method_detached_event import (
        V1PaymentMethodDetachedEventNotification,
    )
    from stripe.events._v1_payment_method_updated_event import (
        V1PaymentMethodUpdatedEventNotification,
    )
    from stripe.events._v1_payout_canceled_event import (
        V1PayoutCanceledEventNotification,
    )
    from stripe.events._v1_payout_created_event import (
        V1PayoutCreatedEventNotification,
    )
    from stripe.events._v1_payout_failed_event import (
        V1PayoutFailedEventNotification,
    )
    from stripe.events._v1_payout_in_transit_event import (
        V1PayoutInTransitEventNotification,
    )
    from stripe.events._v1_payout_paid_event import (
        V1PayoutPaidEventNotification,
    )
    from stripe.events._v1_payout_reconciliation_completed_event import (
        V1PayoutReconciliationCompletedEventNotification,
    )
    from stripe.events._v1_payout_updated_event import (
        V1PayoutUpdatedEventNotification,
    )
    from stripe.events._v1_person_address_changed_event import (
        V1PersonAddressChangedEventNotification,
    )
    from stripe.events._v1_person_created_event import (
        V1PersonCreatedEventNotification,
    )
    from stripe.events._v1_person_deleted_event import (
        V1PersonDeletedEventNotification,
    )
    from stripe.events._v1_person_id_number_changed_event import (
        V1PersonIdNumberChangedEventNotification,
    )
    from stripe.events._v1_person_relationship_changed_event import (
        V1PersonRelationshipChangedEventNotification,
    )
    from stripe.events._v1_person_requirements_changed_event import (
        V1PersonRequirementsChangedEventNotification,
    )
    from stripe.events._v1_person_updated_event import (
        V1PersonUpdatedEventNotification,
    )
    from stripe.events._v1_plan_created_event import (
        V1PlanCreatedEventNotification,
    )
    from stripe.events._v1_plan_deleted_event import (
        V1PlanDeletedEventNotification,
    )
    from stripe.events._v1_plan_updated_event import (
        V1PlanUpdatedEventNotification,
    )
    from stripe.events._v1_price_activated_event import (
        V1PriceActivatedEventNotification,
    )
    from stripe.events._v1_price_created_event import (
        V1PriceCreatedEventNotification,
    )
    from stripe.events._v1_price_deactivated_event import (
        V1PriceDeactivatedEventNotification,
    )
    from stripe.events._v1_price_deleted_event import (
        V1PriceDeletedEventNotification,
    )
    from stripe.events._v1_price_lookup_key_changed_event import (
        V1PriceLookupKeyChangedEventNotification,
    )
    from stripe.events._v1_price_tax_behavior_changed_event import (
        V1PriceTaxBehaviorChangedEventNotification,
    )
    from stripe.events._v1_price_updated_event import (
        V1PriceUpdatedEventNotification,
    )
    from stripe.events._v1_product_activated_event import (
        V1ProductActivatedEventNotification,
    )
    from stripe.events._v1_product_created_event import (
        V1ProductCreatedEventNotification,
    )
    from stripe.events._v1_product_deactivated_event import (
        V1ProductDeactivatedEventNotification,
    )
    from stripe.events._v1_product_default_price_changed_event import (
        V1ProductDefaultPriceChangedEventNotification,
    )
    from stripe.events._v1_product_deleted_event import (
        V1ProductDeletedEventNotification,
    )
    from stripe.events._v1_product_tax_code_changed_event import (
        V1ProductTaxCodeChangedEventNotification,
    )
    from stripe.events._v1_product_updated_event import (
        V1ProductUpdatedEventNotification,
    )
    from stripe.events._v1_promotion_code_created_event import (
        V1PromotionCodeCreatedEventNotification,
    )
    from stripe.events._v1_promotion_code_fully_redeemed_event import (
        V1PromotionCodeFullyRedeemedEventNotification,
    )
    from stripe.events._v1_promotion_code_updated_event import (
        V1PromotionCodeUpdatedEventNotification,
    )
    from stripe.events._v1_quote_accepted_event import (
        V1QuoteAcceptedEventNotification,
    )
    from stripe.events._v1_quote_canceled_event import (
        V1QuoteCanceledEventNotification,
    )
    from stripe.events._v1_quote_created_event import (
        V1QuoteCreatedEventNotification,
    )
    from stripe.events._v1_quote_finalized_event import (
        V1QuoteFinalizedEventNotification,
    )
    from stripe.events._v1_radar_early_fraud_warning_actionable_changed_event import (
        V1RadarEarlyFraudWarningActionableChangedEventNotification,
    )
    from stripe.events._v1_radar_early_fraud_warning_created_event import (
        V1RadarEarlyFraudWarningCreatedEventNotification,
    )
    from stripe.events._v1_radar_early_fraud_warning_updated_event import (
        V1RadarEarlyFraudWarningUpdatedEventNotification,
    )
    from stripe.events._v1_refund_canceled_event import (
        V1RefundCanceledEventNotification,
    )
    from stripe.events._v1_refund_created_event import (
        V1RefundCreatedEventNotification,
    )
    from stripe.events._v1_refund_failed_event import (
        V1RefundFailedEventNotification,
    )
    from stripe.events._v1_refund_pending_event import (
        V1RefundPendingEventNotification,
    )
    from stripe.events._v1_refund_requires_action_event import (
        V1RefundRequiresActionEventNotification,
    )
    from stripe.events._v1_refund_succeeded_event import (
        V1RefundSucceededEventNotification,
    )
    from stripe.events._v1_refund_updated_event import (
        V1RefundUpdatedEventNotification,
    )
    from stripe.events._v1_reporting_report_type_data_available_event import (
        V1ReportingReportTypeDataAvailableEventNotification,
    )
    from stripe.events._v1_reserve_hold_release_schedule_changed_event import (
        V1ReserveHoldReleaseScheduleChangedEventNotification,
    )
    from stripe.events._v1_reserve_plan_percent_changed_event import (
        V1ReservePlanPercentChangedEventNotification,
    )
    from stripe.events._v1_review_approved_event import (
        V1ReviewApprovedEventNotification,
    )
    from stripe.events._v1_review_closed_event import (
        V1ReviewClosedEventNotification,
    )
    from stripe.events._v1_review_opened_event import (
        V1ReviewOpenedEventNotification,
    )
    from stripe.events._v1_setup_intent_canceled_event import (
        V1SetupIntentCanceledEventNotification,
    )
    from stripe.events._v1_setup_intent_created_event import (
        V1SetupIntentCreatedEventNotification,
    )
    from stripe.events._v1_setup_intent_processing_event import (
        V1SetupIntentProcessingEventNotification,
    )
    from stripe.events._v1_setup_intent_requires_action_event import (
        V1SetupIntentRequiresActionEventNotification,
    )
    from stripe.events._v1_setup_intent_requires_confirmation_event import (
        V1SetupIntentRequiresConfirmationEventNotification,
    )
    from stripe.events._v1_setup_intent_requires_payment_method_event import (
        V1SetupIntentRequiresPaymentMethodEventNotification,
    )
    from stripe.events._v1_setup_intent_setup_failed_event import (
        V1SetupIntentSetupFailedEventNotification,
    )
    from stripe.events._v1_setup_intent_succeeded_event import (
        V1SetupIntentSucceededEventNotification,
    )
    from stripe.events._v1_sigma_scheduled_query_run_created_event import (
        V1SigmaScheduledQueryRunCreatedEventNotification,
    )
    from stripe.events._v1_source_canceled_event import (
        V1SourceCanceledEventNotification,
    )
    from stripe.events._v1_source_chargeable_event import (
        V1SourceChargeableEventNotification,
    )
    from stripe.events._v1_source_consumed_event import (
        V1SourceConsumedEventNotification,
    )
    from stripe.events._v1_source_failed_event import (
        V1SourceFailedEventNotification,
    )
    from stripe.events._v1_source_mandate_notification_pending_event import (
        V1SourceMandateNotificationPendingEventNotification,
    )
    from stripe.events._v1_source_mandate_notification_submitted_event import (
        V1SourceMandateNotificationSubmittedEventNotification,
    )
    from stripe.events._v1_source_mandate_revoked_event import (
        V1SourceMandateRevokedEventNotification,
    )
    from stripe.events._v1_source_pending_event import (
        V1SourcePendingEventNotification,
    )
    from stripe.events._v1_source_refund_attributes_required_event import (
        V1SourceRefundAttributesRequiredEventNotification,
    )
    from stripe.events._v1_source_transaction_failed_event import (
        V1SourceTransactionFailedEventNotification,
    )
    from stripe.events._v1_source_transaction_pending_event import (
        V1SourceTransactionPendingEventNotification,
    )
    from stripe.events._v1_source_transaction_succeeded_event import (
        V1SourceTransactionSucceededEventNotification,
    )
    from stripe.events._v1_subscription_schedule_aborted_event import (
        V1SubscriptionScheduleAbortedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_canceled_event import (
        V1SubscriptionScheduleCanceledEventNotification,
    )
    from stripe.events._v1_subscription_schedule_completed_event import (
        V1SubscriptionScheduleCompletedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_created_event import (
        V1SubscriptionScheduleCreatedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_expiring_event import (
        V1SubscriptionScheduleExpiringEventNotification,
    )
    from stripe.events._v1_subscription_schedule_phase_added_event import (
        V1SubscriptionSchedulePhaseAddedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_phase_default_tax_rates_changed_event import (
        V1SubscriptionSchedulePhaseDefaultTaxRatesChangedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_phase_end_date_changed_event import (
        V1SubscriptionSchedulePhaseEndDateChangedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_phase_removed_event import (
        V1SubscriptionSchedulePhaseRemovedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_phase_started_event import (
        V1SubscriptionSchedulePhaseStartedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_phase_trial_end_changed_event import (
        V1SubscriptionSchedulePhaseTrialEndChangedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_released_event import (
        V1SubscriptionScheduleReleasedEventNotification,
    )
    from stripe.events._v1_subscription_schedule_updated_event import (
        V1SubscriptionScheduleUpdatedEventNotification,
    )
    from stripe.events._v1_tax_rate_activated_event import (
        V1TaxRateActivatedEventNotification,
    )
    from stripe.events._v1_tax_rate_created_event import (
        V1TaxRateCreatedEventNotification,
    )
    from stripe.events._v1_tax_rate_deactivated_event import (
        V1TaxRateDeactivatedEventNotification,
    )
    from stripe.events._v1_tax_rate_updated_event import (
        V1TaxRateUpdatedEventNotification,
    )
    from stripe.events._v1_tax_settings_active_event import (
        V1TaxSettingsActiveEventNotification,
    )
    from stripe.events._v1_tax_settings_pending_event import (
        V1TaxSettingsPendingEventNotification,
    )
    from stripe.events._v1_tax_settings_updated_event import (
        V1TaxSettingsUpdatedEventNotification,
    )
    from stripe.events._v1_terminal_reader_action_failed_event import (
        V1TerminalReaderActionFailedEventNotification,
    )
    from stripe.events._v1_terminal_reader_action_succeeded_event import (
        V1TerminalReaderActionSucceededEventNotification,
    )
    from stripe.events._v1_terminal_reader_action_updated_event import (
        V1TerminalReaderActionUpdatedEventNotification,
    )
    from stripe.events._v1_test_helpers_test_clock_advancing_event import (
        V1TestHelpersTestClockAdvancingEventNotification,
    )
    from stripe.events._v1_test_helpers_test_clock_created_event import (
        V1TestHelpersTestClockCreatedEventNotification,
    )
    from stripe.events._v1_test_helpers_test_clock_deleted_event import (
        V1TestHelpersTestClockDeletedEventNotification,
    )
    from stripe.events._v1_test_helpers_test_clock_internal_failure_event import (
        V1TestHelpersTestClockInternalFailureEventNotification,
    )
    from stripe.events._v1_test_helpers_test_clock_ready_event import (
        V1TestHelpersTestClockReadyEventNotification,
    )
    from stripe.events._v1_topup_canceled_event import (
        V1TopupCanceledEventNotification,
    )
    from stripe.events._v1_topup_created_event import (
        V1TopupCreatedEventNotification,
    )
    from stripe.events._v1_topup_failed_event import (
        V1TopupFailedEventNotification,
    )
    from stripe.events._v1_topup_reversed_event import (
        V1TopupReversedEventNotification,
    )
    from stripe.events._v1_topup_succeeded_event import (
        V1TopupSucceededEventNotification,
    )
    from stripe.events._v1_transfer_created_event import (
        V1TransferCreatedEventNotification,
    )
    from stripe.events._v1_transfer_reversed_event import (
        V1TransferReversedEventNotification,
    )
    from stripe.events._v1_transfer_updated_event import (
        V1TransferUpdatedEventNotification,
    )
    from stripe.events._v1_treasury_received_debit_failed_event import (
        V1TreasuryReceivedDebitFailedEventNotification,
    )
    from stripe.events._v1_treasury_received_debit_succeeded_event import (
        V1TreasuryReceivedDebitSucceededEventNotification,
    )
    from stripe.events._v2_billing_contract_activated_event import (
        V2BillingContractActivatedEventNotification,
    )
    from stripe.events._v2_billing_contract_canceled_event import (
        V2BillingContractCanceledEventNotification,
    )
    from stripe.events._v2_billing_contract_collection_blocked_event import (
        V2BillingContractCollectionBlockedEventNotification,
    )
    from stripe.events._v2_billing_contract_collection_current_event import (
        V2BillingContractCollectionCurrentEventNotification,
    )
    from stripe.events._v2_billing_contract_collection_past_due_event import (
        V2BillingContractCollectionPastDueEventNotification,
    )
    from stripe.events._v2_billing_contract_collection_unpaid_event import (
        V2BillingContractCollectionUnpaidEventNotification,
    )
    from stripe.events._v2_billing_contract_created_event import (
        V2BillingContractCreatedEventNotification,
    )
    from stripe.events._v2_billing_contract_ended_event import (
        V2BillingContractEndedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_created_event import (
        V2BillingContractTermCreatedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_deleted_event import (
        V2BillingContractTermDeletedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_pricing_override_ended_event import (
        V2BillingContractTermPricingOverrideEndedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_pricing_override_started_event import (
        V2BillingContractTermPricingOverrideStartedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_recurring_price_ended_event import (
        V2BillingContractTermRecurringPriceEndedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_recurring_price_started_event import (
        V2BillingContractTermRecurringPriceStartedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_scheduled_fee_service_period_ended_event import (
        V2BillingContractTermScheduledFeeServicePeriodEndedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_scheduled_fee_service_period_started_event import (
        V2BillingContractTermScheduledFeeServicePeriodStartedEventNotification,
    )
    from stripe.events._v2_billing_contract_term_updated_event import (
        V2BillingContractTermUpdatedEventNotification,
    )
    from stripe.events._v2_billing_contract_updated_event import (
        V2BillingContractUpdatedEventNotification,
    )
    from stripe.events._v2_billing_licensed_item_created_event import (
        V2BillingLicensedItemCreatedEventNotification,
    )
    from stripe.events._v2_billing_licensed_item_updated_event import (
        V2BillingLicensedItemUpdatedEventNotification,
    )
    from stripe.events._v2_billing_license_fee_created_event import (
        V2BillingLicenseFeeCreatedEventNotification,
    )
    from stripe.events._v2_billing_license_fee_updated_event import (
        V2BillingLicenseFeeUpdatedEventNotification,
    )
    from stripe.events._v2_billing_license_fee_version_created_event import (
        V2BillingLicenseFeeVersionCreatedEventNotification,
    )
    from stripe.events._v2_billing_metered_item_created_event import (
        V2BillingMeteredItemCreatedEventNotification,
    )
    from stripe.events._v2_billing_metered_item_updated_event import (
        V2BillingMeteredItemUpdatedEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_component_created_event import (
        V2BillingPricingPlanComponentCreatedEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_component_updated_event import (
        V2BillingPricingPlanComponentUpdatedEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_created_event import (
        V2BillingPricingPlanCreatedEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_subscription_collection_awaiting_customer_action_event import (
        V2BillingPricingPlanSubscriptionCollectionAwaitingCustomerActionEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_subscription_collection_current_event import (
        V2BillingPricingPlanSubscriptionCollectionCurrentEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_subscription_collection_past_due_event import (
        V2BillingPricingPlanSubscriptionCollectionPastDueEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_subscription_collection_paused_event import (
        V2BillingPricingPlanSubscriptionCollectionPausedEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_subscription_collection_unpaid_event import (
        V2BillingPricingPlanSubscriptionCollectionUnpaidEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_subscription_servicing_activated_event import (
        V2BillingPricingPlanSubscriptionServicingActivatedEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_subscription_servicing_canceled_event import (
        V2BillingPricingPlanSubscriptionServicingCanceledEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_subscription_servicing_paused_event import (
        V2BillingPricingPlanSubscriptionServicingPausedEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_updated_event import (
        V2BillingPricingPlanUpdatedEventNotification,
    )
    from stripe.events._v2_billing_pricing_plan_version_created_event import (
        V2BillingPricingPlanVersionCreatedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_created_event import (
        V2BillingRateCardCreatedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_custom_pricing_unit_overage_rate_created_event import (
        V2BillingRateCardCustomPricingUnitOverageRateCreatedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_rate_created_event import (
        V2BillingRateCardRateCreatedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_activated_event import (
        V2BillingRateCardSubscriptionActivatedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_canceled_event import (
        V2BillingRateCardSubscriptionCanceledEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_collection_awaiting_customer_action_event import (
        V2BillingRateCardSubscriptionCollectionAwaitingCustomerActionEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_collection_current_event import (
        V2BillingRateCardSubscriptionCollectionCurrentEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_collection_past_due_event import (
        V2BillingRateCardSubscriptionCollectionPastDueEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_collection_paused_event import (
        V2BillingRateCardSubscriptionCollectionPausedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_collection_unpaid_event import (
        V2BillingRateCardSubscriptionCollectionUnpaidEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_servicing_activated_event import (
        V2BillingRateCardSubscriptionServicingActivatedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_servicing_canceled_event import (
        V2BillingRateCardSubscriptionServicingCanceledEventNotification,
    )
    from stripe.events._v2_billing_rate_card_subscription_servicing_paused_event import (
        V2BillingRateCardSubscriptionServicingPausedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_updated_event import (
        V2BillingRateCardUpdatedEventNotification,
    )
    from stripe.events._v2_billing_rate_card_version_created_event import (
        V2BillingRateCardVersionCreatedEventNotification,
    )
    from stripe.events._v2_commerce_product_catalog_imports_failed_event import (
        V2CommerceProductCatalogImportsFailedEventNotification,
    )
    from stripe.events._v2_commerce_product_catalog_imports_processing_event import (
        V2CommerceProductCatalogImportsProcessingEventNotification,
    )
    from stripe.events._v2_commerce_product_catalog_imports_succeeded_event import (
        V2CommerceProductCatalogImportsSucceededEventNotification,
    )
    from stripe.events._v2_commerce_product_catalog_imports_succeeded_with_errors_event import (
        V2CommerceProductCatalogImportsSucceededWithErrorsEventNotification,
    )
    from stripe.events._v2_core_account_closed_event import (
        V2CoreAccountClosedEventNotification,
    )
    from stripe.events._v2_core_account_connected_event import (
        V2CoreAccountConnectedEventNotification,
    )
    from stripe.events._v2_core_account_created_event import (
        V2CoreAccountCreatedEventNotification,
    )
    from stripe.events._v2_core_account_disconnected_event import (
        V2CoreAccountDisconnectedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_card_creator_capability_status_updated_event import (
        V2CoreAccountIncludingConfigurationCardCreatorCapabilityStatusUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_card_creator_updated_event import (
        V2CoreAccountIncludingConfigurationCardCreatorUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_customer_capability_status_updated_event import (
        V2CoreAccountIncludingConfigurationCustomerCapabilityStatusUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_customer_updated_event import (
        V2CoreAccountIncludingConfigurationCustomerUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_merchant_capability_status_updated_event import (
        V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_merchant_updated_event import (
        V2CoreAccountIncludingConfigurationMerchantUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_money_manager_capability_status_updated_event import (
        V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_money_manager_updated_event import (
        V2CoreAccountIncludingConfigurationMoneyManagerUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_recipient_capability_status_updated_event import (
        V2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_configuration_recipient_updated_event import (
        V2CoreAccountIncludingConfigurationRecipientUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_defaults_updated_event import (
        V2CoreAccountIncludingDefaultsUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_future_requirements_updated_event import (
        V2CoreAccountIncludingFutureRequirementsUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_identity_updated_event import (
        V2CoreAccountIncludingIdentityUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_including_requirements_updated_event import (
        V2CoreAccountIncludingRequirementsUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_link_returned_event import (
        V2CoreAccountLinkReturnedEventNotification,
    )
    from stripe.events._v2_core_account_merge_created_event import (
        V2CoreAccountMergeCreatedEventNotification,
    )
    from stripe.events._v2_core_account_merge_failed_event import (
        V2CoreAccountMergeFailedEventNotification,
    )
    from stripe.events._v2_core_account_merge_pending_event import (
        V2CoreAccountMergePendingEventNotification,
    )
    from stripe.events._v2_core_account_merge_reverted_event import (
        V2CoreAccountMergeRevertedEventNotification,
    )
    from stripe.events._v2_core_account_merge_succeeded_event import (
        V2CoreAccountMergeSucceededEventNotification,
    )
    from stripe.events._v2_core_account_merge_updated_event import (
        V2CoreAccountMergeUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_person_created_event import (
        V2CoreAccountPersonCreatedEventNotification,
    )
    from stripe.events._v2_core_account_person_deleted_event import (
        V2CoreAccountPersonDeletedEventNotification,
    )
    from stripe.events._v2_core_account_person_updated_event import (
        V2CoreAccountPersonUpdatedEventNotification,
    )
    from stripe.events._v2_core_account_signals_fraudulent_website_ready_event import (
        V2CoreAccountSignalsFraudulentWebsiteReadyEventNotification,
    )
    from stripe.events._v2_core_account_updated_event import (
        V2CoreAccountUpdatedEventNotification,
    )
    from stripe.events._v2_core_approval_request_approved_event import (
        V2CoreApprovalRequestApprovedEventNotification,
    )
    from stripe.events._v2_core_approval_request_canceled_event import (
        V2CoreApprovalRequestCanceledEventNotification,
    )
    from stripe.events._v2_core_approval_request_created_event import (
        V2CoreApprovalRequestCreatedEventNotification,
    )
    from stripe.events._v2_core_approval_request_expired_event import (
        V2CoreApprovalRequestExpiredEventNotification,
    )
    from stripe.events._v2_core_approval_request_failed_event import (
        V2CoreApprovalRequestFailedEventNotification,
    )
    from stripe.events._v2_core_approval_request_rejected_event import (
        V2CoreApprovalRequestRejectedEventNotification,
    )
    from stripe.events._v2_core_approval_request_succeeded_event import (
        V2CoreApprovalRequestSucceededEventNotification,
    )
    from stripe.events._v2_core_batch_job_batch_failed_event import (
        V2CoreBatchJobBatchFailedEventNotification,
    )
    from stripe.events._v2_core_batch_job_canceled_event import (
        V2CoreBatchJobCanceledEventNotification,
    )
    from stripe.events._v2_core_batch_job_completed_event import (
        V2CoreBatchJobCompletedEventNotification,
    )
    from stripe.events._v2_core_batch_job_created_event import (
        V2CoreBatchJobCreatedEventNotification,
    )
    from stripe.events._v2_core_batch_job_ready_for_upload_event import (
        V2CoreBatchJobReadyForUploadEventNotification,
    )
    from stripe.events._v2_core_batch_job_timeout_event import (
        V2CoreBatchJobTimeoutEventNotification,
    )
    from stripe.events._v2_core_batch_job_updated_event import (
        V2CoreBatchJobUpdatedEventNotification,
    )
    from stripe.events._v2_core_batch_job_upload_timeout_event import (
        V2CoreBatchJobUploadTimeoutEventNotification,
    )
    from stripe.events._v2_core_batch_job_validating_event import (
        V2CoreBatchJobValidatingEventNotification,
    )
    from stripe.events._v2_core_batch_job_validation_failed_event import (
        V2CoreBatchJobValidationFailedEventNotification,
    )
    from stripe.events._v2_core_claimable_sandbox_claimed_event import (
        V2CoreClaimableSandboxClaimedEventNotification,
    )
    from stripe.events._v2_core_claimable_sandbox_created_event import (
        V2CoreClaimableSandboxCreatedEventNotification,
    )
    from stripe.events._v2_core_claimable_sandbox_expired_event import (
        V2CoreClaimableSandboxExpiredEventNotification,
    )
    from stripe.events._v2_core_claimable_sandbox_expiring_event import (
        V2CoreClaimableSandboxExpiringEventNotification,
    )
    from stripe.events._v2_core_claimable_sandbox_updated_event import (
        V2CoreClaimableSandboxUpdatedEventNotification,
    )
    from stripe.events._v2_core_event_destination_ping_event import (
        V2CoreEventDestinationPingEventNotification,
    )
    from stripe.events._v2_core_health_api_error_firing_event import (
        V2CoreHealthApiErrorFiringEventNotification,
    )
    from stripe.events._v2_core_health_api_error_resolved_event import (
        V2CoreHealthApiErrorResolvedEventNotification,
    )
    from stripe.events._v2_core_health_api_latency_firing_event import (
        V2CoreHealthApiLatencyFiringEventNotification,
    )
    from stripe.events._v2_core_health_api_latency_resolved_event import (
        V2CoreHealthApiLatencyResolvedEventNotification,
    )
    from stripe.events._v2_core_health_authorization_rate_drop_firing_event import (
        V2CoreHealthAuthorizationRateDropFiringEventNotification,
    )
    from stripe.events._v2_core_health_authorization_rate_drop_resolved_event import (
        V2CoreHealthAuthorizationRateDropResolvedEventNotification,
    )
    from stripe.events._v2_core_health_custom_payment_method_adapter_degraded_firing_event import (
        V2CoreHealthCustomPaymentMethodAdapterDegradedFiringEventNotification,
    )
    from stripe.events._v2_core_health_custom_payment_method_adapter_degraded_resolved_event import (
        V2CoreHealthCustomPaymentMethodAdapterDegradedResolvedEventNotification,
    )
    from stripe.events._v2_core_health_elements_error_firing_event import (
        V2CoreHealthElementsErrorFiringEventNotification,
    )
    from stripe.events._v2_core_health_elements_error_resolved_event import (
        V2CoreHealthElementsErrorResolvedEventNotification,
    )
    from stripe.events._v2_core_health_event_generation_failure_resolved_event import (
        V2CoreHealthEventGenerationFailureResolvedEventNotification,
    )
    from stripe.events._v2_core_health_fraud_rate_increased_event import (
        V2CoreHealthFraudRateIncreasedEventNotification,
    )
    from stripe.events._v2_core_health_invoice_count_dropped_firing_event import (
        V2CoreHealthInvoiceCountDroppedFiringEventNotification,
    )
    from stripe.events._v2_core_health_invoice_count_dropped_resolved_event import (
        V2CoreHealthInvoiceCountDroppedResolvedEventNotification,
    )
    from stripe.events._v2_core_health_issuing_authorization_request_errors_firing_event import (
        V2CoreHealthIssuingAuthorizationRequestErrorsFiringEventNotification,
    )
    from stripe.events._v2_core_health_issuing_authorization_request_errors_resolved_event import (
        V2CoreHealthIssuingAuthorizationRequestErrorsResolvedEventNotification,
    )
    from stripe.events._v2_core_health_issuing_authorization_request_timeout_firing_event import (
        V2CoreHealthIssuingAuthorizationRequestTimeoutFiringEventNotification,
    )
    from stripe.events._v2_core_health_issuing_authorization_request_timeout_resolved_event import (
        V2CoreHealthIssuingAuthorizationRequestTimeoutResolvedEventNotification,
    )
    from stripe.events._v2_core_health_meter_event_summaries_delayed_firing_event import (
        V2CoreHealthMeterEventSummariesDelayedFiringEventNotification,
    )
    from stripe.events._v2_core_health_meter_event_summaries_delayed_resolved_event import (
        V2CoreHealthMeterEventSummariesDelayedResolvedEventNotification,
    )
    from stripe.events._v2_core_health_metronome_notification_latency_firing_event import (
        V2CoreHealthMetronomeNotificationLatencyFiringEventNotification,
    )
    from stripe.events._v2_core_health_metronome_notification_latency_resolved_event import (
        V2CoreHealthMetronomeNotificationLatencyResolvedEventNotification,
    )
    from stripe.events._v2_core_health_payment_method_error_firing_event import (
        V2CoreHealthPaymentMethodErrorFiringEventNotification,
    )
    from stripe.events._v2_core_health_payment_method_error_resolved_event import (
        V2CoreHealthPaymentMethodErrorResolvedEventNotification,
    )
    from stripe.events._v2_core_health_payment_method_maintenance_window_rescheduled_event import (
        V2CoreHealthPaymentMethodMaintenanceWindowRescheduledEventNotification,
    )
    from stripe.events._v2_core_health_payment_method_maintenance_window_scheduled_event import (
        V2CoreHealthPaymentMethodMaintenanceWindowScheduledEventNotification,
    )
    from stripe.events._v2_core_health_sepa_debit_delayed_firing_event import (
        V2CoreHealthSepaDebitDelayedFiringEventNotification,
    )
    from stripe.events._v2_core_health_sepa_debit_delayed_resolved_event import (
        V2CoreHealthSepaDebitDelayedResolvedEventNotification,
    )
    from stripe.events._v2_core_health_traffic_volume_drop_firing_event import (
        V2CoreHealthTrafficVolumeDropFiringEventNotification,
    )
    from stripe.events._v2_core_health_traffic_volume_drop_resolved_event import (
        V2CoreHealthTrafficVolumeDropResolvedEventNotification,
    )
    from stripe.events._v2_core_health_webhook_latency_firing_event import (
        V2CoreHealthWebhookLatencyFiringEventNotification,
    )
    from stripe.events._v2_core_health_webhook_latency_resolved_event import (
        V2CoreHealthWebhookLatencyResolvedEventNotification,
    )
    from stripe.events._v2_core_vault_network_token_activated_event import (
        V2CoreVaultNetworkTokenActivatedEventNotification,
    )
    from stripe.events._v2_core_vault_network_token_authorization_requirements_changed_event import (
        V2CoreVaultNetworkTokenAuthorizationRequirementsChangedEventNotification,
    )
    from stripe.events._v2_core_vault_network_token_deactivated_event import (
        V2CoreVaultNetworkTokenDeactivatedEventNotification,
    )
    from stripe.events._v2_core_vault_network_token_details_updated_event import (
        V2CoreVaultNetworkTokenDetailsUpdatedEventNotification,
    )
    from stripe.events._v2_core_vault_network_token_suspended_event import (
        V2CoreVaultNetworkTokenSuspendedEventNotification,
    )
    from stripe.events._v2_core_vault_network_token_underlying_card_updated_event import (
        V2CoreVaultNetworkTokenUnderlyingCardUpdatedEventNotification,
    )
    from stripe.events._v2_core_vault_outbound_route_created_event import (
        V2CoreVaultOutboundRouteCreatedEventNotification,
    )
    from stripe.events._v2_core_vault_outbound_route_deleted_event import (
        V2CoreVaultOutboundRouteDeletedEventNotification,
    )
    from stripe.events._v2_core_vault_outbound_route_updated_event import (
        V2CoreVaultOutboundRouteUpdatedEventNotification,
    )
    from stripe.events._v2_data_query_run_created_event import (
        V2DataQueryRunCreatedEventNotification,
    )
    from stripe.events._v2_data_query_run_failed_event import (
        V2DataQueryRunFailedEventNotification,
    )
    from stripe.events._v2_data_query_run_succeeded_event import (
        V2DataQueryRunSucceededEventNotification,
    )
    from stripe.events._v2_data_query_run_updated_event import (
        V2DataQueryRunUpdatedEventNotification,
    )
    from stripe.events._v2_data_reporting_query_run_created_event import (
        V2DataReportingQueryRunCreatedEventNotification,
    )
    from stripe.events._v2_data_reporting_query_run_failed_event import (
        V2DataReportingQueryRunFailedEventNotification,
    )
    from stripe.events._v2_data_reporting_query_run_succeeded_event import (
        V2DataReportingQueryRunSucceededEventNotification,
    )
    from stripe.events._v2_data_reporting_query_run_updated_event import (
        V2DataReportingQueryRunUpdatedEventNotification,
    )
    from stripe.events._v2_data_report_run_created_event import (
        V2DataReportRunCreatedEventNotification,
    )
    from stripe.events._v2_data_report_run_failed_event import (
        V2DataReportRunFailedEventNotification,
    )
    from stripe.events._v2_data_report_run_succeeded_event import (
        V2DataReportRunSucceededEventNotification,
    )
    from stripe.events._v2_data_report_run_updated_event import (
        V2DataReportRunUpdatedEventNotification,
    )
    from stripe.events._v2_extend_extension_run_failed_event import (
        V2ExtendExtensionRunFailedEventNotification,
    )
    from stripe.events._v2_extend_object_definition_created_event import (
        V2ExtendObjectDefinitionCreatedEventNotification,
    )
    from stripe.events._v2_extend_object_definition_version_created_event import (
        V2ExtendObjectDefinitionVersionCreatedEventNotification,
    )
    from stripe.events._v2_extend_workflow_run_failed_event import (
        V2ExtendWorkflowRunFailedEventNotification,
    )
    from stripe.events._v2_extend_workflow_run_started_event import (
        V2ExtendWorkflowRunStartedEventNotification,
    )
    from stripe.events._v2_extend_workflow_run_succeeded_event import (
        V2ExtendWorkflowRunSucceededEventNotification,
    )
    from stripe.events._v2_iam_api_key_created_event import (
        V2IamApiKeyCreatedEventNotification,
    )
    from stripe.events._v2_iam_api_key_default_secret_revealed_event import (
        V2IamApiKeyDefaultSecretRevealedEventNotification,
    )
    from stripe.events._v2_iam_api_key_expired_event import (
        V2IamApiKeyExpiredEventNotification,
    )
    from stripe.events._v2_iam_api_key_permissions_updated_event import (
        V2IamApiKeyPermissionsUpdatedEventNotification,
    )
    from stripe.events._v2_iam_api_key_rotated_event import (
        V2IamApiKeyRotatedEventNotification,
    )
    from stripe.events._v2_iam_api_key_updated_event import (
        V2IamApiKeyUpdatedEventNotification,
    )
    from stripe.events._v2_iam_stripe_access_grant_approved_event import (
        V2IamStripeAccessGrantApprovedEventNotification,
    )
    from stripe.events._v2_iam_stripe_access_grant_canceled_event import (
        V2IamStripeAccessGrantCanceledEventNotification,
    )
    from stripe.events._v2_iam_stripe_access_grant_denied_event import (
        V2IamStripeAccessGrantDeniedEventNotification,
    )
    from stripe.events._v2_iam_stripe_access_grant_removed_event import (
        V2IamStripeAccessGrantRemovedEventNotification,
    )
    from stripe.events._v2_iam_stripe_access_grant_requested_event import (
        V2IamStripeAccessGrantRequestedEventNotification,
    )
    from stripe.events._v2_iam_stripe_access_grant_updated_event import (
        V2IamStripeAccessGrantUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_adjustment_created_event import (
        V2MoneyManagementAdjustmentCreatedEventNotification,
    )
    from stripe.events._v2_money_management_debit_dispute_failed_event import (
        V2MoneyManagementDebitDisputeFailedEventNotification,
    )
    from stripe.events._v2_money_management_debit_dispute_submitted_event import (
        V2MoneyManagementDebitDisputeSubmittedEventNotification,
    )
    from stripe.events._v2_money_management_debit_dispute_succeeded_event import (
        V2MoneyManagementDebitDisputeSucceededEventNotification,
    )
    from stripe.events._v2_money_management_dispute_adjustment_created_event import (
        V2MoneyManagementDisputeAdjustmentCreatedEventNotification,
    )
    from stripe.events._v2_money_management_dispute_created_event import (
        V2MoneyManagementDisputeCreatedEventNotification,
    )
    from stripe.events._v2_money_management_dispute_lost_event import (
        V2MoneyManagementDisputeLostEventNotification,
    )
    from stripe.events._v2_money_management_dispute_updated_event import (
        V2MoneyManagementDisputeUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_dispute_won_event import (
        V2MoneyManagementDisputeWonEventNotification,
    )
    from stripe.events._v2_money_management_earned_credit_succeeded_event import (
        V2MoneyManagementEarnedCreditSucceededEventNotification,
    )
    from stripe.events._v2_money_management_financial_account_created_event import (
        V2MoneyManagementFinancialAccountCreatedEventNotification,
    )
    from stripe.events._v2_money_management_financial_account_statement_created_event import (
        V2MoneyManagementFinancialAccountStatementCreatedEventNotification,
    )
    from stripe.events._v2_money_management_financial_account_statement_restated_event import (
        V2MoneyManagementFinancialAccountStatementRestatedEventNotification,
    )
    from stripe.events._v2_money_management_financial_account_updated_event import (
        V2MoneyManagementFinancialAccountUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_financial_account_wallet_export_completed_event import (
        V2MoneyManagementFinancialAccountWalletExportCompletedEventNotification,
    )
    from stripe.events._v2_money_management_financial_account_wallet_export_pending_event import (
        V2MoneyManagementFinancialAccountWalletExportPendingEventNotification,
    )
    from stripe.events._v2_money_management_financial_account_wallet_export_ready_event import (
        V2MoneyManagementFinancialAccountWalletExportReadyEventNotification,
    )
    from stripe.events._v2_money_management_financial_address_activated_event import (
        V2MoneyManagementFinancialAddressActivatedEventNotification,
    )
    from stripe.events._v2_money_management_financial_address_failed_event import (
        V2MoneyManagementFinancialAddressFailedEventNotification,
    )
    from stripe.events._v2_money_management_funding_intent_canceled_event import (
        V2MoneyManagementFundingIntentCanceledEventNotification,
    )
    from stripe.events._v2_money_management_funding_intent_created_event import (
        V2MoneyManagementFundingIntentCreatedEventNotification,
    )
    from stripe.events._v2_money_management_funding_intent_processing_event import (
        V2MoneyManagementFundingIntentProcessingEventNotification,
    )
    from stripe.events._v2_money_management_funding_intent_requires_action_event import (
        V2MoneyManagementFundingIntentRequiresActionEventNotification,
    )
    from stripe.events._v2_money_management_funding_intent_requires_confirmation_event import (
        V2MoneyManagementFundingIntentRequiresConfirmationEventNotification,
    )
    from stripe.events._v2_money_management_funding_intent_succeeded_event import (
        V2MoneyManagementFundingIntentSucceededEventNotification,
    )
    from stripe.events._v2_money_management_funding_intent_updated_event import (
        V2MoneyManagementFundingIntentUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_funding_intent_validating_event import (
        V2MoneyManagementFundingIntentValidatingEventNotification,
    )
    from stripe.events._v2_money_management_inbound_funding_available_event import (
        V2MoneyManagementInboundFundingAvailableEventNotification,
    )
    from stripe.events._v2_money_management_inbound_funding_check_failed_event import (
        V2MoneyManagementInboundFundingCheckFailedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_funding_check_processing_event import (
        V2MoneyManagementInboundFundingCheckProcessingEventNotification,
    )
    from stripe.events._v2_money_management_inbound_funding_check_queued_event import (
        V2MoneyManagementInboundFundingCheckQueuedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_funding_check_returned_event import (
        V2MoneyManagementInboundFundingCheckReturnedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_funding_check_succeeded_event import (
        V2MoneyManagementInboundFundingCheckSucceededEventNotification,
    )
    from stripe.events._v2_money_management_inbound_funding_created_event import (
        V2MoneyManagementInboundFundingCreatedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_funding_updated_event import (
        V2MoneyManagementInboundFundingUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_available_event import (
        V2MoneyManagementInboundTransferAvailableEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_bank_debit_failed_event import (
        V2MoneyManagementInboundTransferBankDebitFailedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_bank_debit_processing_event import (
        V2MoneyManagementInboundTransferBankDebitProcessingEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_bank_debit_queued_event import (
        V2MoneyManagementInboundTransferBankDebitQueuedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_bank_debit_returned_event import (
        V2MoneyManagementInboundTransferBankDebitReturnedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_bank_debit_succeeded_event import (
        V2MoneyManagementInboundTransferBankDebitSucceededEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_mandate_activated_event import (
        V2MoneyManagementInboundTransferMandateActivatedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_mandate_created_event import (
        V2MoneyManagementInboundTransferMandateCreatedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_mandate_expired_event import (
        V2MoneyManagementInboundTransferMandateExpiredEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_mandate_refused_event import (
        V2MoneyManagementInboundTransferMandateRefusedEventNotification,
    )
    from stripe.events._v2_money_management_inbound_transfer_mandate_revoked_event import (
        V2MoneyManagementInboundTransferMandateRevokedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_payment_canceled_event import (
        V2MoneyManagementOutboundPaymentCanceledEventNotification,
    )
    from stripe.events._v2_money_management_outbound_payment_created_event import (
        V2MoneyManagementOutboundPaymentCreatedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_payment_failed_event import (
        V2MoneyManagementOutboundPaymentFailedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_payment_posted_event import (
        V2MoneyManagementOutboundPaymentPostedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_payment_returned_event import (
        V2MoneyManagementOutboundPaymentReturnedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_payment_under_review_event import (
        V2MoneyManagementOutboundPaymentUnderReviewEventNotification,
    )
    from stripe.events._v2_money_management_outbound_payment_updated_event import (
        V2MoneyManagementOutboundPaymentUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_transfer_canceled_event import (
        V2MoneyManagementOutboundTransferCanceledEventNotification,
    )
    from stripe.events._v2_money_management_outbound_transfer_created_event import (
        V2MoneyManagementOutboundTransferCreatedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_transfer_failed_event import (
        V2MoneyManagementOutboundTransferFailedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_transfer_posted_event import (
        V2MoneyManagementOutboundTransferPostedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_transfer_returned_event import (
        V2MoneyManagementOutboundTransferReturnedEventNotification,
    )
    from stripe.events._v2_money_management_outbound_transfer_under_review_event import (
        V2MoneyManagementOutboundTransferUnderReviewEventNotification,
    )
    from stripe.events._v2_money_management_outbound_transfer_updated_event import (
        V2MoneyManagementOutboundTransferUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_payout_intent_canceled_event import (
        V2MoneyManagementPayoutIntentCanceledEventNotification,
    )
    from stripe.events._v2_money_management_payout_intent_created_event import (
        V2MoneyManagementPayoutIntentCreatedEventNotification,
    )
    from stripe.events._v2_money_management_payout_intent_pending_event import (
        V2MoneyManagementPayoutIntentPendingEventNotification,
    )
    from stripe.events._v2_money_management_payout_intent_posted_event import (
        V2MoneyManagementPayoutIntentPostedEventNotification,
    )
    from stripe.events._v2_money_management_payout_intent_processing_event import (
        V2MoneyManagementPayoutIntentProcessingEventNotification,
    )
    from stripe.events._v2_money_management_payout_intent_requires_action_event import (
        V2MoneyManagementPayoutIntentRequiresActionEventNotification,
    )
    from stripe.events._v2_money_management_payout_intent_updated_event import (
        V2MoneyManagementPayoutIntentUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_payout_method_created_event import (
        V2MoneyManagementPayoutMethodCreatedEventNotification,
    )
    from stripe.events._v2_money_management_payout_method_updated_event import (
        V2MoneyManagementPayoutMethodUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_received_credit_available_event import (
        V2MoneyManagementReceivedCreditAvailableEventNotification,
    )
    from stripe.events._v2_money_management_received_credit_failed_event import (
        V2MoneyManagementReceivedCreditFailedEventNotification,
    )
    from stripe.events._v2_money_management_received_credit_returned_event import (
        V2MoneyManagementReceivedCreditReturnedEventNotification,
    )
    from stripe.events._v2_money_management_received_credit_succeeded_event import (
        V2MoneyManagementReceivedCreditSucceededEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_canceled_event import (
        V2MoneyManagementReceivedDebitCanceledEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_created_event import (
        V2MoneyManagementReceivedDebitCreatedEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_failed_event import (
        V2MoneyManagementReceivedDebitFailedEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_mandate_canceled_event import (
        V2MoneyManagementReceivedDebitMandateCanceledEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_mandate_created_event import (
        V2MoneyManagementReceivedDebitMandateCreatedEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_mandate_expired_event import (
        V2MoneyManagementReceivedDebitMandateExpiredEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_mandate_pending_cancellation_event import (
        V2MoneyManagementReceivedDebitMandatePendingCancellationEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_mandate_updated_event import (
        V2MoneyManagementReceivedDebitMandateUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_pending_event import (
        V2MoneyManagementReceivedDebitPendingEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_scheduled_event import (
        V2MoneyManagementReceivedDebitScheduledEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_succeeded_event import (
        V2MoneyManagementReceivedDebitSucceededEventNotification,
    )
    from stripe.events._v2_money_management_received_debit_updated_event import (
        V2MoneyManagementReceivedDebitUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_recipient_verification_created_event import (
        V2MoneyManagementRecipientVerificationCreatedEventNotification,
    )
    from stripe.events._v2_money_management_recipient_verification_updated_event import (
        V2MoneyManagementRecipientVerificationUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_reward_program_reward_earned_event import (
        V2MoneyManagementRewardProgramRewardEarnedEventNotification,
    )
    from stripe.events._v2_money_management_reward_program_reward_reversed_event import (
        V2MoneyManagementRewardProgramRewardReversedEventNotification,
    )
    from stripe.events._v2_money_management_spending_mandate_canceled_event import (
        V2MoneyManagementSpendingMandateCanceledEventNotification,
    )
    from stripe.events._v2_money_management_spending_mandate_created_event import (
        V2MoneyManagementSpendingMandateCreatedEventNotification,
    )
    from stripe.events._v2_money_management_spending_mandate_expired_event import (
        V2MoneyManagementSpendingMandateExpiredEventNotification,
    )
    from stripe.events._v2_money_management_spending_mandate_pending_cancellation_event import (
        V2MoneyManagementSpendingMandatePendingCancellationEventNotification,
    )
    from stripe.events._v2_money_management_spending_mandate_updated_event import (
        V2MoneyManagementSpendingMandateUpdatedEventNotification,
    )
    from stripe.events._v2_money_management_transaction_created_event import (
        V2MoneyManagementTransactionCreatedEventNotification,
    )
    from stripe.events._v2_money_management_transaction_updated_event import (
        V2MoneyManagementTransactionUpdatedEventNotification,
    )
    from stripe.events._v2_orchestrated_commerce_agreement_confirmed_event import (
        V2OrchestratedCommerceAgreementConfirmedEventNotification,
    )
    from stripe.events._v2_orchestrated_commerce_agreement_created_event import (
        V2OrchestratedCommerceAgreementCreatedEventNotification,
    )
    from stripe.events._v2_orchestrated_commerce_agreement_partially_confirmed_event import (
        V2OrchestratedCommerceAgreementPartiallyConfirmedEventNotification,
    )
    from stripe.events._v2_orchestrated_commerce_agreement_terminated_event import (
        V2OrchestratedCommerceAgreementTerminatedEventNotification,
    )
    from stripe.events._v2_payments_off_session_payment_attempt_failed_event import (
        V2PaymentsOffSessionPaymentAttemptFailedEventNotification,
    )
    from stripe.events._v2_payments_off_session_payment_attempt_started_event import (
        V2PaymentsOffSessionPaymentAttemptStartedEventNotification,
    )
    from stripe.events._v2_payments_off_session_payment_canceled_event import (
        V2PaymentsOffSessionPaymentCanceledEventNotification,
    )
    from stripe.events._v2_payments_off_session_payment_created_event import (
        V2PaymentsOffSessionPaymentCreatedEventNotification,
    )
    from stripe.events._v2_payments_off_session_payment_failed_event import (
        V2PaymentsOffSessionPaymentFailedEventNotification,
    )
    from stripe.events._v2_payments_off_session_payment_paused_event import (
        V2PaymentsOffSessionPaymentPausedEventNotification,
    )
    from stripe.events._v2_payments_off_session_payment_resumed_event import (
        V2PaymentsOffSessionPaymentResumedEventNotification,
    )
    from stripe.events._v2_payments_off_session_payment_succeeded_event import (
        V2PaymentsOffSessionPaymentSucceededEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_canceled_event import (
        V2PaymentsSettlementAllocationIntentCanceledEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_created_event import (
        V2PaymentsSettlementAllocationIntentCreatedEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_errored_event import (
        V2PaymentsSettlementAllocationIntentErroredEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_funds_not_received_event import (
        V2PaymentsSettlementAllocationIntentFundsNotReceivedEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_matched_event import (
        V2PaymentsSettlementAllocationIntentMatchedEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_not_found_event import (
        V2PaymentsSettlementAllocationIntentNotFoundEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_settled_event import (
        V2PaymentsSettlementAllocationIntentSettledEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_split_canceled_event import (
        V2PaymentsSettlementAllocationIntentSplitCanceledEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_split_created_event import (
        V2PaymentsSettlementAllocationIntentSplitCreatedEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_split_settled_event import (
        V2PaymentsSettlementAllocationIntentSplitSettledEventNotification,
    )
    from stripe.events._v2_payments_settlement_allocation_intent_submitted_event import (
        V2PaymentsSettlementAllocationIntentSubmittedEventNotification,
    )
    from stripe.events._v2_reporting_report_run_created_event import (
        V2ReportingReportRunCreatedEventNotification,
    )
    from stripe.events._v2_reporting_report_run_failed_event import (
        V2ReportingReportRunFailedEventNotification,
    )
    from stripe.events._v2_reporting_report_run_succeeded_event import (
        V2ReportingReportRunSucceededEventNotification,
    )
    from stripe.events._v2_reporting_report_run_updated_event import (
        V2ReportingReportRunUpdatedEventNotification,
    )
    from stripe.events._v2_risk_evaluation_outcome_delinquency_ready_event import (
        V2RiskEvaluationOutcomeDelinquencyReadyEventNotification,
    )
    from stripe.events._v2_signals_account_evaluation_complete_event import (
        V2SignalsAccountEvaluationCompleteEventNotification,
    )
    from stripe.events._v2_signals_account_signal_customer_risk_ready_event import (
        V2SignalsAccountSignalCustomerRiskReadyEventNotification,
    )
    from stripe.events._v2_signals_account_signal_fraudulent_merchant_ready_event import (
        V2SignalsAccountSignalFraudulentMerchantReadyEventNotification,
    )
    from stripe.events._v2_signals_account_signal_fraudulent_website_ready_event import (
        V2SignalsAccountSignalFraudulentWebsiteReadyEventNotification,
    )
    from stripe.events._v2_signals_account_signal_merchant_delinquency_ready_event import (
        V2SignalsAccountSignalMerchantDelinquencyReadyEventNotification,
    )
    from stripe.events._v2_signals_account_signal_payment_delinquency_exposure_ready_event import (
        V2SignalsAccountSignalPaymentDelinquencyExposureReadyEventNotification,
    )
    from stripe.events._v2_signals_payment_retry_evaluation_canceled_event import (
        V2SignalsPaymentRetryEvaluationCanceledEventNotification,
    )
    from stripe.events._v2_signals_payment_retry_evaluation_completed_event import (
        V2SignalsPaymentRetryEvaluationCompletedEventNotification,
    )
    from stripe.events._v2_signals_payment_retry_evaluation_created_event import (
        V2SignalsPaymentRetryEvaluationCreatedEventNotification,
    )
    from stripe.events._v2_signals_payment_retry_evaluation_expired_event import (
        V2SignalsPaymentRetryEvaluationExpiredEventNotification,
    )
    from stripe.events._v2_signals_payment_retry_evaluations_retry_recommended_event import (
        V2SignalsPaymentRetryEvaluationsRetryRecommendedEventNotification,
    )
    from stripe.events._v2_signals_payment_retry_evaluation_updated_event import (
        V2SignalsPaymentRetryEvaluationUpdatedEventNotification,
    )


_V2_EVENT_CLASS_LOOKUP = {
    "v1.account.application.authorized": (
        "stripe.events._v1_account_application_authorized_event",
        "V1AccountApplicationAuthorizedEvent",
    ),
    "v1.account.application.deauthorized": (
        "stripe.events._v1_account_application_deauthorized_event",
        "V1AccountApplicationDeauthorizedEvent",
    ),
    "v1.account.business_type_changed": (
        "stripe.events._v1_account_business_type_changed_event",
        "V1AccountBusinessTypeChangedEvent",
    ),
    "v1.account.details_submitted": (
        "stripe.events._v1_account_details_submitted_event",
        "V1AccountDetailsSubmittedEvent",
    ),
    "v1.account.external_account.created": (
        "stripe.events._v1_account_external_account_created_event",
        "V1AccountExternalAccountCreatedEvent",
    ),
    "v1.account.external_account.default_for_currency_changed": (
        "stripe.events._v1_account_external_account_default_for_currency_changed_event",
        "V1AccountExternalAccountDefaultForCurrencyChangedEvent",
    ),
    "v1.account.external_account.deleted": (
        "stripe.events._v1_account_external_account_deleted_event",
        "V1AccountExternalAccountDeletedEvent",
    ),
    "v1.account.external_account.errored": (
        "stripe.events._v1_account_external_account_errored_event",
        "V1AccountExternalAccountErroredEvent",
    ),
    "v1.account.external_account.payout_method_added": (
        "stripe.events._v1_account_external_account_payout_method_added_event",
        "V1AccountExternalAccountPayoutMethodAddedEvent",
    ),
    "v1.account.external_account.payout_method_removed": (
        "stripe.events._v1_account_external_account_payout_method_removed_event",
        "V1AccountExternalAccountPayoutMethodRemovedEvent",
    ),
    "v1.account.external_account.tokenized_account_number_deactivated": (
        "stripe.events._v1_account_external_account_tokenized_account_number_deactivated_event",
        "V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent",
    ),
    "v1.account.external_account.updated": (
        "stripe.events._v1_account_external_account_updated_event",
        "V1AccountExternalAccountUpdatedEvent",
    ),
    "v1.account.external_account.verification_failed": (
        "stripe.events._v1_account_external_account_verification_failed_event",
        "V1AccountExternalAccountVerificationFailedEvent",
    ),
    "v1.account.requirements_changed": (
        "stripe.events._v1_account_requirements_changed_event",
        "V1AccountRequirementsChangedEvent",
    ),
    "v1.account_signals[delinquency].created": (
        "stripe.events._v1_account_signals_including_delinquency_created_event",
        "V1AccountSignalsIncludingDelinquencyCreatedEvent",
    ),
    "v1.account.tos_acceptance_changed": (
        "stripe.events._v1_account_tos_acceptance_changed_event",
        "V1AccountTosAcceptanceChangedEvent",
    ),
    "v1.account.updated": (
        "stripe.events._v1_account_updated_event",
        "V1AccountUpdatedEvent",
    ),
    "v1.application_fee.created": (
        "stripe.events._v1_application_fee_created_event",
        "V1ApplicationFeeCreatedEvent",
    ),
    "v1.application_fee.refunded": (
        "stripe.events._v1_application_fee_refunded_event",
        "V1ApplicationFeeRefundedEvent",
    ),
    "v1.application_fee.refund.updated": (
        "stripe.events._v1_application_fee_refund_updated_event",
        "V1ApplicationFeeRefundUpdatedEvent",
    ),
    "v1.balance.available": (
        "stripe.events._v1_balance_available_event",
        "V1BalanceAvailableEvent",
    ),
    "v1.balance_settings.updated": (
        "stripe.events._v1_balance_settings_updated_event",
        "V1BalanceSettingsUpdatedEvent",
    ),
    "v1.billing.alert.triggered": (
        "stripe.events._v1_billing_alert_triggered_event",
        "V1BillingAlertTriggeredEvent",
    ),
    "v1.billing.credit_balance_transaction.created": (
        "stripe.events._v1_billing_credit_balance_transaction_created_event",
        "V1BillingCreditBalanceTransactionCreatedEvent",
    ),
    "v1.billing.credit_grant.created": (
        "stripe.events._v1_billing_credit_grant_created_event",
        "V1BillingCreditGrantCreatedEvent",
    ),
    "v1.billing.credit_grant.expires_at_changed": (
        "stripe.events._v1_billing_credit_grant_expires_at_changed_event",
        "V1BillingCreditGrantExpiresAtChangedEvent",
    ),
    "v1.billing.credit_grant.updated": (
        "stripe.events._v1_billing_credit_grant_updated_event",
        "V1BillingCreditGrantUpdatedEvent",
    ),
    "v1.billing.credit_grant.voided": (
        "stripe.events._v1_billing_credit_grant_voided_event",
        "V1BillingCreditGrantVoidedEvent",
    ),
    "v1.billing.meter.created": (
        "stripe.events._v1_billing_meter_created_event",
        "V1BillingMeterCreatedEvent",
    ),
    "v1.billing.meter.deactivated": (
        "stripe.events._v1_billing_meter_deactivated_event",
        "V1BillingMeterDeactivatedEvent",
    ),
    "v1.billing.meter.error_report_triggered": (
        "stripe.events._v1_billing_meter_error_report_triggered_event",
        "V1BillingMeterErrorReportTriggeredEvent",
    ),
    "v1.billing.meter.no_meter_found": (
        "stripe.events._v1_billing_meter_no_meter_found_event",
        "V1BillingMeterNoMeterFoundEvent",
    ),
    "v1.billing.meter.reactivated": (
        "stripe.events._v1_billing_meter_reactivated_event",
        "V1BillingMeterReactivatedEvent",
    ),
    "v1.billing.meter.updated": (
        "stripe.events._v1_billing_meter_updated_event",
        "V1BillingMeterUpdatedEvent",
    ),
    "v1.billing_portal.configuration.created": (
        "stripe.events._v1_billing_portal_configuration_created_event",
        "V1BillingPortalConfigurationCreatedEvent",
    ),
    "v1.billing_portal.configuration.deactivated": (
        "stripe.events._v1_billing_portal_configuration_deactivated_event",
        "V1BillingPortalConfigurationDeactivatedEvent",
    ),
    "v1.billing_portal.configuration.features_changed": (
        "stripe.events._v1_billing_portal_configuration_features_changed_event",
        "V1BillingPortalConfigurationFeaturesChangedEvent",
    ),
    "v1.billing_portal.configuration.reactivated": (
        "stripe.events._v1_billing_portal_configuration_reactivated_event",
        "V1BillingPortalConfigurationReactivatedEvent",
    ),
    "v1.billing_portal.configuration.updated": (
        "stripe.events._v1_billing_portal_configuration_updated_event",
        "V1BillingPortalConfigurationUpdatedEvent",
    ),
    "v1.billing_portal.session.created": (
        "stripe.events._v1_billing_portal_session_created_event",
        "V1BillingPortalSessionCreatedEvent",
    ),
    "v1.capability.active": (
        "stripe.events._v1_capability_active_event",
        "V1CapabilityActiveEvent",
    ),
    "v1.capability.inactive": (
        "stripe.events._v1_capability_inactive_event",
        "V1CapabilityInactiveEvent",
    ),
    "v1.capability.requirements_changed": (
        "stripe.events._v1_capability_requirements_changed_event",
        "V1CapabilityRequirementsChangedEvent",
    ),
    "v1.capability.unrequested": (
        "stripe.events._v1_capability_unrequested_event",
        "V1CapabilityUnrequestedEvent",
    ),
    "v1.capability.updated": (
        "stripe.events._v1_capability_updated_event",
        "V1CapabilityUpdatedEvent",
    ),
    "v1.cash_balance.funds_available": (
        "stripe.events._v1_cash_balance_funds_available_event",
        "V1CashBalanceFundsAvailableEvent",
    ),
    "v1.charge.balance_transaction_created": (
        "stripe.events._v1_charge_balance_transaction_created_event",
        "V1ChargeBalanceTransactionCreatedEvent",
    ),
    "v1.charge.captured": (
        "stripe.events._v1_charge_captured_event",
        "V1ChargeCapturedEvent",
    ),
    "v1.charge.dispute.appeal_needs_response": (
        "stripe.events._v1_charge_dispute_appeal_needs_response_event",
        "V1ChargeDisputeAppealNeedsResponseEvent",
    ),
    "v1.charge.dispute.appeal_under_review": (
        "stripe.events._v1_charge_dispute_appeal_under_review_event",
        "V1ChargeDisputeAppealUnderReviewEvent",
    ),
    "v1.charge.dispute.closed": (
        "stripe.events._v1_charge_dispute_closed_event",
        "V1ChargeDisputeClosedEvent",
    ),
    "v1.charge.dispute.created": (
        "stripe.events._v1_charge_dispute_created_event",
        "V1ChargeDisputeCreatedEvent",
    ),
    "v1.charge.disputed": (
        "stripe.events._v1_charge_disputed_event",
        "V1ChargeDisputedEvent",
    ),
    "v1.charge.dispute.enhanced_eligibility_changed": (
        "stripe.events._v1_charge_dispute_enhanced_eligibility_changed_event",
        "V1ChargeDisputeEnhancedEligibilityChangedEvent",
    ),
    "v1.charge.dispute.evidence_due_by_changed": (
        "stripe.events._v1_charge_dispute_evidence_due_by_changed_event",
        "V1ChargeDisputeEvidenceDueByChangedEvent",
    ),
    "v1.charge.dispute.funds_reinstated": (
        "stripe.events._v1_charge_dispute_funds_reinstated_event",
        "V1ChargeDisputeFundsReinstatedEvent",
    ),
    "v1.charge.dispute.funds_withdrawn": (
        "stripe.events._v1_charge_dispute_funds_withdrawn_event",
        "V1ChargeDisputeFundsWithdrawnEvent",
    ),
    "v1.charge.dispute.lost": (
        "stripe.events._v1_charge_dispute_lost_event",
        "V1ChargeDisputeLostEvent",
    ),
    "v1.charge.dispute.needs_response": (
        "stripe.events._v1_charge_dispute_needs_response_event",
        "V1ChargeDisputeNeedsResponseEvent",
    ),
    "v1.charge.dispute.prevented": (
        "stripe.events._v1_charge_dispute_prevented_event",
        "V1ChargeDisputePreventedEvent",
    ),
    "v1.charge.dispute.smart_disputes_available": (
        "stripe.events._v1_charge_dispute_smart_disputes_available_event",
        "V1ChargeDisputeSmartDisputesAvailableEvent",
    ),
    "v1.charge.dispute.smart_disputes_requires_evidence": (
        "stripe.events._v1_charge_dispute_smart_disputes_requires_evidence_event",
        "V1ChargeDisputeSmartDisputesRequiresEvidenceEvent",
    ),
    "v1.charge.dispute.smart_disputes_unavailable": (
        "stripe.events._v1_charge_dispute_smart_disputes_unavailable_event",
        "V1ChargeDisputeSmartDisputesUnavailableEvent",
    ),
    "v1.charge.dispute.under_review": (
        "stripe.events._v1_charge_dispute_under_review_event",
        "V1ChargeDisputeUnderReviewEvent",
    ),
    "v1.charge.dispute.updated": (
        "stripe.events._v1_charge_dispute_updated_event",
        "V1ChargeDisputeUpdatedEvent",
    ),
    "v1.charge.dispute.warning_closed": (
        "stripe.events._v1_charge_dispute_warning_closed_event",
        "V1ChargeDisputeWarningClosedEvent",
    ),
    "v1.charge.dispute.warning_needs_response": (
        "stripe.events._v1_charge_dispute_warning_needs_response_event",
        "V1ChargeDisputeWarningNeedsResponseEvent",
    ),
    "v1.charge.dispute.warning_under_review": (
        "stripe.events._v1_charge_dispute_warning_under_review_event",
        "V1ChargeDisputeWarningUnderReviewEvent",
    ),
    "v1.charge.dispute.won": (
        "stripe.events._v1_charge_dispute_won_event",
        "V1ChargeDisputeWonEvent",
    ),
    "v1.charge.expired": (
        "stripe.events._v1_charge_expired_event",
        "V1ChargeExpiredEvent",
    ),
    "v1.charge.failed": (
        "stripe.events._v1_charge_failed_event",
        "V1ChargeFailedEvent",
    ),
    "v1.charge.fraud_details_updated": (
        "stripe.events._v1_charge_fraud_details_updated_event",
        "V1ChargeFraudDetailsUpdatedEvent",
    ),
    "v1.charge.pending": (
        "stripe.events._v1_charge_pending_event",
        "V1ChargePendingEvent",
    ),
    "v1.charge.reauthorization_failed": (
        "stripe.events._v1_charge_reauthorization_failed_event",
        "V1ChargeReauthorizationFailedEvent",
    ),
    "v1.charge.reauthorization_succeeded": (
        "stripe.events._v1_charge_reauthorization_succeeded_event",
        "V1ChargeReauthorizationSucceededEvent",
    ),
    "v1.charge.refunded": (
        "stripe.events._v1_charge_refunded_event",
        "V1ChargeRefundedEvent",
    ),
    "v1.charge.refund.updated": (
        "stripe.events._v1_charge_refund_updated_event",
        "V1ChargeRefundUpdatedEvent",
    ),
    "v1.charge.succeeded": (
        "stripe.events._v1_charge_succeeded_event",
        "V1ChargeSucceededEvent",
    ),
    "v1.charge.updated": (
        "stripe.events._v1_charge_updated_event",
        "V1ChargeUpdatedEvent",
    ),
    "v1.checkout.session.async_payment_failed": (
        "stripe.events._v1_checkout_session_async_payment_failed_event",
        "V1CheckoutSessionAsyncPaymentFailedEvent",
    ),
    "v1.checkout.session.async_payment_succeeded": (
        "stripe.events._v1_checkout_session_async_payment_succeeded_event",
        "V1CheckoutSessionAsyncPaymentSucceededEvent",
    ),
    "v1.checkout.session.completed": (
        "stripe.events._v1_checkout_session_completed_event",
        "V1CheckoutSessionCompletedEvent",
    ),
    "v1.checkout.session.created": (
        "stripe.events._v1_checkout_session_created_event",
        "V1CheckoutSessionCreatedEvent",
    ),
    "v1.checkout.session.expired": (
        "stripe.events._v1_checkout_session_expired_event",
        "V1CheckoutSessionExpiredEvent",
    ),
    "v1.climate.order.canceled": (
        "stripe.events._v1_climate_order_canceled_event",
        "V1ClimateOrderCanceledEvent",
    ),
    "v1.climate.order.created": (
        "stripe.events._v1_climate_order_created_event",
        "V1ClimateOrderCreatedEvent",
    ),
    "v1.climate.order.delayed": (
        "stripe.events._v1_climate_order_delayed_event",
        "V1ClimateOrderDelayedEvent",
    ),
    "v1.climate.order.delivered": (
        "stripe.events._v1_climate_order_delivered_event",
        "V1ClimateOrderDeliveredEvent",
    ),
    "v1.climate.order.product_substituted": (
        "stripe.events._v1_climate_order_product_substituted_event",
        "V1ClimateOrderProductSubstitutedEvent",
    ),
    "v1.climate.product.created": (
        "stripe.events._v1_climate_product_created_event",
        "V1ClimateProductCreatedEvent",
    ),
    "v1.climate.product.pricing_updated": (
        "stripe.events._v1_climate_product_pricing_updated_event",
        "V1ClimateProductPricingUpdatedEvent",
    ),
    "v1.coupon.created": (
        "stripe.events._v1_coupon_created_event",
        "V1CouponCreatedEvent",
    ),
    "v1.coupon.deleted": (
        "stripe.events._v1_coupon_deleted_event",
        "V1CouponDeletedEvent",
    ),
    "v1.coupon.updated": (
        "stripe.events._v1_coupon_updated_event",
        "V1CouponUpdatedEvent",
    ),
    "v1.credit_note.created": (
        "stripe.events._v1_credit_note_created_event",
        "V1CreditNoteCreatedEvent",
    ),
    "v1.credit_note.updated": (
        "stripe.events._v1_credit_note_updated_event",
        "V1CreditNoteUpdatedEvent",
    ),
    "v1.credit_note.voided": (
        "stripe.events._v1_credit_note_voided_event",
        "V1CreditNoteVoidedEvent",
    ),
    "v1.customer.address_changed": (
        "stripe.events._v1_customer_address_changed_event",
        "V1CustomerAddressChangedEvent",
    ),
    "v1.customer_cash_balance_transaction.created": (
        "stripe.events._v1_customer_cash_balance_transaction_created_event",
        "V1CustomerCashBalanceTransactionCreatedEvent",
    ),
    "v1.customer.created": (
        "stripe.events._v1_customer_created_event",
        "V1CustomerCreatedEvent",
    ),
    "v1.customer.default_source_changed": (
        "stripe.events._v1_customer_default_source_changed_event",
        "V1CustomerDefaultSourceChangedEvent",
    ),
    "v1.customer.deleted": (
        "stripe.events._v1_customer_deleted_event",
        "V1CustomerDeletedEvent",
    ),
    "v1.customer.delinquent": (
        "stripe.events._v1_customer_delinquent_event",
        "V1CustomerDelinquentEvent",
    ),
    "v1.customer.discount.source_changed": (
        "stripe.events._v1_customer_discount_source_changed_event",
        "V1CustomerDiscountSourceChangedEvent",
    ),
    "v1.customer.invoice_settings_changed": (
        "stripe.events._v1_customer_invoice_settings_changed_event",
        "V1CustomerInvoiceSettingsChangedEvent",
    ),
    "v1.customer.no_longer_delinquent": (
        "stripe.events._v1_customer_no_longer_delinquent_event",
        "V1CustomerNoLongerDelinquentEvent",
    ),
    "v1.customer.no_longer_tax_exempt": (
        "stripe.events._v1_customer_no_longer_tax_exempt_event",
        "V1CustomerNoLongerTaxExemptEvent",
    ),
    "v1.customer.source.errored": (
        "stripe.events._v1_customer_source_errored_event",
        "V1CustomerSourceErroredEvent",
    ),
    "v1.customer.source.expiration_changed": (
        "stripe.events._v1_customer_source_expiration_changed_event",
        "V1CustomerSourceExpirationChangedEvent",
    ),
    "v1.customer.source.tokenized_account_number_deactivated": (
        "stripe.events._v1_customer_source_tokenized_account_number_deactivated_event",
        "V1CustomerSourceTokenizedAccountNumberDeactivatedEvent",
    ),
    "v1.customer.source.validated": (
        "stripe.events._v1_customer_source_validated_event",
        "V1CustomerSourceValidatedEvent",
    ),
    "v1.customer.source.verification_failed": (
        "stripe.events._v1_customer_source_verification_failed_event",
        "V1CustomerSourceVerificationFailedEvent",
    ),
    "v1.customer.source.verified": (
        "stripe.events._v1_customer_source_verified_event",
        "V1CustomerSourceVerifiedEvent",
    ),
    "v1.customer.subscription.active": (
        "stripe.events._v1_customer_subscription_active_event",
        "V1CustomerSubscriptionActiveEvent",
    ),
    "v1.customer.subscription.cancel_at_changed": (
        "stripe.events._v1_customer_subscription_cancel_at_changed_event",
        "V1CustomerSubscriptionCancelAtChangedEvent",
    ),
    "v1.customer.subscription.created": (
        "stripe.events._v1_customer_subscription_created_event",
        "V1CustomerSubscriptionCreatedEvent",
    ),
    "v1.customer.subscription.default_payment_method_changed": (
        "stripe.events._v1_customer_subscription_default_payment_method_changed_event",
        "V1CustomerSubscriptionDefaultPaymentMethodChangedEvent",
    ),
    "v1.customer.subscription.deleted": (
        "stripe.events._v1_customer_subscription_deleted_event",
        "V1CustomerSubscriptionDeletedEvent",
    ),
    "v1.customer.subscription.incomplete": (
        "stripe.events._v1_customer_subscription_incomplete_event",
        "V1CustomerSubscriptionIncompleteEvent",
    ),
    "v1.customer.subscription.incomplete_expired": (
        "stripe.events._v1_customer_subscription_incomplete_expired_event",
        "V1CustomerSubscriptionIncompleteExpiredEvent",
    ),
    "v1.customer.subscription.item_added": (
        "stripe.events._v1_customer_subscription_item_added_event",
        "V1CustomerSubscriptionItemAddedEvent",
    ),
    "v1.customer.subscription.item_price_changed": (
        "stripe.events._v1_customer_subscription_item_price_changed_event",
        "V1CustomerSubscriptionItemPriceChangedEvent",
    ),
    "v1.customer.subscription.item_quantity_changed": (
        "stripe.events._v1_customer_subscription_item_quantity_changed_event",
        "V1CustomerSubscriptionItemQuantityChangedEvent",
    ),
    "v1.customer.subscription.item_removed": (
        "stripe.events._v1_customer_subscription_item_removed_event",
        "V1CustomerSubscriptionItemRemovedEvent",
    ),
    "v1.customer.subscription.item_tax_rates_changed": (
        "stripe.events._v1_customer_subscription_item_tax_rates_changed_event",
        "V1CustomerSubscriptionItemTaxRatesChangedEvent",
    ),
    "v1.customer.subscription.past_due": (
        "stripe.events._v1_customer_subscription_past_due_event",
        "V1CustomerSubscriptionPastDueEvent",
    ),
    "v1.customer.subscription.paused": (
        "stripe.events._v1_customer_subscription_paused_event",
        "V1CustomerSubscriptionPausedEvent",
    ),
    "v1.customer.subscription.pending_update_applied": (
        "stripe.events._v1_customer_subscription_pending_update_applied_event",
        "V1CustomerSubscriptionPendingUpdateAppliedEvent",
    ),
    "v1.customer.subscription.pending_update_expired": (
        "stripe.events._v1_customer_subscription_pending_update_expired_event",
        "V1CustomerSubscriptionPendingUpdateExpiredEvent",
    ),
    "v1.customer.subscription.resumed": (
        "stripe.events._v1_customer_subscription_resumed_event",
        "V1CustomerSubscriptionResumedEvent",
    ),
    "v1.customer.subscription.trial_end_changed": (
        "stripe.events._v1_customer_subscription_trial_end_changed_event",
        "V1CustomerSubscriptionTrialEndChangedEvent",
    ),
    "v1.customer.subscription.trialing": (
        "stripe.events._v1_customer_subscription_trialing_event",
        "V1CustomerSubscriptionTrialingEvent",
    ),
    "v1.customer.subscription.trial_will_end": (
        "stripe.events._v1_customer_subscription_trial_will_end_event",
        "V1CustomerSubscriptionTrialWillEndEvent",
    ),
    "v1.customer.subscription.unpaid": (
        "stripe.events._v1_customer_subscription_unpaid_event",
        "V1CustomerSubscriptionUnpaidEvent",
    ),
    "v1.customer.subscription.updated": (
        "stripe.events._v1_customer_subscription_updated_event",
        "V1CustomerSubscriptionUpdatedEvent",
    ),
    "v1.customer.tax_exempt": (
        "stripe.events._v1_customer_tax_exempt_event",
        "V1CustomerTaxExemptEvent",
    ),
    "v1.customer.tax_exempt_reverse": (
        "stripe.events._v1_customer_tax_exempt_reverse_event",
        "V1CustomerTaxExemptReverseEvent",
    ),
    "v1.customer.tax_id.created": (
        "stripe.events._v1_customer_tax_id_created_event",
        "V1CustomerTaxIdCreatedEvent",
    ),
    "v1.customer.tax_id.deleted": (
        "stripe.events._v1_customer_tax_id_deleted_event",
        "V1CustomerTaxIdDeletedEvent",
    ),
    "v1.customer.tax_id.unavailable": (
        "stripe.events._v1_customer_tax_id_unavailable_event",
        "V1CustomerTaxIdUnavailableEvent",
    ),
    "v1.customer.tax_id.unverified": (
        "stripe.events._v1_customer_tax_id_unverified_event",
        "V1CustomerTaxIdUnverifiedEvent",
    ),
    "v1.customer.tax_id.updated": (
        "stripe.events._v1_customer_tax_id_updated_event",
        "V1CustomerTaxIdUpdatedEvent",
    ),
    "v1.customer.tax_id.verified": (
        "stripe.events._v1_customer_tax_id_verified_event",
        "V1CustomerTaxIdVerifiedEvent",
    ),
    "v1.customer.updated": (
        "stripe.events._v1_customer_updated_event",
        "V1CustomerUpdatedEvent",
    ),
    "v1.entitlements.active_entitlement_summary.entitlement_added": (
        "stripe.events._v1_entitlements_active_entitlement_summary_entitlement_added_event",
        "V1EntitlementsActiveEntitlementSummaryEntitlementAddedEvent",
    ),
    "v1.entitlements.active_entitlement_summary.entitlement_removed": (
        "stripe.events._v1_entitlements_active_entitlement_summary_entitlement_removed_event",
        "V1EntitlementsActiveEntitlementSummaryEntitlementRemovedEvent",
    ),
    "v1.entitlements.active_entitlement_summary.updated": (
        "stripe.events._v1_entitlements_active_entitlement_summary_updated_event",
        "V1EntitlementsActiveEntitlementSummaryUpdatedEvent",
    ),
    "v1.file.created": (
        "stripe.events._v1_file_created_event",
        "V1FileCreatedEvent",
    ),
    "v1.financial_connections.account.account_numbers_updated": (
        "stripe.events._v1_financial_connections_account_account_numbers_updated_event",
        "V1FinancialConnectionsAccountAccountNumbersUpdatedEvent",
    ),
    "v1.financial_connections.account.balance_refresh_failed": (
        "stripe.events._v1_financial_connections_account_balance_refresh_failed_event",
        "V1FinancialConnectionsAccountBalanceRefreshFailedEvent",
    ),
    "v1.financial_connections.account.balance_refresh_succeeded": (
        "stripe.events._v1_financial_connections_account_balance_refresh_succeeded_event",
        "V1FinancialConnectionsAccountBalanceRefreshSucceededEvent",
    ),
    "v1.financial_connections.account.created": (
        "stripe.events._v1_financial_connections_account_created_event",
        "V1FinancialConnectionsAccountCreatedEvent",
    ),
    "v1.financial_connections.account.deactivated": (
        "stripe.events._v1_financial_connections_account_deactivated_event",
        "V1FinancialConnectionsAccountDeactivatedEvent",
    ),
    "v1.financial_connections.account.disconnected": (
        "stripe.events._v1_financial_connections_account_disconnected_event",
        "V1FinancialConnectionsAccountDisconnectedEvent",
    ),
    "v1.financial_connections.account.expected_deactivation_date_updated": (
        "stripe.events._v1_financial_connections_account_expected_deactivation_date_updated_event",
        "V1FinancialConnectionsAccountExpectedDeactivationDateUpdatedEvent",
    ),
    "v1.financial_connections.account.inferred_balances_refresh_failed": (
        "stripe.events._v1_financial_connections_account_inferred_balances_refresh_failed_event",
        "V1FinancialConnectionsAccountInferredBalancesRefreshFailedEvent",
    ),
    "v1.financial_connections.account.inferred_balances_refresh_succeeded": (
        "stripe.events._v1_financial_connections_account_inferred_balances_refresh_succeeded_event",
        "V1FinancialConnectionsAccountInferredBalancesRefreshSucceededEvent",
    ),
    "v1.financial_connections.account.ownership_refresh_failed": (
        "stripe.events._v1_financial_connections_account_ownership_refresh_failed_event",
        "V1FinancialConnectionsAccountOwnershipRefreshFailedEvent",
    ),
    "v1.financial_connections.account.ownership_refresh_succeeded": (
        "stripe.events._v1_financial_connections_account_ownership_refresh_succeeded_event",
        "V1FinancialConnectionsAccountOwnershipRefreshSucceededEvent",
    ),
    "v1.financial_connections.account.reactivated": (
        "stripe.events._v1_financial_connections_account_reactivated_event",
        "V1FinancialConnectionsAccountReactivatedEvent",
    ),
    "v1.financial_connections.account.refreshed_balance": (
        "stripe.events._v1_financial_connections_account_refreshed_balance_event",
        "V1FinancialConnectionsAccountRefreshedBalanceEvent",
    ),
    "v1.financial_connections.account.refreshed_ownership": (
        "stripe.events._v1_financial_connections_account_refreshed_ownership_event",
        "V1FinancialConnectionsAccountRefreshedOwnershipEvent",
    ),
    "v1.financial_connections.account.refreshed_transactions": (
        "stripe.events._v1_financial_connections_account_refreshed_transactions_event",
        "V1FinancialConnectionsAccountRefreshedTransactionsEvent",
    ),
    "v1.financial_connections.account.risk_intelligence_refresh_failed": (
        "stripe.events._v1_financial_connections_account_risk_intelligence_refresh_failed_event",
        "V1FinancialConnectionsAccountRiskIntelligenceRefreshFailedEvent",
    ),
    "v1.financial_connections.account.risk_intelligence_refresh_succeeded": (
        "stripe.events._v1_financial_connections_account_risk_intelligence_refresh_succeeded_event",
        "V1FinancialConnectionsAccountRiskIntelligenceRefreshSucceededEvent",
    ),
    "v1.financial_connections.account.supported_payment_method_types_updated": (
        "stripe.events._v1_financial_connections_account_supported_payment_method_types_updated_event",
        "V1FinancialConnectionsAccountSupportedPaymentMethodTypesUpdatedEvent",
    ),
    "v1.financial_connections.account.transactions_refresh_failed": (
        "stripe.events._v1_financial_connections_account_transactions_refresh_failed_event",
        "V1FinancialConnectionsAccountTransactionsRefreshFailedEvent",
    ),
    "v1.financial_connections.account.transactions_refresh_succeeded": (
        "stripe.events._v1_financial_connections_account_transactions_refresh_succeeded_event",
        "V1FinancialConnectionsAccountTransactionsRefreshSucceededEvent",
    ),
    "v1.financial_connections.account.upcoming_account_number_expiry": (
        "stripe.events._v1_financial_connections_account_upcoming_account_number_expiry_event",
        "V1FinancialConnectionsAccountUpcomingAccountNumberExpiryEvent",
    ),
    "v1.financial_connections.account.upcoming_deactivation": (
        "stripe.events._v1_financial_connections_account_upcoming_deactivation_event",
        "V1FinancialConnectionsAccountUpcomingDeactivationEvent",
    ),
    "v1.identity.verification_session.canceled": (
        "stripe.events._v1_identity_verification_session_canceled_event",
        "V1IdentityVerificationSessionCanceledEvent",
    ),
    "v1.identity.verification_session.created": (
        "stripe.events._v1_identity_verification_session_created_event",
        "V1IdentityVerificationSessionCreatedEvent",
    ),
    "v1.identity.verification_session.processing": (
        "stripe.events._v1_identity_verification_session_processing_event",
        "V1IdentityVerificationSessionProcessingEvent",
    ),
    "v1.identity.verification_session.redacted": (
        "stripe.events._v1_identity_verification_session_redacted_event",
        "V1IdentityVerificationSessionRedactedEvent",
    ),
    "v1.identity.verification_session.requires_input": (
        "stripe.events._v1_identity_verification_session_requires_input_event",
        "V1IdentityVerificationSessionRequiresInputEvent",
    ),
    "v1.identity.verification_session.verified": (
        "stripe.events._v1_identity_verification_session_verified_event",
        "V1IdentityVerificationSessionVerifiedEvent",
    ),
    "v1.invoice.created": (
        "stripe.events._v1_invoice_created_event",
        "V1InvoiceCreatedEvent",
    ),
    "v1.invoice.deleted": (
        "stripe.events._v1_invoice_deleted_event",
        "V1InvoiceDeletedEvent",
    ),
    "v1.invoice.discount_added": (
        "stripe.events._v1_invoice_discount_added_event",
        "V1InvoiceDiscountAddedEvent",
    ),
    "v1.invoice.discount_removed": (
        "stripe.events._v1_invoice_discount_removed_event",
        "V1InvoiceDiscountRemovedEvent",
    ),
    "v1.invoice.finalization_failed": (
        "stripe.events._v1_invoice_finalization_failed_event",
        "V1InvoiceFinalizationFailedEvent",
    ),
    "v1.invoice.finalized": (
        "stripe.events._v1_invoice_finalized_event",
        "V1InvoiceFinalizedEvent",
    ),
    "v1.invoiceitem.amount_changed": (
        "stripe.events._v1_invoiceitem_amount_changed_event",
        "V1InvoiceitemAmountChangedEvent",
    ),
    "v1.invoiceitem.created": (
        "stripe.events._v1_invoiceitem_created_event",
        "V1InvoiceitemCreatedEvent",
    ),
    "v1.invoiceitem.deleted": (
        "stripe.events._v1_invoiceitem_deleted_event",
        "V1InvoiceitemDeletedEvent",
    ),
    "v1.invoiceitem.discount_added": (
        "stripe.events._v1_invoiceitem_discount_added_event",
        "V1InvoiceitemDiscountAddedEvent",
    ),
    "v1.invoiceitem.discount_removed": (
        "stripe.events._v1_invoiceitem_discount_removed_event",
        "V1InvoiceitemDiscountRemovedEvent",
    ),
    "v1.invoice.line_item_added": (
        "stripe.events._v1_invoice_line_item_added_event",
        "V1InvoiceLineItemAddedEvent",
    ),
    "v1.invoice.line_item_pricing_changed": (
        "stripe.events._v1_invoice_line_item_pricing_changed_event",
        "V1InvoiceLineItemPricingChangedEvent",
    ),
    "v1.invoice.line_item_quantity_changed": (
        "stripe.events._v1_invoice_line_item_quantity_changed_event",
        "V1InvoiceLineItemQuantityChangedEvent",
    ),
    "v1.invoice.line_item_removed": (
        "stripe.events._v1_invoice_line_item_removed_event",
        "V1InvoiceLineItemRemovedEvent",
    ),
    "v1.invoice.marked_uncollectible": (
        "stripe.events._v1_invoice_marked_uncollectible_event",
        "V1InvoiceMarkedUncollectibleEvent",
    ),
    "v1.invoice.overdue": (
        "stripe.events._v1_invoice_overdue_event",
        "V1InvoiceOverdueEvent",
    ),
    "v1.invoice.overpaid": (
        "stripe.events._v1_invoice_overpaid_event",
        "V1InvoiceOverpaidEvent",
    ),
    "v1.invoice.paid": (
        "stripe.events._v1_invoice_paid_event",
        "V1InvoicePaidEvent",
    ),
    "v1.invoice.payment_action_required": (
        "stripe.events._v1_invoice_payment_action_required_event",
        "V1InvoicePaymentActionRequiredEvent",
    ),
    "v1.invoice.payment_attempt_required": (
        "stripe.events._v1_invoice_payment_attempt_required_event",
        "V1InvoicePaymentAttemptRequiredEvent",
    ),
    "v1.invoice_payment.canceled": (
        "stripe.events._v1_invoice_payment_canceled_event",
        "V1InvoicePaymentCanceledEvent",
    ),
    "v1.invoice.payment_failed": (
        "stripe.events._v1_invoice_payment_failed_event",
        "V1InvoicePaymentFailedEvent",
    ),
    "v1.invoice_payment.open": (
        "stripe.events._v1_invoice_payment_open_event",
        "V1InvoicePaymentOpenEvent",
    ),
    "v1.invoice_payment.paid": (
        "stripe.events._v1_invoice_payment_paid_event",
        "V1InvoicePaymentPaidEvent",
    ),
    "v1.invoice.payment_succeeded": (
        "stripe.events._v1_invoice_payment_succeeded_event",
        "V1InvoicePaymentSucceededEvent",
    ),
    "v1.invoice.sent": (
        "stripe.events._v1_invoice_sent_event",
        "V1InvoiceSentEvent",
    ),
    "v1.invoice.upcoming": (
        "stripe.events._v1_invoice_upcoming_event",
        "V1InvoiceUpcomingEvent",
    ),
    "v1.invoice.updated": (
        "stripe.events._v1_invoice_updated_event",
        "V1InvoiceUpdatedEvent",
    ),
    "v1.invoice.voided": (
        "stripe.events._v1_invoice_voided_event",
        "V1InvoiceVoidedEvent",
    ),
    "v1.invoice.will_be_due": (
        "stripe.events._v1_invoice_will_be_due_event",
        "V1InvoiceWillBeDueEvent",
    ),
    "v1.issuing_authorization.closed": (
        "stripe.events._v1_issuing_authorization_closed_event",
        "V1IssuingAuthorizationClosedEvent",
    ),
    "v1.issuing_authorization.created": (
        "stripe.events._v1_issuing_authorization_created_event",
        "V1IssuingAuthorizationCreatedEvent",
    ),
    "v1.issuing_authorization.expired": (
        "stripe.events._v1_issuing_authorization_expired_event",
        "V1IssuingAuthorizationExpiredEvent",
    ),
    "v1.issuing_authorization.request": (
        "stripe.events._v1_issuing_authorization_request_event",
        "V1IssuingAuthorizationRequestEvent",
    ),
    "v1.issuing_authorization.reversed": (
        "stripe.events._v1_issuing_authorization_reversed_event",
        "V1IssuingAuthorizationReversedEvent",
    ),
    "v1.issuing_authorization.updated": (
        "stripe.events._v1_issuing_authorization_updated_event",
        "V1IssuingAuthorizationUpdatedEvent",
    ),
    "v1.issuing_card.activated": (
        "stripe.events._v1_issuing_card_activated_event",
        "V1IssuingCardActivatedEvent",
    ),
    "v1.issuing_card.canceled": (
        "stripe.events._v1_issuing_card_canceled_event",
        "V1IssuingCardCanceledEvent",
    ),
    "v1.issuing_card.card_delivered": (
        "stripe.events._v1_issuing_card_card_delivered_event",
        "V1IssuingCardCardDeliveredEvent",
    ),
    "v1.issuing_card.card_delivery_failed": (
        "stripe.events._v1_issuing_card_card_delivery_failed_event",
        "V1IssuingCardCardDeliveryFailedEvent",
    ),
    "v1.issuing_card.card_returned": (
        "stripe.events._v1_issuing_card_card_returned_event",
        "V1IssuingCardCardReturnedEvent",
    ),
    "v1.issuing_card.card_shipped": (
        "stripe.events._v1_issuing_card_card_shipped_event",
        "V1IssuingCardCardShippedEvent",
    ),
    "v1.issuing_card.created": (
        "stripe.events._v1_issuing_card_created_event",
        "V1IssuingCardCreatedEvent",
    ),
    "v1.issuing_card.deactivated": (
        "stripe.events._v1_issuing_card_deactivated_event",
        "V1IssuingCardDeactivatedEvent",
    ),
    "v1.issuing_cardholder.activated": (
        "stripe.events._v1_issuing_cardholder_activated_event",
        "V1IssuingCardholderActivatedEvent",
    ),
    "v1.issuing_cardholder.billing_address_changed": (
        "stripe.events._v1_issuing_cardholder_billing_address_changed_event",
        "V1IssuingCardholderBillingAddressChangedEvent",
    ),
    "v1.issuing_cardholder.blocked": (
        "stripe.events._v1_issuing_cardholder_blocked_event",
        "V1IssuingCardholderBlockedEvent",
    ),
    "v1.issuing_cardholder.created": (
        "stripe.events._v1_issuing_cardholder_created_event",
        "V1IssuingCardholderCreatedEvent",
    ),
    "v1.issuing_cardholder.deactivated": (
        "stripe.events._v1_issuing_cardholder_deactivated_event",
        "V1IssuingCardholderDeactivatedEvent",
    ),
    "v1.issuing_cardholder.requirements_changed": (
        "stripe.events._v1_issuing_cardholder_requirements_changed_event",
        "V1IssuingCardholderRequirementsChangedEvent",
    ),
    "v1.issuing_cardholder.spending_controls_changed": (
        "stripe.events._v1_issuing_cardholder_spending_controls_changed_event",
        "V1IssuingCardholderSpendingControlsChangedEvent",
    ),
    "v1.issuing_cardholder.updated": (
        "stripe.events._v1_issuing_cardholder_updated_event",
        "V1IssuingCardholderUpdatedEvent",
    ),
    "v1.issuing_card.offline_pin_active": (
        "stripe.events._v1_issuing_card_offline_pin_active_event",
        "V1IssuingCardOfflinePinActiveEvent",
    ),
    "v1.issuing_card.offline_pin_blocked": (
        "stripe.events._v1_issuing_card_offline_pin_blocked_event",
        "V1IssuingCardOfflinePinBlockedEvent",
    ),
    "v1.issuing_card.offline_pin_updating": (
        "stripe.events._v1_issuing_card_offline_pin_updating_event",
        "V1IssuingCardOfflinePinUpdatingEvent",
    ),
    "v1.issuing_card.online_pin_active": (
        "stripe.events._v1_issuing_card_online_pin_active_event",
        "V1IssuingCardOnlinePinActiveEvent",
    ),
    "v1.issuing_card.online_pin_blocked": (
        "stripe.events._v1_issuing_card_online_pin_blocked_event",
        "V1IssuingCardOnlinePinBlockedEvent",
    ),
    "v1.issuing_card.replaced": (
        "stripe.events._v1_issuing_card_replaced_event",
        "V1IssuingCardReplacedEvent",
    ),
    "v1.issuing_card.updated": (
        "stripe.events._v1_issuing_card_updated_event",
        "V1IssuingCardUpdatedEvent",
    ),
    "v1.issuing_dispute.closed": (
        "stripe.events._v1_issuing_dispute_closed_event",
        "V1IssuingDisputeClosedEvent",
    ),
    "v1.issuing_dispute.created": (
        "stripe.events._v1_issuing_dispute_created_event",
        "V1IssuingDisputeCreatedEvent",
    ),
    "v1.issuing_dispute.expired": (
        "stripe.events._v1_issuing_dispute_expired_event",
        "V1IssuingDisputeExpiredEvent",
    ),
    "v1.issuing_dispute.funds_reinstated": (
        "stripe.events._v1_issuing_dispute_funds_reinstated_event",
        "V1IssuingDisputeFundsReinstatedEvent",
    ),
    "v1.issuing_dispute.funds_rescinded": (
        "stripe.events._v1_issuing_dispute_funds_rescinded_event",
        "V1IssuingDisputeFundsRescindedEvent",
    ),
    "v1.issuing_dispute.lost": (
        "stripe.events._v1_issuing_dispute_lost_event",
        "V1IssuingDisputeLostEvent",
    ),
    "v1.issuing_dispute.submitted": (
        "stripe.events._v1_issuing_dispute_submitted_event",
        "V1IssuingDisputeSubmittedEvent",
    ),
    "v1.issuing_dispute.updated": (
        "stripe.events._v1_issuing_dispute_updated_event",
        "V1IssuingDisputeUpdatedEvent",
    ),
    "v1.issuing_dispute.won": (
        "stripe.events._v1_issuing_dispute_won_event",
        "V1IssuingDisputeWonEvent",
    ),
    "v1.issuing_personalization_design.activated": (
        "stripe.events._v1_issuing_personalization_design_activated_event",
        "V1IssuingPersonalizationDesignActivatedEvent",
    ),
    "v1.issuing_personalization_design.created": (
        "stripe.events._v1_issuing_personalization_design_created_event",
        "V1IssuingPersonalizationDesignCreatedEvent",
    ),
    "v1.issuing_personalization_design.deactivated": (
        "stripe.events._v1_issuing_personalization_design_deactivated_event",
        "V1IssuingPersonalizationDesignDeactivatedEvent",
    ),
    "v1.issuing_personalization_design.rejected": (
        "stripe.events._v1_issuing_personalization_design_rejected_event",
        "V1IssuingPersonalizationDesignRejectedEvent",
    ),
    "v1.issuing_personalization_design.updated": (
        "stripe.events._v1_issuing_personalization_design_updated_event",
        "V1IssuingPersonalizationDesignUpdatedEvent",
    ),
    "v1.issuing_token.activated": (
        "stripe.events._v1_issuing_token_activated_event",
        "V1IssuingTokenActivatedEvent",
    ),
    "v1.issuing_token.created": (
        "stripe.events._v1_issuing_token_created_event",
        "V1IssuingTokenCreatedEvent",
    ),
    "v1.issuing_token.deleted": (
        "stripe.events._v1_issuing_token_deleted_event",
        "V1IssuingTokenDeletedEvent",
    ),
    "v1.issuing_token.migrated": (
        "stripe.events._v1_issuing_token_migrated_event",
        "V1IssuingTokenMigratedEvent",
    ),
    "v1.issuing_token.suspended": (
        "stripe.events._v1_issuing_token_suspended_event",
        "V1IssuingTokenSuspendedEvent",
    ),
    "v1.issuing_token.updated": (
        "stripe.events._v1_issuing_token_updated_event",
        "V1IssuingTokenUpdatedEvent",
    ),
    "v1.issuing_transaction.created": (
        "stripe.events._v1_issuing_transaction_created_event",
        "V1IssuingTransactionCreatedEvent",
    ),
    "v1.issuing_transaction.dispute_linked": (
        "stripe.events._v1_issuing_transaction_dispute_linked_event",
        "V1IssuingTransactionDisputeLinkedEvent",
    ),
    "v1.issuing_transaction.purchase_details_receipt_updated": (
        "stripe.events._v1_issuing_transaction_purchase_details_receipt_updated_event",
        "V1IssuingTransactionPurchaseDetailsReceiptUpdatedEvent",
    ),
    "v1.issuing_transaction.updated": (
        "stripe.events._v1_issuing_transaction_updated_event",
        "V1IssuingTransactionUpdatedEvent",
    ),
    "v1.mandate.active": (
        "stripe.events._v1_mandate_active_event",
        "V1MandateActiveEvent",
    ),
    "v1.mandate.inactive": (
        "stripe.events._v1_mandate_inactive_event",
        "V1MandateInactiveEvent",
    ),
    "v1.mandate.pending": (
        "stripe.events._v1_mandate_pending_event",
        "V1MandatePendingEvent",
    ),
    "v1.mandate.updated": (
        "stripe.events._v1_mandate_updated_event",
        "V1MandateUpdatedEvent",
    ),
    "v1.payment_attempt_record_entry.anomalous_guaranteed": (
        "stripe.events._v1_payment_attempt_record_entry_anomalous_guaranteed_event",
        "V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent",
    ),
    "v1.payment_attempt_record_entry.authenticated": (
        "stripe.events._v1_payment_attempt_record_entry_authenticated_event",
        "V1PaymentAttemptRecordEntryAuthenticatedEvent",
    ),
    "v1.payment_attempt_record_entry.authorized": (
        "stripe.events._v1_payment_attempt_record_entry_authorized_event",
        "V1PaymentAttemptRecordEntryAuthorizedEvent",
    ),
    "v1.payment_attempt_record_entry.canceled": (
        "stripe.events._v1_payment_attempt_record_entry_canceled_event",
        "V1PaymentAttemptRecordEntryCanceledEvent",
    ),
    "v1.payment_attempt_record_entry.capture_initiated": (
        "stripe.events._v1_payment_attempt_record_entry_capture_initiated_event",
        "V1PaymentAttemptRecordEntryCaptureInitiatedEvent",
    ),
    "v1.payment_attempt_record_entry.capture_settled": (
        "stripe.events._v1_payment_attempt_record_entry_capture_settled_event",
        "V1PaymentAttemptRecordEntryCaptureSettledEvent",
    ),
    "v1.payment_attempt_record_entry.failed": (
        "stripe.events._v1_payment_attempt_record_entry_failed_event",
        "V1PaymentAttemptRecordEntryFailedEvent",
    ),
    "v1.payment_attempt_record_entry.guaranteed": (
        "stripe.events._v1_payment_attempt_record_entry_guaranteed_event",
        "V1PaymentAttemptRecordEntryGuaranteedEvent",
    ),
    "v1.payment_attempt_record_entry.initiated": (
        "stripe.events._v1_payment_attempt_record_entry_initiated_event",
        "V1PaymentAttemptRecordEntryInitiatedEvent",
    ),
    "v1.payment_attempt_record_entry.refunded": (
        "stripe.events._v1_payment_attempt_record_entry_refunded_event",
        "V1PaymentAttemptRecordEntryRefundedEvent",
    ),
    "v1.payment_attempt_record_entry.refund_failed": (
        "stripe.events._v1_payment_attempt_record_entry_refund_failed_event",
        "V1PaymentAttemptRecordEntryRefundFailedEvent",
    ),
    "v1.payment_attempt_record_entry.refund_initiated": (
        "stripe.events._v1_payment_attempt_record_entry_refund_initiated_event",
        "V1PaymentAttemptRecordEntryRefundInitiatedEvent",
    ),
    "v1.payment_intent.amount_capturable_updated": (
        "stripe.events._v1_payment_intent_amount_capturable_updated_event",
        "V1PaymentIntentAmountCapturableUpdatedEvent",
    ),
    "v1.payment_intent.canceled": (
        "stripe.events._v1_payment_intent_canceled_event",
        "V1PaymentIntentCanceledEvent",
    ),
    "v1.payment_intent.created": (
        "stripe.events._v1_payment_intent_created_event",
        "V1PaymentIntentCreatedEvent",
    ),
    "v1.payment_intent.partially_funded": (
        "stripe.events._v1_payment_intent_partially_funded_event",
        "V1PaymentIntentPartiallyFundedEvent",
    ),
    "v1.payment_intent.payment_failed": (
        "stripe.events._v1_payment_intent_payment_failed_event",
        "V1PaymentIntentPaymentFailedEvent",
    ),
    "v1.payment_intent.processing": (
        "stripe.events._v1_payment_intent_processing_event",
        "V1PaymentIntentProcessingEvent",
    ),
    "v1.payment_intent.requires_action": (
        "stripe.events._v1_payment_intent_requires_action_event",
        "V1PaymentIntentRequiresActionEvent",
    ),
    "v1.payment_intent.requires_capture": (
        "stripe.events._v1_payment_intent_requires_capture_event",
        "V1PaymentIntentRequiresCaptureEvent",
    ),
    "v1.payment_intent.requires_reauthorization": (
        "stripe.events._v1_payment_intent_requires_reauthorization_event",
        "V1PaymentIntentRequiresReauthorizationEvent",
    ),
    "v1.payment_intent.succeeded": (
        "stripe.events._v1_payment_intent_succeeded_event",
        "V1PaymentIntentSucceededEvent",
    ),
    "v1.payment_link.activated": (
        "stripe.events._v1_payment_link_activated_event",
        "V1PaymentLinkActivatedEvent",
    ),
    "v1.payment_link.created": (
        "stripe.events._v1_payment_link_created_event",
        "V1PaymentLinkCreatedEvent",
    ),
    "v1.payment_link.deactivated": (
        "stripe.events._v1_payment_link_deactivated_event",
        "V1PaymentLinkDeactivatedEvent",
    ),
    "v1.payment_link.updated": (
        "stripe.events._v1_payment_link_updated_event",
        "V1PaymentLinkUpdatedEvent",
    ),
    "v1.payment_method.allow_redisplay_changed": (
        "stripe.events._v1_payment_method_allow_redisplay_changed_event",
        "V1PaymentMethodAllowRedisplayChangedEvent",
    ),
    "v1.payment_method.attached": (
        "stripe.events._v1_payment_method_attached_event",
        "V1PaymentMethodAttachedEvent",
    ),
    "v1.payment_method.automatically_updated": (
        "stripe.events._v1_payment_method_automatically_updated_event",
        "V1PaymentMethodAutomaticallyUpdatedEvent",
    ),
    "v1.payment_method.created": (
        "stripe.events._v1_payment_method_created_event",
        "V1PaymentMethodCreatedEvent",
    ),
    "v1.payment_method.detached": (
        "stripe.events._v1_payment_method_detached_event",
        "V1PaymentMethodDetachedEvent",
    ),
    "v1.payment_method.updated": (
        "stripe.events._v1_payment_method_updated_event",
        "V1PaymentMethodUpdatedEvent",
    ),
    "v1.payout.canceled": (
        "stripe.events._v1_payout_canceled_event",
        "V1PayoutCanceledEvent",
    ),
    "v1.payout.created": (
        "stripe.events._v1_payout_created_event",
        "V1PayoutCreatedEvent",
    ),
    "v1.payout.failed": (
        "stripe.events._v1_payout_failed_event",
        "V1PayoutFailedEvent",
    ),
    "v1.payout.in_transit": (
        "stripe.events._v1_payout_in_transit_event",
        "V1PayoutInTransitEvent",
    ),
    "v1.payout.paid": (
        "stripe.events._v1_payout_paid_event",
        "V1PayoutPaidEvent",
    ),
    "v1.payout.reconciliation_completed": (
        "stripe.events._v1_payout_reconciliation_completed_event",
        "V1PayoutReconciliationCompletedEvent",
    ),
    "v1.payout.updated": (
        "stripe.events._v1_payout_updated_event",
        "V1PayoutUpdatedEvent",
    ),
    "v1.person.address_changed": (
        "stripe.events._v1_person_address_changed_event",
        "V1PersonAddressChangedEvent",
    ),
    "v1.person.created": (
        "stripe.events._v1_person_created_event",
        "V1PersonCreatedEvent",
    ),
    "v1.person.deleted": (
        "stripe.events._v1_person_deleted_event",
        "V1PersonDeletedEvent",
    ),
    "v1.person.id_number_changed": (
        "stripe.events._v1_person_id_number_changed_event",
        "V1PersonIdNumberChangedEvent",
    ),
    "v1.person.relationship_changed": (
        "stripe.events._v1_person_relationship_changed_event",
        "V1PersonRelationshipChangedEvent",
    ),
    "v1.person.requirements_changed": (
        "stripe.events._v1_person_requirements_changed_event",
        "V1PersonRequirementsChangedEvent",
    ),
    "v1.person.updated": (
        "stripe.events._v1_person_updated_event",
        "V1PersonUpdatedEvent",
    ),
    "v1.plan.created": (
        "stripe.events._v1_plan_created_event",
        "V1PlanCreatedEvent",
    ),
    "v1.plan.deleted": (
        "stripe.events._v1_plan_deleted_event",
        "V1PlanDeletedEvent",
    ),
    "v1.plan.updated": (
        "stripe.events._v1_plan_updated_event",
        "V1PlanUpdatedEvent",
    ),
    "v1.price.activated": (
        "stripe.events._v1_price_activated_event",
        "V1PriceActivatedEvent",
    ),
    "v1.price.created": (
        "stripe.events._v1_price_created_event",
        "V1PriceCreatedEvent",
    ),
    "v1.price.deactivated": (
        "stripe.events._v1_price_deactivated_event",
        "V1PriceDeactivatedEvent",
    ),
    "v1.price.deleted": (
        "stripe.events._v1_price_deleted_event",
        "V1PriceDeletedEvent",
    ),
    "v1.price.lookup_key_changed": (
        "stripe.events._v1_price_lookup_key_changed_event",
        "V1PriceLookupKeyChangedEvent",
    ),
    "v1.price.tax_behavior_changed": (
        "stripe.events._v1_price_tax_behavior_changed_event",
        "V1PriceTaxBehaviorChangedEvent",
    ),
    "v1.price.updated": (
        "stripe.events._v1_price_updated_event",
        "V1PriceUpdatedEvent",
    ),
    "v1.product.activated": (
        "stripe.events._v1_product_activated_event",
        "V1ProductActivatedEvent",
    ),
    "v1.product.created": (
        "stripe.events._v1_product_created_event",
        "V1ProductCreatedEvent",
    ),
    "v1.product.deactivated": (
        "stripe.events._v1_product_deactivated_event",
        "V1ProductDeactivatedEvent",
    ),
    "v1.product.default_price_changed": (
        "stripe.events._v1_product_default_price_changed_event",
        "V1ProductDefaultPriceChangedEvent",
    ),
    "v1.product.deleted": (
        "stripe.events._v1_product_deleted_event",
        "V1ProductDeletedEvent",
    ),
    "v1.product.tax_code_changed": (
        "stripe.events._v1_product_tax_code_changed_event",
        "V1ProductTaxCodeChangedEvent",
    ),
    "v1.product.updated": (
        "stripe.events._v1_product_updated_event",
        "V1ProductUpdatedEvent",
    ),
    "v1.promotion_code.created": (
        "stripe.events._v1_promotion_code_created_event",
        "V1PromotionCodeCreatedEvent",
    ),
    "v1.promotion_code.fully_redeemed": (
        "stripe.events._v1_promotion_code_fully_redeemed_event",
        "V1PromotionCodeFullyRedeemedEvent",
    ),
    "v1.promotion_code.updated": (
        "stripe.events._v1_promotion_code_updated_event",
        "V1PromotionCodeUpdatedEvent",
    ),
    "v1.quote.accepted": (
        "stripe.events._v1_quote_accepted_event",
        "V1QuoteAcceptedEvent",
    ),
    "v1.quote.canceled": (
        "stripe.events._v1_quote_canceled_event",
        "V1QuoteCanceledEvent",
    ),
    "v1.quote.created": (
        "stripe.events._v1_quote_created_event",
        "V1QuoteCreatedEvent",
    ),
    "v1.quote.finalized": (
        "stripe.events._v1_quote_finalized_event",
        "V1QuoteFinalizedEvent",
    ),
    "v1.radar.early_fraud_warning.actionable_changed": (
        "stripe.events._v1_radar_early_fraud_warning_actionable_changed_event",
        "V1RadarEarlyFraudWarningActionableChangedEvent",
    ),
    "v1.radar.early_fraud_warning.created": (
        "stripe.events._v1_radar_early_fraud_warning_created_event",
        "V1RadarEarlyFraudWarningCreatedEvent",
    ),
    "v1.radar.early_fraud_warning.updated": (
        "stripe.events._v1_radar_early_fraud_warning_updated_event",
        "V1RadarEarlyFraudWarningUpdatedEvent",
    ),
    "v1.refund.canceled": (
        "stripe.events._v1_refund_canceled_event",
        "V1RefundCanceledEvent",
    ),
    "v1.refund.created": (
        "stripe.events._v1_refund_created_event",
        "V1RefundCreatedEvent",
    ),
    "v1.refund.failed": (
        "stripe.events._v1_refund_failed_event",
        "V1RefundFailedEvent",
    ),
    "v1.refund.pending": (
        "stripe.events._v1_refund_pending_event",
        "V1RefundPendingEvent",
    ),
    "v1.refund.requires_action": (
        "stripe.events._v1_refund_requires_action_event",
        "V1RefundRequiresActionEvent",
    ),
    "v1.refund.succeeded": (
        "stripe.events._v1_refund_succeeded_event",
        "V1RefundSucceededEvent",
    ),
    "v1.refund.updated": (
        "stripe.events._v1_refund_updated_event",
        "V1RefundUpdatedEvent",
    ),
    "v1.reporting.report_type.data_available": (
        "stripe.events._v1_reporting_report_type_data_available_event",
        "V1ReportingReportTypeDataAvailableEvent",
    ),
    "v1.reserve.hold.release_schedule_changed": (
        "stripe.events._v1_reserve_hold_release_schedule_changed_event",
        "V1ReserveHoldReleaseScheduleChangedEvent",
    ),
    "v1.reserve.plan.percent_changed": (
        "stripe.events._v1_reserve_plan_percent_changed_event",
        "V1ReservePlanPercentChangedEvent",
    ),
    "v1.review.approved": (
        "stripe.events._v1_review_approved_event",
        "V1ReviewApprovedEvent",
    ),
    "v1.review.closed": (
        "stripe.events._v1_review_closed_event",
        "V1ReviewClosedEvent",
    ),
    "v1.review.opened": (
        "stripe.events._v1_review_opened_event",
        "V1ReviewOpenedEvent",
    ),
    "v1.setup_intent.canceled": (
        "stripe.events._v1_setup_intent_canceled_event",
        "V1SetupIntentCanceledEvent",
    ),
    "v1.setup_intent.created": (
        "stripe.events._v1_setup_intent_created_event",
        "V1SetupIntentCreatedEvent",
    ),
    "v1.setup_intent.processing": (
        "stripe.events._v1_setup_intent_processing_event",
        "V1SetupIntentProcessingEvent",
    ),
    "v1.setup_intent.requires_action": (
        "stripe.events._v1_setup_intent_requires_action_event",
        "V1SetupIntentRequiresActionEvent",
    ),
    "v1.setup_intent.requires_confirmation": (
        "stripe.events._v1_setup_intent_requires_confirmation_event",
        "V1SetupIntentRequiresConfirmationEvent",
    ),
    "v1.setup_intent.requires_payment_method": (
        "stripe.events._v1_setup_intent_requires_payment_method_event",
        "V1SetupIntentRequiresPaymentMethodEvent",
    ),
    "v1.setup_intent.setup_failed": (
        "stripe.events._v1_setup_intent_setup_failed_event",
        "V1SetupIntentSetupFailedEvent",
    ),
    "v1.setup_intent.succeeded": (
        "stripe.events._v1_setup_intent_succeeded_event",
        "V1SetupIntentSucceededEvent",
    ),
    "v1.sigma.scheduled_query_run.created": (
        "stripe.events._v1_sigma_scheduled_query_run_created_event",
        "V1SigmaScheduledQueryRunCreatedEvent",
    ),
    "v1.source.canceled": (
        "stripe.events._v1_source_canceled_event",
        "V1SourceCanceledEvent",
    ),
    "v1.source.chargeable": (
        "stripe.events._v1_source_chargeable_event",
        "V1SourceChargeableEvent",
    ),
    "v1.source.consumed": (
        "stripe.events._v1_source_consumed_event",
        "V1SourceConsumedEvent",
    ),
    "v1.source.failed": (
        "stripe.events._v1_source_failed_event",
        "V1SourceFailedEvent",
    ),
    "v1.source.mandate_notification.pending": (
        "stripe.events._v1_source_mandate_notification_pending_event",
        "V1SourceMandateNotificationPendingEvent",
    ),
    "v1.source.mandate_notification.submitted": (
        "stripe.events._v1_source_mandate_notification_submitted_event",
        "V1SourceMandateNotificationSubmittedEvent",
    ),
    "v1.source.mandate_revoked": (
        "stripe.events._v1_source_mandate_revoked_event",
        "V1SourceMandateRevokedEvent",
    ),
    "v1.source.pending": (
        "stripe.events._v1_source_pending_event",
        "V1SourcePendingEvent",
    ),
    "v1.source.refund_attributes_required": (
        "stripe.events._v1_source_refund_attributes_required_event",
        "V1SourceRefundAttributesRequiredEvent",
    ),
    "v1.source.transaction.failed": (
        "stripe.events._v1_source_transaction_failed_event",
        "V1SourceTransactionFailedEvent",
    ),
    "v1.source.transaction.pending": (
        "stripe.events._v1_source_transaction_pending_event",
        "V1SourceTransactionPendingEvent",
    ),
    "v1.source.transaction.succeeded": (
        "stripe.events._v1_source_transaction_succeeded_event",
        "V1SourceTransactionSucceededEvent",
    ),
    "v1.subscription_schedule.aborted": (
        "stripe.events._v1_subscription_schedule_aborted_event",
        "V1SubscriptionScheduleAbortedEvent",
    ),
    "v1.subscription_schedule.canceled": (
        "stripe.events._v1_subscription_schedule_canceled_event",
        "V1SubscriptionScheduleCanceledEvent",
    ),
    "v1.subscription_schedule.completed": (
        "stripe.events._v1_subscription_schedule_completed_event",
        "V1SubscriptionScheduleCompletedEvent",
    ),
    "v1.subscription_schedule.created": (
        "stripe.events._v1_subscription_schedule_created_event",
        "V1SubscriptionScheduleCreatedEvent",
    ),
    "v1.subscription_schedule.expiring": (
        "stripe.events._v1_subscription_schedule_expiring_event",
        "V1SubscriptionScheduleExpiringEvent",
    ),
    "v1.subscription_schedule.phase_added": (
        "stripe.events._v1_subscription_schedule_phase_added_event",
        "V1SubscriptionSchedulePhaseAddedEvent",
    ),
    "v1.subscription_schedule.phase_default_tax_rates_changed": (
        "stripe.events._v1_subscription_schedule_phase_default_tax_rates_changed_event",
        "V1SubscriptionSchedulePhaseDefaultTaxRatesChangedEvent",
    ),
    "v1.subscription_schedule.phase_end_date_changed": (
        "stripe.events._v1_subscription_schedule_phase_end_date_changed_event",
        "V1SubscriptionSchedulePhaseEndDateChangedEvent",
    ),
    "v1.subscription_schedule.phase_removed": (
        "stripe.events._v1_subscription_schedule_phase_removed_event",
        "V1SubscriptionSchedulePhaseRemovedEvent",
    ),
    "v1.subscription_schedule.phase_started": (
        "stripe.events._v1_subscription_schedule_phase_started_event",
        "V1SubscriptionSchedulePhaseStartedEvent",
    ),
    "v1.subscription_schedule.phase_trial_end_changed": (
        "stripe.events._v1_subscription_schedule_phase_trial_end_changed_event",
        "V1SubscriptionSchedulePhaseTrialEndChangedEvent",
    ),
    "v1.subscription_schedule.released": (
        "stripe.events._v1_subscription_schedule_released_event",
        "V1SubscriptionScheduleReleasedEvent",
    ),
    "v1.subscription_schedule.updated": (
        "stripe.events._v1_subscription_schedule_updated_event",
        "V1SubscriptionScheduleUpdatedEvent",
    ),
    "v1.tax_rate.activated": (
        "stripe.events._v1_tax_rate_activated_event",
        "V1TaxRateActivatedEvent",
    ),
    "v1.tax_rate.created": (
        "stripe.events._v1_tax_rate_created_event",
        "V1TaxRateCreatedEvent",
    ),
    "v1.tax_rate.deactivated": (
        "stripe.events._v1_tax_rate_deactivated_event",
        "V1TaxRateDeactivatedEvent",
    ),
    "v1.tax_rate.updated": (
        "stripe.events._v1_tax_rate_updated_event",
        "V1TaxRateUpdatedEvent",
    ),
    "v1.tax.settings.active": (
        "stripe.events._v1_tax_settings_active_event",
        "V1TaxSettingsActiveEvent",
    ),
    "v1.tax.settings.pending": (
        "stripe.events._v1_tax_settings_pending_event",
        "V1TaxSettingsPendingEvent",
    ),
    "v1.tax.settings.updated": (
        "stripe.events._v1_tax_settings_updated_event",
        "V1TaxSettingsUpdatedEvent",
    ),
    "v1.terminal.reader.action_failed": (
        "stripe.events._v1_terminal_reader_action_failed_event",
        "V1TerminalReaderActionFailedEvent",
    ),
    "v1.terminal.reader.action_succeeded": (
        "stripe.events._v1_terminal_reader_action_succeeded_event",
        "V1TerminalReaderActionSucceededEvent",
    ),
    "v1.terminal.reader.action_updated": (
        "stripe.events._v1_terminal_reader_action_updated_event",
        "V1TerminalReaderActionUpdatedEvent",
    ),
    "v1.test_helpers.test_clock.advancing": (
        "stripe.events._v1_test_helpers_test_clock_advancing_event",
        "V1TestHelpersTestClockAdvancingEvent",
    ),
    "v1.test_helpers.test_clock.created": (
        "stripe.events._v1_test_helpers_test_clock_created_event",
        "V1TestHelpersTestClockCreatedEvent",
    ),
    "v1.test_helpers.test_clock.deleted": (
        "stripe.events._v1_test_helpers_test_clock_deleted_event",
        "V1TestHelpersTestClockDeletedEvent",
    ),
    "v1.test_helpers.test_clock.internal_failure": (
        "stripe.events._v1_test_helpers_test_clock_internal_failure_event",
        "V1TestHelpersTestClockInternalFailureEvent",
    ),
    "v1.test_helpers.test_clock.ready": (
        "stripe.events._v1_test_helpers_test_clock_ready_event",
        "V1TestHelpersTestClockReadyEvent",
    ),
    "v1.topup.canceled": (
        "stripe.events._v1_topup_canceled_event",
        "V1TopupCanceledEvent",
    ),
    "v1.topup.created": (
        "stripe.events._v1_topup_created_event",
        "V1TopupCreatedEvent",
    ),
    "v1.topup.failed": (
        "stripe.events._v1_topup_failed_event",
        "V1TopupFailedEvent",
    ),
    "v1.topup.reversed": (
        "stripe.events._v1_topup_reversed_event",
        "V1TopupReversedEvent",
    ),
    "v1.topup.succeeded": (
        "stripe.events._v1_topup_succeeded_event",
        "V1TopupSucceededEvent",
    ),
    "v1.transfer.created": (
        "stripe.events._v1_transfer_created_event",
        "V1TransferCreatedEvent",
    ),
    "v1.transfer.reversed": (
        "stripe.events._v1_transfer_reversed_event",
        "V1TransferReversedEvent",
    ),
    "v1.transfer.updated": (
        "stripe.events._v1_transfer_updated_event",
        "V1TransferUpdatedEvent",
    ),
    "v1.treasury.received_debit.failed": (
        "stripe.events._v1_treasury_received_debit_failed_event",
        "V1TreasuryReceivedDebitFailedEvent",
    ),
    "v1.treasury.received_debit.succeeded": (
        "stripe.events._v1_treasury_received_debit_succeeded_event",
        "V1TreasuryReceivedDebitSucceededEvent",
    ),
    "v2.billing.contract.activated": (
        "stripe.events._v2_billing_contract_activated_event",
        "V2BillingContractActivatedEvent",
    ),
    "v2.billing.contract.canceled": (
        "stripe.events._v2_billing_contract_canceled_event",
        "V2BillingContractCanceledEvent",
    ),
    "v2.billing.contract.collection_blocked": (
        "stripe.events._v2_billing_contract_collection_blocked_event",
        "V2BillingContractCollectionBlockedEvent",
    ),
    "v2.billing.contract.collection_current": (
        "stripe.events._v2_billing_contract_collection_current_event",
        "V2BillingContractCollectionCurrentEvent",
    ),
    "v2.billing.contract.collection_past_due": (
        "stripe.events._v2_billing_contract_collection_past_due_event",
        "V2BillingContractCollectionPastDueEvent",
    ),
    "v2.billing.contract.collection_unpaid": (
        "stripe.events._v2_billing_contract_collection_unpaid_event",
        "V2BillingContractCollectionUnpaidEvent",
    ),
    "v2.billing.contract.created": (
        "stripe.events._v2_billing_contract_created_event",
        "V2BillingContractCreatedEvent",
    ),
    "v2.billing.contract.ended": (
        "stripe.events._v2_billing_contract_ended_event",
        "V2BillingContractEndedEvent",
    ),
    "v2.billing.contract_term.created": (
        "stripe.events._v2_billing_contract_term_created_event",
        "V2BillingContractTermCreatedEvent",
    ),
    "v2.billing.contract_term.deleted": (
        "stripe.events._v2_billing_contract_term_deleted_event",
        "V2BillingContractTermDeletedEvent",
    ),
    "v2.billing.contract_term.pricing_override_ended": (
        "stripe.events._v2_billing_contract_term_pricing_override_ended_event",
        "V2BillingContractTermPricingOverrideEndedEvent",
    ),
    "v2.billing.contract_term.pricing_override_started": (
        "stripe.events._v2_billing_contract_term_pricing_override_started_event",
        "V2BillingContractTermPricingOverrideStartedEvent",
    ),
    "v2.billing.contract_term.recurring_price_ended": (
        "stripe.events._v2_billing_contract_term_recurring_price_ended_event",
        "V2BillingContractTermRecurringPriceEndedEvent",
    ),
    "v2.billing.contract_term.recurring_price_started": (
        "stripe.events._v2_billing_contract_term_recurring_price_started_event",
        "V2BillingContractTermRecurringPriceStartedEvent",
    ),
    "v2.billing.contract_term.scheduled_fee_service_period_ended": (
        "stripe.events._v2_billing_contract_term_scheduled_fee_service_period_ended_event",
        "V2BillingContractTermScheduledFeeServicePeriodEndedEvent",
    ),
    "v2.billing.contract_term.scheduled_fee_service_period_started": (
        "stripe.events._v2_billing_contract_term_scheduled_fee_service_period_started_event",
        "V2BillingContractTermScheduledFeeServicePeriodStartedEvent",
    ),
    "v2.billing.contract_term.updated": (
        "stripe.events._v2_billing_contract_term_updated_event",
        "V2BillingContractTermUpdatedEvent",
    ),
    "v2.billing.contract.updated": (
        "stripe.events._v2_billing_contract_updated_event",
        "V2BillingContractUpdatedEvent",
    ),
    "v2.billing.licensed_item.created": (
        "stripe.events._v2_billing_licensed_item_created_event",
        "V2BillingLicensedItemCreatedEvent",
    ),
    "v2.billing.licensed_item.updated": (
        "stripe.events._v2_billing_licensed_item_updated_event",
        "V2BillingLicensedItemUpdatedEvent",
    ),
    "v2.billing.license_fee.created": (
        "stripe.events._v2_billing_license_fee_created_event",
        "V2BillingLicenseFeeCreatedEvent",
    ),
    "v2.billing.license_fee.updated": (
        "stripe.events._v2_billing_license_fee_updated_event",
        "V2BillingLicenseFeeUpdatedEvent",
    ),
    "v2.billing.license_fee_version.created": (
        "stripe.events._v2_billing_license_fee_version_created_event",
        "V2BillingLicenseFeeVersionCreatedEvent",
    ),
    "v2.billing.metered_item.created": (
        "stripe.events._v2_billing_metered_item_created_event",
        "V2BillingMeteredItemCreatedEvent",
    ),
    "v2.billing.metered_item.updated": (
        "stripe.events._v2_billing_metered_item_updated_event",
        "V2BillingMeteredItemUpdatedEvent",
    ),
    "v2.billing.pricing_plan_component.created": (
        "stripe.events._v2_billing_pricing_plan_component_created_event",
        "V2BillingPricingPlanComponentCreatedEvent",
    ),
    "v2.billing.pricing_plan_component.updated": (
        "stripe.events._v2_billing_pricing_plan_component_updated_event",
        "V2BillingPricingPlanComponentUpdatedEvent",
    ),
    "v2.billing.pricing_plan.created": (
        "stripe.events._v2_billing_pricing_plan_created_event",
        "V2BillingPricingPlanCreatedEvent",
    ),
    "v2.billing.pricing_plan_subscription.collection_awaiting_customer_action": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_awaiting_customer_action_event",
        "V2BillingPricingPlanSubscriptionCollectionAwaitingCustomerActionEvent",
    ),
    "v2.billing.pricing_plan_subscription.collection_current": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_current_event",
        "V2BillingPricingPlanSubscriptionCollectionCurrentEvent",
    ),
    "v2.billing.pricing_plan_subscription.collection_past_due": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_past_due_event",
        "V2BillingPricingPlanSubscriptionCollectionPastDueEvent",
    ),
    "v2.billing.pricing_plan_subscription.collection_paused": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_paused_event",
        "V2BillingPricingPlanSubscriptionCollectionPausedEvent",
    ),
    "v2.billing.pricing_plan_subscription.collection_unpaid": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_unpaid_event",
        "V2BillingPricingPlanSubscriptionCollectionUnpaidEvent",
    ),
    "v2.billing.pricing_plan_subscription.servicing_activated": (
        "stripe.events._v2_billing_pricing_plan_subscription_servicing_activated_event",
        "V2BillingPricingPlanSubscriptionServicingActivatedEvent",
    ),
    "v2.billing.pricing_plan_subscription.servicing_canceled": (
        "stripe.events._v2_billing_pricing_plan_subscription_servicing_canceled_event",
        "V2BillingPricingPlanSubscriptionServicingCanceledEvent",
    ),
    "v2.billing.pricing_plan_subscription.servicing_paused": (
        "stripe.events._v2_billing_pricing_plan_subscription_servicing_paused_event",
        "V2BillingPricingPlanSubscriptionServicingPausedEvent",
    ),
    "v2.billing.pricing_plan.updated": (
        "stripe.events._v2_billing_pricing_plan_updated_event",
        "V2BillingPricingPlanUpdatedEvent",
    ),
    "v2.billing.pricing_plan_version.created": (
        "stripe.events._v2_billing_pricing_plan_version_created_event",
        "V2BillingPricingPlanVersionCreatedEvent",
    ),
    "v2.billing.rate_card.created": (
        "stripe.events._v2_billing_rate_card_created_event",
        "V2BillingRateCardCreatedEvent",
    ),
    "v2.billing.rate_card_custom_pricing_unit_overage_rate.created": (
        "stripe.events._v2_billing_rate_card_custom_pricing_unit_overage_rate_created_event",
        "V2BillingRateCardCustomPricingUnitOverageRateCreatedEvent",
    ),
    "v2.billing.rate_card_rate.created": (
        "stripe.events._v2_billing_rate_card_rate_created_event",
        "V2BillingRateCardRateCreatedEvent",
    ),
    "v2.billing.rate_card_subscription.activated": (
        "stripe.events._v2_billing_rate_card_subscription_activated_event",
        "V2BillingRateCardSubscriptionActivatedEvent",
    ),
    "v2.billing.rate_card_subscription.canceled": (
        "stripe.events._v2_billing_rate_card_subscription_canceled_event",
        "V2BillingRateCardSubscriptionCanceledEvent",
    ),
    "v2.billing.rate_card_subscription.collection_awaiting_customer_action": (
        "stripe.events._v2_billing_rate_card_subscription_collection_awaiting_customer_action_event",
        "V2BillingRateCardSubscriptionCollectionAwaitingCustomerActionEvent",
    ),
    "v2.billing.rate_card_subscription.collection_current": (
        "stripe.events._v2_billing_rate_card_subscription_collection_current_event",
        "V2BillingRateCardSubscriptionCollectionCurrentEvent",
    ),
    "v2.billing.rate_card_subscription.collection_past_due": (
        "stripe.events._v2_billing_rate_card_subscription_collection_past_due_event",
        "V2BillingRateCardSubscriptionCollectionPastDueEvent",
    ),
    "v2.billing.rate_card_subscription.collection_paused": (
        "stripe.events._v2_billing_rate_card_subscription_collection_paused_event",
        "V2BillingRateCardSubscriptionCollectionPausedEvent",
    ),
    "v2.billing.rate_card_subscription.collection_unpaid": (
        "stripe.events._v2_billing_rate_card_subscription_collection_unpaid_event",
        "V2BillingRateCardSubscriptionCollectionUnpaidEvent",
    ),
    "v2.billing.rate_card_subscription.servicing_activated": (
        "stripe.events._v2_billing_rate_card_subscription_servicing_activated_event",
        "V2BillingRateCardSubscriptionServicingActivatedEvent",
    ),
    "v2.billing.rate_card_subscription.servicing_canceled": (
        "stripe.events._v2_billing_rate_card_subscription_servicing_canceled_event",
        "V2BillingRateCardSubscriptionServicingCanceledEvent",
    ),
    "v2.billing.rate_card_subscription.servicing_paused": (
        "stripe.events._v2_billing_rate_card_subscription_servicing_paused_event",
        "V2BillingRateCardSubscriptionServicingPausedEvent",
    ),
    "v2.billing.rate_card.updated": (
        "stripe.events._v2_billing_rate_card_updated_event",
        "V2BillingRateCardUpdatedEvent",
    ),
    "v2.billing.rate_card_version.created": (
        "stripe.events._v2_billing_rate_card_version_created_event",
        "V2BillingRateCardVersionCreatedEvent",
    ),
    "v2.commerce.product_catalog.imports.failed": (
        "stripe.events._v2_commerce_product_catalog_imports_failed_event",
        "V2CommerceProductCatalogImportsFailedEvent",
    ),
    "v2.commerce.product_catalog.imports.processing": (
        "stripe.events._v2_commerce_product_catalog_imports_processing_event",
        "V2CommerceProductCatalogImportsProcessingEvent",
    ),
    "v2.commerce.product_catalog.imports.succeeded": (
        "stripe.events._v2_commerce_product_catalog_imports_succeeded_event",
        "V2CommerceProductCatalogImportsSucceededEvent",
    ),
    "v2.commerce.product_catalog.imports.succeeded_with_errors": (
        "stripe.events._v2_commerce_product_catalog_imports_succeeded_with_errors_event",
        "V2CommerceProductCatalogImportsSucceededWithErrorsEvent",
    ),
    "v2.core.account.closed": (
        "stripe.events._v2_core_account_closed_event",
        "V2CoreAccountClosedEvent",
    ),
    "v2.core.account.connected": (
        "stripe.events._v2_core_account_connected_event",
        "V2CoreAccountConnectedEvent",
    ),
    "v2.core.account.created": (
        "stripe.events._v2_core_account_created_event",
        "V2CoreAccountCreatedEvent",
    ),
    "v2.core.account.disconnected": (
        "stripe.events._v2_core_account_disconnected_event",
        "V2CoreAccountDisconnectedEvent",
    ),
    "v2.core.account[configuration.card_creator].capability_status_updated": (
        "stripe.events._v2_core_account_including_configuration_card_creator_capability_status_updated_event",
        "V2CoreAccountIncludingConfigurationCardCreatorCapabilityStatusUpdatedEvent",
    ),
    "v2.core.account[configuration.card_creator].updated": (
        "stripe.events._v2_core_account_including_configuration_card_creator_updated_event",
        "V2CoreAccountIncludingConfigurationCardCreatorUpdatedEvent",
    ),
    "v2.core.account[configuration.customer].capability_status_updated": (
        "stripe.events._v2_core_account_including_configuration_customer_capability_status_updated_event",
        "V2CoreAccountIncludingConfigurationCustomerCapabilityStatusUpdatedEvent",
    ),
    "v2.core.account[configuration.customer].updated": (
        "stripe.events._v2_core_account_including_configuration_customer_updated_event",
        "V2CoreAccountIncludingConfigurationCustomerUpdatedEvent",
    ),
    "v2.core.account[configuration.merchant].capability_status_updated": (
        "stripe.events._v2_core_account_including_configuration_merchant_capability_status_updated_event",
        "V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent",
    ),
    "v2.core.account[configuration.merchant].updated": (
        "stripe.events._v2_core_account_including_configuration_merchant_updated_event",
        "V2CoreAccountIncludingConfigurationMerchantUpdatedEvent",
    ),
    "v2.core.account[configuration.money_manager].capability_status_updated": (
        "stripe.events._v2_core_account_including_configuration_money_manager_capability_status_updated_event",
        "V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEvent",
    ),
    "v2.core.account[configuration.money_manager].updated": (
        "stripe.events._v2_core_account_including_configuration_money_manager_updated_event",
        "V2CoreAccountIncludingConfigurationMoneyManagerUpdatedEvent",
    ),
    "v2.core.account[configuration.recipient].capability_status_updated": (
        "stripe.events._v2_core_account_including_configuration_recipient_capability_status_updated_event",
        "V2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEvent",
    ),
    "v2.core.account[configuration.recipient].updated": (
        "stripe.events._v2_core_account_including_configuration_recipient_updated_event",
        "V2CoreAccountIncludingConfigurationRecipientUpdatedEvent",
    ),
    "v2.core.account[defaults].updated": (
        "stripe.events._v2_core_account_including_defaults_updated_event",
        "V2CoreAccountIncludingDefaultsUpdatedEvent",
    ),
    "v2.core.account[future_requirements].updated": (
        "stripe.events._v2_core_account_including_future_requirements_updated_event",
        "V2CoreAccountIncludingFutureRequirementsUpdatedEvent",
    ),
    "v2.core.account[identity].updated": (
        "stripe.events._v2_core_account_including_identity_updated_event",
        "V2CoreAccountIncludingIdentityUpdatedEvent",
    ),
    "v2.core.account[requirements].updated": (
        "stripe.events._v2_core_account_including_requirements_updated_event",
        "V2CoreAccountIncludingRequirementsUpdatedEvent",
    ),
    "v2.core.account_link.returned": (
        "stripe.events._v2_core_account_link_returned_event",
        "V2CoreAccountLinkReturnedEvent",
    ),
    "v2.core.account_merge.created": (
        "stripe.events._v2_core_account_merge_created_event",
        "V2CoreAccountMergeCreatedEvent",
    ),
    "v2.core.account_merge.failed": (
        "stripe.events._v2_core_account_merge_failed_event",
        "V2CoreAccountMergeFailedEvent",
    ),
    "v2.core.account_merge.pending": (
        "stripe.events._v2_core_account_merge_pending_event",
        "V2CoreAccountMergePendingEvent",
    ),
    "v2.core.account_merge.reverted": (
        "stripe.events._v2_core_account_merge_reverted_event",
        "V2CoreAccountMergeRevertedEvent",
    ),
    "v2.core.account_merge.succeeded": (
        "stripe.events._v2_core_account_merge_succeeded_event",
        "V2CoreAccountMergeSucceededEvent",
    ),
    "v2.core.account_merge.updated": (
        "stripe.events._v2_core_account_merge_updated_event",
        "V2CoreAccountMergeUpdatedEvent",
    ),
    "v2.core.account_person.created": (
        "stripe.events._v2_core_account_person_created_event",
        "V2CoreAccountPersonCreatedEvent",
    ),
    "v2.core.account_person.deleted": (
        "stripe.events._v2_core_account_person_deleted_event",
        "V2CoreAccountPersonDeletedEvent",
    ),
    "v2.core.account_person.updated": (
        "stripe.events._v2_core_account_person_updated_event",
        "V2CoreAccountPersonUpdatedEvent",
    ),
    "v2.core.account_signals.fraudulent_website_ready": (
        "stripe.events._v2_core_account_signals_fraudulent_website_ready_event",
        "V2CoreAccountSignalsFraudulentWebsiteReadyEvent",
    ),
    "v2.core.account.updated": (
        "stripe.events._v2_core_account_updated_event",
        "V2CoreAccountUpdatedEvent",
    ),
    "v2.core.approval_request.approved": (
        "stripe.events._v2_core_approval_request_approved_event",
        "V2CoreApprovalRequestApprovedEvent",
    ),
    "v2.core.approval_request.canceled": (
        "stripe.events._v2_core_approval_request_canceled_event",
        "V2CoreApprovalRequestCanceledEvent",
    ),
    "v2.core.approval_request.created": (
        "stripe.events._v2_core_approval_request_created_event",
        "V2CoreApprovalRequestCreatedEvent",
    ),
    "v2.core.approval_request.expired": (
        "stripe.events._v2_core_approval_request_expired_event",
        "V2CoreApprovalRequestExpiredEvent",
    ),
    "v2.core.approval_request.failed": (
        "stripe.events._v2_core_approval_request_failed_event",
        "V2CoreApprovalRequestFailedEvent",
    ),
    "v2.core.approval_request.rejected": (
        "stripe.events._v2_core_approval_request_rejected_event",
        "V2CoreApprovalRequestRejectedEvent",
    ),
    "v2.core.approval_request.succeeded": (
        "stripe.events._v2_core_approval_request_succeeded_event",
        "V2CoreApprovalRequestSucceededEvent",
    ),
    "v2.core.batch_job.batch_failed": (
        "stripe.events._v2_core_batch_job_batch_failed_event",
        "V2CoreBatchJobBatchFailedEvent",
    ),
    "v2.core.batch_job.canceled": (
        "stripe.events._v2_core_batch_job_canceled_event",
        "V2CoreBatchJobCanceledEvent",
    ),
    "v2.core.batch_job.completed": (
        "stripe.events._v2_core_batch_job_completed_event",
        "V2CoreBatchJobCompletedEvent",
    ),
    "v2.core.batch_job.created": (
        "stripe.events._v2_core_batch_job_created_event",
        "V2CoreBatchJobCreatedEvent",
    ),
    "v2.core.batch_job.ready_for_upload": (
        "stripe.events._v2_core_batch_job_ready_for_upload_event",
        "V2CoreBatchJobReadyForUploadEvent",
    ),
    "v2.core.batch_job.timeout": (
        "stripe.events._v2_core_batch_job_timeout_event",
        "V2CoreBatchJobTimeoutEvent",
    ),
    "v2.core.batch_job.updated": (
        "stripe.events._v2_core_batch_job_updated_event",
        "V2CoreBatchJobUpdatedEvent",
    ),
    "v2.core.batch_job.upload_timeout": (
        "stripe.events._v2_core_batch_job_upload_timeout_event",
        "V2CoreBatchJobUploadTimeoutEvent",
    ),
    "v2.core.batch_job.validating": (
        "stripe.events._v2_core_batch_job_validating_event",
        "V2CoreBatchJobValidatingEvent",
    ),
    "v2.core.batch_job.validation_failed": (
        "stripe.events._v2_core_batch_job_validation_failed_event",
        "V2CoreBatchJobValidationFailedEvent",
    ),
    "v2.core.claimable_sandbox.claimed": (
        "stripe.events._v2_core_claimable_sandbox_claimed_event",
        "V2CoreClaimableSandboxClaimedEvent",
    ),
    "v2.core.claimable_sandbox.created": (
        "stripe.events._v2_core_claimable_sandbox_created_event",
        "V2CoreClaimableSandboxCreatedEvent",
    ),
    "v2.core.claimable_sandbox.expired": (
        "stripe.events._v2_core_claimable_sandbox_expired_event",
        "V2CoreClaimableSandboxExpiredEvent",
    ),
    "v2.core.claimable_sandbox.expiring": (
        "stripe.events._v2_core_claimable_sandbox_expiring_event",
        "V2CoreClaimableSandboxExpiringEvent",
    ),
    "v2.core.claimable_sandbox.updated": (
        "stripe.events._v2_core_claimable_sandbox_updated_event",
        "V2CoreClaimableSandboxUpdatedEvent",
    ),
    "v2.core.event_destination.ping": (
        "stripe.events._v2_core_event_destination_ping_event",
        "V2CoreEventDestinationPingEvent",
    ),
    "v2.core.health.api_error.firing": (
        "stripe.events._v2_core_health_api_error_firing_event",
        "V2CoreHealthApiErrorFiringEvent",
    ),
    "v2.core.health.api_error.resolved": (
        "stripe.events._v2_core_health_api_error_resolved_event",
        "V2CoreHealthApiErrorResolvedEvent",
    ),
    "v2.core.health.api_latency.firing": (
        "stripe.events._v2_core_health_api_latency_firing_event",
        "V2CoreHealthApiLatencyFiringEvent",
    ),
    "v2.core.health.api_latency.resolved": (
        "stripe.events._v2_core_health_api_latency_resolved_event",
        "V2CoreHealthApiLatencyResolvedEvent",
    ),
    "v2.core.health.authorization_rate_drop.firing": (
        "stripe.events._v2_core_health_authorization_rate_drop_firing_event",
        "V2CoreHealthAuthorizationRateDropFiringEvent",
    ),
    "v2.core.health.authorization_rate_drop.resolved": (
        "stripe.events._v2_core_health_authorization_rate_drop_resolved_event",
        "V2CoreHealthAuthorizationRateDropResolvedEvent",
    ),
    "v2.core.health.custom_payment_method_adapter_degraded.firing": (
        "stripe.events._v2_core_health_custom_payment_method_adapter_degraded_firing_event",
        "V2CoreHealthCustomPaymentMethodAdapterDegradedFiringEvent",
    ),
    "v2.core.health.custom_payment_method_adapter_degraded.resolved": (
        "stripe.events._v2_core_health_custom_payment_method_adapter_degraded_resolved_event",
        "V2CoreHealthCustomPaymentMethodAdapterDegradedResolvedEvent",
    ),
    "v2.core.health.elements_error.firing": (
        "stripe.events._v2_core_health_elements_error_firing_event",
        "V2CoreHealthElementsErrorFiringEvent",
    ),
    "v2.core.health.elements_error.resolved": (
        "stripe.events._v2_core_health_elements_error_resolved_event",
        "V2CoreHealthElementsErrorResolvedEvent",
    ),
    "v2.core.health.event_generation_failure.resolved": (
        "stripe.events._v2_core_health_event_generation_failure_resolved_event",
        "V2CoreHealthEventGenerationFailureResolvedEvent",
    ),
    "v2.core.health.fraud_rate.increased": (
        "stripe.events._v2_core_health_fraud_rate_increased_event",
        "V2CoreHealthFraudRateIncreasedEvent",
    ),
    "v2.core.health.invoice_count_dropped.firing": (
        "stripe.events._v2_core_health_invoice_count_dropped_firing_event",
        "V2CoreHealthInvoiceCountDroppedFiringEvent",
    ),
    "v2.core.health.invoice_count_dropped.resolved": (
        "stripe.events._v2_core_health_invoice_count_dropped_resolved_event",
        "V2CoreHealthInvoiceCountDroppedResolvedEvent",
    ),
    "v2.core.health.issuing_authorization_request_errors.firing": (
        "stripe.events._v2_core_health_issuing_authorization_request_errors_firing_event",
        "V2CoreHealthIssuingAuthorizationRequestErrorsFiringEvent",
    ),
    "v2.core.health.issuing_authorization_request_errors.resolved": (
        "stripe.events._v2_core_health_issuing_authorization_request_errors_resolved_event",
        "V2CoreHealthIssuingAuthorizationRequestErrorsResolvedEvent",
    ),
    "v2.core.health.issuing_authorization_request_timeout.firing": (
        "stripe.events._v2_core_health_issuing_authorization_request_timeout_firing_event",
        "V2CoreHealthIssuingAuthorizationRequestTimeoutFiringEvent",
    ),
    "v2.core.health.issuing_authorization_request_timeout.resolved": (
        "stripe.events._v2_core_health_issuing_authorization_request_timeout_resolved_event",
        "V2CoreHealthIssuingAuthorizationRequestTimeoutResolvedEvent",
    ),
    "v2.core.health.meter_event_summaries_delayed.firing": (
        "stripe.events._v2_core_health_meter_event_summaries_delayed_firing_event",
        "V2CoreHealthMeterEventSummariesDelayedFiringEvent",
    ),
    "v2.core.health.meter_event_summaries_delayed.resolved": (
        "stripe.events._v2_core_health_meter_event_summaries_delayed_resolved_event",
        "V2CoreHealthMeterEventSummariesDelayedResolvedEvent",
    ),
    "v2.core.health.metronome_notification_latency.firing": (
        "stripe.events._v2_core_health_metronome_notification_latency_firing_event",
        "V2CoreHealthMetronomeNotificationLatencyFiringEvent",
    ),
    "v2.core.health.metronome_notification_latency.resolved": (
        "stripe.events._v2_core_health_metronome_notification_latency_resolved_event",
        "V2CoreHealthMetronomeNotificationLatencyResolvedEvent",
    ),
    "v2.core.health.payment_method_error.firing": (
        "stripe.events._v2_core_health_payment_method_error_firing_event",
        "V2CoreHealthPaymentMethodErrorFiringEvent",
    ),
    "v2.core.health.payment_method_error.resolved": (
        "stripe.events._v2_core_health_payment_method_error_resolved_event",
        "V2CoreHealthPaymentMethodErrorResolvedEvent",
    ),
    "v2.core.health.payment_method_maintenance_window.rescheduled": (
        "stripe.events._v2_core_health_payment_method_maintenance_window_rescheduled_event",
        "V2CoreHealthPaymentMethodMaintenanceWindowRescheduledEvent",
    ),
    "v2.core.health.payment_method_maintenance_window.scheduled": (
        "stripe.events._v2_core_health_payment_method_maintenance_window_scheduled_event",
        "V2CoreHealthPaymentMethodMaintenanceWindowScheduledEvent",
    ),
    "v2.core.health.sepa_debit_delayed.firing": (
        "stripe.events._v2_core_health_sepa_debit_delayed_firing_event",
        "V2CoreHealthSepaDebitDelayedFiringEvent",
    ),
    "v2.core.health.sepa_debit_delayed.resolved": (
        "stripe.events._v2_core_health_sepa_debit_delayed_resolved_event",
        "V2CoreHealthSepaDebitDelayedResolvedEvent",
    ),
    "v2.core.health.traffic_volume_drop.firing": (
        "stripe.events._v2_core_health_traffic_volume_drop_firing_event",
        "V2CoreHealthTrafficVolumeDropFiringEvent",
    ),
    "v2.core.health.traffic_volume_drop.resolved": (
        "stripe.events._v2_core_health_traffic_volume_drop_resolved_event",
        "V2CoreHealthTrafficVolumeDropResolvedEvent",
    ),
    "v2.core.health.webhook_latency.firing": (
        "stripe.events._v2_core_health_webhook_latency_firing_event",
        "V2CoreHealthWebhookLatencyFiringEvent",
    ),
    "v2.core.health.webhook_latency.resolved": (
        "stripe.events._v2_core_health_webhook_latency_resolved_event",
        "V2CoreHealthWebhookLatencyResolvedEvent",
    ),
    "v2.core.vault.network_token.activated": (
        "stripe.events._v2_core_vault_network_token_activated_event",
        "V2CoreVaultNetworkTokenActivatedEvent",
    ),
    "v2.core.vault.network_token.authorization_requirements_changed": (
        "stripe.events._v2_core_vault_network_token_authorization_requirements_changed_event",
        "V2CoreVaultNetworkTokenAuthorizationRequirementsChangedEvent",
    ),
    "v2.core.vault.network_token.deactivated": (
        "stripe.events._v2_core_vault_network_token_deactivated_event",
        "V2CoreVaultNetworkTokenDeactivatedEvent",
    ),
    "v2.core.vault.network_token.details_updated": (
        "stripe.events._v2_core_vault_network_token_details_updated_event",
        "V2CoreVaultNetworkTokenDetailsUpdatedEvent",
    ),
    "v2.core.vault.network_token.suspended": (
        "stripe.events._v2_core_vault_network_token_suspended_event",
        "V2CoreVaultNetworkTokenSuspendedEvent",
    ),
    "v2.core.vault.network_token.underlying_card_updated": (
        "stripe.events._v2_core_vault_network_token_underlying_card_updated_event",
        "V2CoreVaultNetworkTokenUnderlyingCardUpdatedEvent",
    ),
    "v2.core.vault.outbound_route.created": (
        "stripe.events._v2_core_vault_outbound_route_created_event",
        "V2CoreVaultOutboundRouteCreatedEvent",
    ),
    "v2.core.vault.outbound_route.deleted": (
        "stripe.events._v2_core_vault_outbound_route_deleted_event",
        "V2CoreVaultOutboundRouteDeletedEvent",
    ),
    "v2.core.vault.outbound_route.updated": (
        "stripe.events._v2_core_vault_outbound_route_updated_event",
        "V2CoreVaultOutboundRouteUpdatedEvent",
    ),
    "v2.data.query_run.created": (
        "stripe.events._v2_data_query_run_created_event",
        "V2DataQueryRunCreatedEvent",
    ),
    "v2.data.query_run.failed": (
        "stripe.events._v2_data_query_run_failed_event",
        "V2DataQueryRunFailedEvent",
    ),
    "v2.data.query_run.succeeded": (
        "stripe.events._v2_data_query_run_succeeded_event",
        "V2DataQueryRunSucceededEvent",
    ),
    "v2.data.query_run.updated": (
        "stripe.events._v2_data_query_run_updated_event",
        "V2DataQueryRunUpdatedEvent",
    ),
    "v2.data.reporting.query_run.created": (
        "stripe.events._v2_data_reporting_query_run_created_event",
        "V2DataReportingQueryRunCreatedEvent",
    ),
    "v2.data.reporting.query_run.failed": (
        "stripe.events._v2_data_reporting_query_run_failed_event",
        "V2DataReportingQueryRunFailedEvent",
    ),
    "v2.data.reporting.query_run.succeeded": (
        "stripe.events._v2_data_reporting_query_run_succeeded_event",
        "V2DataReportingQueryRunSucceededEvent",
    ),
    "v2.data.reporting.query_run.updated": (
        "stripe.events._v2_data_reporting_query_run_updated_event",
        "V2DataReportingQueryRunUpdatedEvent",
    ),
    "v2.data.report_run.created": (
        "stripe.events._v2_data_report_run_created_event",
        "V2DataReportRunCreatedEvent",
    ),
    "v2.data.report_run.failed": (
        "stripe.events._v2_data_report_run_failed_event",
        "V2DataReportRunFailedEvent",
    ),
    "v2.data.report_run.succeeded": (
        "stripe.events._v2_data_report_run_succeeded_event",
        "V2DataReportRunSucceededEvent",
    ),
    "v2.data.report_run.updated": (
        "stripe.events._v2_data_report_run_updated_event",
        "V2DataReportRunUpdatedEvent",
    ),
    "v2.extend.extension_run.failed": (
        "stripe.events._v2_extend_extension_run_failed_event",
        "V2ExtendExtensionRunFailedEvent",
    ),
    "v2.extend.object_definition.created": (
        "stripe.events._v2_extend_object_definition_created_event",
        "V2ExtendObjectDefinitionCreatedEvent",
    ),
    "v2.extend.object_definition_version.created": (
        "stripe.events._v2_extend_object_definition_version_created_event",
        "V2ExtendObjectDefinitionVersionCreatedEvent",
    ),
    "v2.extend.workflow_run.failed": (
        "stripe.events._v2_extend_workflow_run_failed_event",
        "V2ExtendWorkflowRunFailedEvent",
    ),
    "v2.extend.workflow_run.started": (
        "stripe.events._v2_extend_workflow_run_started_event",
        "V2ExtendWorkflowRunStartedEvent",
    ),
    "v2.extend.workflow_run.succeeded": (
        "stripe.events._v2_extend_workflow_run_succeeded_event",
        "V2ExtendWorkflowRunSucceededEvent",
    ),
    "v2.iam.api_key.created": (
        "stripe.events._v2_iam_api_key_created_event",
        "V2IamApiKeyCreatedEvent",
    ),
    "v2.iam.api_key.default_secret_revealed": (
        "stripe.events._v2_iam_api_key_default_secret_revealed_event",
        "V2IamApiKeyDefaultSecretRevealedEvent",
    ),
    "v2.iam.api_key.expired": (
        "stripe.events._v2_iam_api_key_expired_event",
        "V2IamApiKeyExpiredEvent",
    ),
    "v2.iam.api_key.permissions_updated": (
        "stripe.events._v2_iam_api_key_permissions_updated_event",
        "V2IamApiKeyPermissionsUpdatedEvent",
    ),
    "v2.iam.api_key.rotated": (
        "stripe.events._v2_iam_api_key_rotated_event",
        "V2IamApiKeyRotatedEvent",
    ),
    "v2.iam.api_key.updated": (
        "stripe.events._v2_iam_api_key_updated_event",
        "V2IamApiKeyUpdatedEvent",
    ),
    "v2.iam.stripe_access_grant.approved": (
        "stripe.events._v2_iam_stripe_access_grant_approved_event",
        "V2IamStripeAccessGrantApprovedEvent",
    ),
    "v2.iam.stripe_access_grant.canceled": (
        "stripe.events._v2_iam_stripe_access_grant_canceled_event",
        "V2IamStripeAccessGrantCanceledEvent",
    ),
    "v2.iam.stripe_access_grant.denied": (
        "stripe.events._v2_iam_stripe_access_grant_denied_event",
        "V2IamStripeAccessGrantDeniedEvent",
    ),
    "v2.iam.stripe_access_grant.removed": (
        "stripe.events._v2_iam_stripe_access_grant_removed_event",
        "V2IamStripeAccessGrantRemovedEvent",
    ),
    "v2.iam.stripe_access_grant.requested": (
        "stripe.events._v2_iam_stripe_access_grant_requested_event",
        "V2IamStripeAccessGrantRequestedEvent",
    ),
    "v2.iam.stripe_access_grant.updated": (
        "stripe.events._v2_iam_stripe_access_grant_updated_event",
        "V2IamStripeAccessGrantUpdatedEvent",
    ),
    "v2.money_management.adjustment.created": (
        "stripe.events._v2_money_management_adjustment_created_event",
        "V2MoneyManagementAdjustmentCreatedEvent",
    ),
    "v2.money_management.debit_dispute.failed": (
        "stripe.events._v2_money_management_debit_dispute_failed_event",
        "V2MoneyManagementDebitDisputeFailedEvent",
    ),
    "v2.money_management.debit_dispute.submitted": (
        "stripe.events._v2_money_management_debit_dispute_submitted_event",
        "V2MoneyManagementDebitDisputeSubmittedEvent",
    ),
    "v2.money_management.debit_dispute.succeeded": (
        "stripe.events._v2_money_management_debit_dispute_succeeded_event",
        "V2MoneyManagementDebitDisputeSucceededEvent",
    ),
    "v2.money_management.dispute_adjustment.created": (
        "stripe.events._v2_money_management_dispute_adjustment_created_event",
        "V2MoneyManagementDisputeAdjustmentCreatedEvent",
    ),
    "v2.money_management.dispute.created": (
        "stripe.events._v2_money_management_dispute_created_event",
        "V2MoneyManagementDisputeCreatedEvent",
    ),
    "v2.money_management.dispute.lost": (
        "stripe.events._v2_money_management_dispute_lost_event",
        "V2MoneyManagementDisputeLostEvent",
    ),
    "v2.money_management.dispute.updated": (
        "stripe.events._v2_money_management_dispute_updated_event",
        "V2MoneyManagementDisputeUpdatedEvent",
    ),
    "v2.money_management.dispute.won": (
        "stripe.events._v2_money_management_dispute_won_event",
        "V2MoneyManagementDisputeWonEvent",
    ),
    "v2.money_management.earned_credit.succeeded": (
        "stripe.events._v2_money_management_earned_credit_succeeded_event",
        "V2MoneyManagementEarnedCreditSucceededEvent",
    ),
    "v2.money_management.financial_account.created": (
        "stripe.events._v2_money_management_financial_account_created_event",
        "V2MoneyManagementFinancialAccountCreatedEvent",
    ),
    "v2.money_management.financial_account_statement.created": (
        "stripe.events._v2_money_management_financial_account_statement_created_event",
        "V2MoneyManagementFinancialAccountStatementCreatedEvent",
    ),
    "v2.money_management.financial_account_statement.restated": (
        "stripe.events._v2_money_management_financial_account_statement_restated_event",
        "V2MoneyManagementFinancialAccountStatementRestatedEvent",
    ),
    "v2.money_management.financial_account.updated": (
        "stripe.events._v2_money_management_financial_account_updated_event",
        "V2MoneyManagementFinancialAccountUpdatedEvent",
    ),
    "v2.money_management.financial_account.wallet_export.completed": (
        "stripe.events._v2_money_management_financial_account_wallet_export_completed_event",
        "V2MoneyManagementFinancialAccountWalletExportCompletedEvent",
    ),
    "v2.money_management.financial_account.wallet_export.pending": (
        "stripe.events._v2_money_management_financial_account_wallet_export_pending_event",
        "V2MoneyManagementFinancialAccountWalletExportPendingEvent",
    ),
    "v2.money_management.financial_account.wallet_export.ready": (
        "stripe.events._v2_money_management_financial_account_wallet_export_ready_event",
        "V2MoneyManagementFinancialAccountWalletExportReadyEvent",
    ),
    "v2.money_management.financial_address.activated": (
        "stripe.events._v2_money_management_financial_address_activated_event",
        "V2MoneyManagementFinancialAddressActivatedEvent",
    ),
    "v2.money_management.financial_address.failed": (
        "stripe.events._v2_money_management_financial_address_failed_event",
        "V2MoneyManagementFinancialAddressFailedEvent",
    ),
    "v2.money_management.funding_intent.canceled": (
        "stripe.events._v2_money_management_funding_intent_canceled_event",
        "V2MoneyManagementFundingIntentCanceledEvent",
    ),
    "v2.money_management.funding_intent.created": (
        "stripe.events._v2_money_management_funding_intent_created_event",
        "V2MoneyManagementFundingIntentCreatedEvent",
    ),
    "v2.money_management.funding_intent.processing": (
        "stripe.events._v2_money_management_funding_intent_processing_event",
        "V2MoneyManagementFundingIntentProcessingEvent",
    ),
    "v2.money_management.funding_intent.requires_action": (
        "stripe.events._v2_money_management_funding_intent_requires_action_event",
        "V2MoneyManagementFundingIntentRequiresActionEvent",
    ),
    "v2.money_management.funding_intent.requires_confirmation": (
        "stripe.events._v2_money_management_funding_intent_requires_confirmation_event",
        "V2MoneyManagementFundingIntentRequiresConfirmationEvent",
    ),
    "v2.money_management.funding_intent.succeeded": (
        "stripe.events._v2_money_management_funding_intent_succeeded_event",
        "V2MoneyManagementFundingIntentSucceededEvent",
    ),
    "v2.money_management.funding_intent.updated": (
        "stripe.events._v2_money_management_funding_intent_updated_event",
        "V2MoneyManagementFundingIntentUpdatedEvent",
    ),
    "v2.money_management.funding_intent.validating": (
        "stripe.events._v2_money_management_funding_intent_validating_event",
        "V2MoneyManagementFundingIntentValidatingEvent",
    ),
    "v2.money_management.inbound_funding.available": (
        "stripe.events._v2_money_management_inbound_funding_available_event",
        "V2MoneyManagementInboundFundingAvailableEvent",
    ),
    "v2.money_management.inbound_funding.check_failed": (
        "stripe.events._v2_money_management_inbound_funding_check_failed_event",
        "V2MoneyManagementInboundFundingCheckFailedEvent",
    ),
    "v2.money_management.inbound_funding.check_processing": (
        "stripe.events._v2_money_management_inbound_funding_check_processing_event",
        "V2MoneyManagementInboundFundingCheckProcessingEvent",
    ),
    "v2.money_management.inbound_funding.check_queued": (
        "stripe.events._v2_money_management_inbound_funding_check_queued_event",
        "V2MoneyManagementInboundFundingCheckQueuedEvent",
    ),
    "v2.money_management.inbound_funding.check_returned": (
        "stripe.events._v2_money_management_inbound_funding_check_returned_event",
        "V2MoneyManagementInboundFundingCheckReturnedEvent",
    ),
    "v2.money_management.inbound_funding.check_succeeded": (
        "stripe.events._v2_money_management_inbound_funding_check_succeeded_event",
        "V2MoneyManagementInboundFundingCheckSucceededEvent",
    ),
    "v2.money_management.inbound_funding.created": (
        "stripe.events._v2_money_management_inbound_funding_created_event",
        "V2MoneyManagementInboundFundingCreatedEvent",
    ),
    "v2.money_management.inbound_funding.updated": (
        "stripe.events._v2_money_management_inbound_funding_updated_event",
        "V2MoneyManagementInboundFundingUpdatedEvent",
    ),
    "v2.money_management.inbound_transfer.available": (
        "stripe.events._v2_money_management_inbound_transfer_available_event",
        "V2MoneyManagementInboundTransferAvailableEvent",
    ),
    "v2.money_management.inbound_transfer.bank_debit_failed": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_failed_event",
        "V2MoneyManagementInboundTransferBankDebitFailedEvent",
    ),
    "v2.money_management.inbound_transfer.bank_debit_processing": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_processing_event",
        "V2MoneyManagementInboundTransferBankDebitProcessingEvent",
    ),
    "v2.money_management.inbound_transfer.bank_debit_queued": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_queued_event",
        "V2MoneyManagementInboundTransferBankDebitQueuedEvent",
    ),
    "v2.money_management.inbound_transfer.bank_debit_returned": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_returned_event",
        "V2MoneyManagementInboundTransferBankDebitReturnedEvent",
    ),
    "v2.money_management.inbound_transfer.bank_debit_succeeded": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_succeeded_event",
        "V2MoneyManagementInboundTransferBankDebitSucceededEvent",
    ),
    "v2.money_management.inbound_transfer_mandate.activated": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_activated_event",
        "V2MoneyManagementInboundTransferMandateActivatedEvent",
    ),
    "v2.money_management.inbound_transfer_mandate.created": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_created_event",
        "V2MoneyManagementInboundTransferMandateCreatedEvent",
    ),
    "v2.money_management.inbound_transfer_mandate.expired": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_expired_event",
        "V2MoneyManagementInboundTransferMandateExpiredEvent",
    ),
    "v2.money_management.inbound_transfer_mandate.refused": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_refused_event",
        "V2MoneyManagementInboundTransferMandateRefusedEvent",
    ),
    "v2.money_management.inbound_transfer_mandate.revoked": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_revoked_event",
        "V2MoneyManagementInboundTransferMandateRevokedEvent",
    ),
    "v2.money_management.outbound_payment.canceled": (
        "stripe.events._v2_money_management_outbound_payment_canceled_event",
        "V2MoneyManagementOutboundPaymentCanceledEvent",
    ),
    "v2.money_management.outbound_payment.created": (
        "stripe.events._v2_money_management_outbound_payment_created_event",
        "V2MoneyManagementOutboundPaymentCreatedEvent",
    ),
    "v2.money_management.outbound_payment.failed": (
        "stripe.events._v2_money_management_outbound_payment_failed_event",
        "V2MoneyManagementOutboundPaymentFailedEvent",
    ),
    "v2.money_management.outbound_payment.posted": (
        "stripe.events._v2_money_management_outbound_payment_posted_event",
        "V2MoneyManagementOutboundPaymentPostedEvent",
    ),
    "v2.money_management.outbound_payment.returned": (
        "stripe.events._v2_money_management_outbound_payment_returned_event",
        "V2MoneyManagementOutboundPaymentReturnedEvent",
    ),
    "v2.money_management.outbound_payment.under_review": (
        "stripe.events._v2_money_management_outbound_payment_under_review_event",
        "V2MoneyManagementOutboundPaymentUnderReviewEvent",
    ),
    "v2.money_management.outbound_payment.updated": (
        "stripe.events._v2_money_management_outbound_payment_updated_event",
        "V2MoneyManagementOutboundPaymentUpdatedEvent",
    ),
    "v2.money_management.outbound_transfer.canceled": (
        "stripe.events._v2_money_management_outbound_transfer_canceled_event",
        "V2MoneyManagementOutboundTransferCanceledEvent",
    ),
    "v2.money_management.outbound_transfer.created": (
        "stripe.events._v2_money_management_outbound_transfer_created_event",
        "V2MoneyManagementOutboundTransferCreatedEvent",
    ),
    "v2.money_management.outbound_transfer.failed": (
        "stripe.events._v2_money_management_outbound_transfer_failed_event",
        "V2MoneyManagementOutboundTransferFailedEvent",
    ),
    "v2.money_management.outbound_transfer.posted": (
        "stripe.events._v2_money_management_outbound_transfer_posted_event",
        "V2MoneyManagementOutboundTransferPostedEvent",
    ),
    "v2.money_management.outbound_transfer.returned": (
        "stripe.events._v2_money_management_outbound_transfer_returned_event",
        "V2MoneyManagementOutboundTransferReturnedEvent",
    ),
    "v2.money_management.outbound_transfer.under_review": (
        "stripe.events._v2_money_management_outbound_transfer_under_review_event",
        "V2MoneyManagementOutboundTransferUnderReviewEvent",
    ),
    "v2.money_management.outbound_transfer.updated": (
        "stripe.events._v2_money_management_outbound_transfer_updated_event",
        "V2MoneyManagementOutboundTransferUpdatedEvent",
    ),
    "v2.money_management.payout_intent.canceled": (
        "stripe.events._v2_money_management_payout_intent_canceled_event",
        "V2MoneyManagementPayoutIntentCanceledEvent",
    ),
    "v2.money_management.payout_intent.created": (
        "stripe.events._v2_money_management_payout_intent_created_event",
        "V2MoneyManagementPayoutIntentCreatedEvent",
    ),
    "v2.money_management.payout_intent.pending": (
        "stripe.events._v2_money_management_payout_intent_pending_event",
        "V2MoneyManagementPayoutIntentPendingEvent",
    ),
    "v2.money_management.payout_intent.posted": (
        "stripe.events._v2_money_management_payout_intent_posted_event",
        "V2MoneyManagementPayoutIntentPostedEvent",
    ),
    "v2.money_management.payout_intent.processing": (
        "stripe.events._v2_money_management_payout_intent_processing_event",
        "V2MoneyManagementPayoutIntentProcessingEvent",
    ),
    "v2.money_management.payout_intent.requires_action": (
        "stripe.events._v2_money_management_payout_intent_requires_action_event",
        "V2MoneyManagementPayoutIntentRequiresActionEvent",
    ),
    "v2.money_management.payout_intent.updated": (
        "stripe.events._v2_money_management_payout_intent_updated_event",
        "V2MoneyManagementPayoutIntentUpdatedEvent",
    ),
    "v2.money_management.payout_method.created": (
        "stripe.events._v2_money_management_payout_method_created_event",
        "V2MoneyManagementPayoutMethodCreatedEvent",
    ),
    "v2.money_management.payout_method.updated": (
        "stripe.events._v2_money_management_payout_method_updated_event",
        "V2MoneyManagementPayoutMethodUpdatedEvent",
    ),
    "v2.money_management.received_credit.available": (
        "stripe.events._v2_money_management_received_credit_available_event",
        "V2MoneyManagementReceivedCreditAvailableEvent",
    ),
    "v2.money_management.received_credit.failed": (
        "stripe.events._v2_money_management_received_credit_failed_event",
        "V2MoneyManagementReceivedCreditFailedEvent",
    ),
    "v2.money_management.received_credit.returned": (
        "stripe.events._v2_money_management_received_credit_returned_event",
        "V2MoneyManagementReceivedCreditReturnedEvent",
    ),
    "v2.money_management.received_credit.succeeded": (
        "stripe.events._v2_money_management_received_credit_succeeded_event",
        "V2MoneyManagementReceivedCreditSucceededEvent",
    ),
    "v2.money_management.received_debit.canceled": (
        "stripe.events._v2_money_management_received_debit_canceled_event",
        "V2MoneyManagementReceivedDebitCanceledEvent",
    ),
    "v2.money_management.received_debit.created": (
        "stripe.events._v2_money_management_received_debit_created_event",
        "V2MoneyManagementReceivedDebitCreatedEvent",
    ),
    "v2.money_management.received_debit.failed": (
        "stripe.events._v2_money_management_received_debit_failed_event",
        "V2MoneyManagementReceivedDebitFailedEvent",
    ),
    "v2.money_management.received_debit_mandate.canceled": (
        "stripe.events._v2_money_management_received_debit_mandate_canceled_event",
        "V2MoneyManagementReceivedDebitMandateCanceledEvent",
    ),
    "v2.money_management.received_debit_mandate.created": (
        "stripe.events._v2_money_management_received_debit_mandate_created_event",
        "V2MoneyManagementReceivedDebitMandateCreatedEvent",
    ),
    "v2.money_management.received_debit_mandate.expired": (
        "stripe.events._v2_money_management_received_debit_mandate_expired_event",
        "V2MoneyManagementReceivedDebitMandateExpiredEvent",
    ),
    "v2.money_management.received_debit_mandate.pending_cancellation": (
        "stripe.events._v2_money_management_received_debit_mandate_pending_cancellation_event",
        "V2MoneyManagementReceivedDebitMandatePendingCancellationEvent",
    ),
    "v2.money_management.received_debit_mandate.updated": (
        "stripe.events._v2_money_management_received_debit_mandate_updated_event",
        "V2MoneyManagementReceivedDebitMandateUpdatedEvent",
    ),
    "v2.money_management.received_debit.pending": (
        "stripe.events._v2_money_management_received_debit_pending_event",
        "V2MoneyManagementReceivedDebitPendingEvent",
    ),
    "v2.money_management.received_debit.scheduled": (
        "stripe.events._v2_money_management_received_debit_scheduled_event",
        "V2MoneyManagementReceivedDebitScheduledEvent",
    ),
    "v2.money_management.received_debit.succeeded": (
        "stripe.events._v2_money_management_received_debit_succeeded_event",
        "V2MoneyManagementReceivedDebitSucceededEvent",
    ),
    "v2.money_management.received_debit.updated": (
        "stripe.events._v2_money_management_received_debit_updated_event",
        "V2MoneyManagementReceivedDebitUpdatedEvent",
    ),
    "v2.money_management.recipient_verification.created": (
        "stripe.events._v2_money_management_recipient_verification_created_event",
        "V2MoneyManagementRecipientVerificationCreatedEvent",
    ),
    "v2.money_management.recipient_verification.updated": (
        "stripe.events._v2_money_management_recipient_verification_updated_event",
        "V2MoneyManagementRecipientVerificationUpdatedEvent",
    ),
    "v2.money_management.reward_program.reward_earned": (
        "stripe.events._v2_money_management_reward_program_reward_earned_event",
        "V2MoneyManagementRewardProgramRewardEarnedEvent",
    ),
    "v2.money_management.reward_program.reward_reversed": (
        "stripe.events._v2_money_management_reward_program_reward_reversed_event",
        "V2MoneyManagementRewardProgramRewardReversedEvent",
    ),
    "v2.money_management.spending_mandate.canceled": (
        "stripe.events._v2_money_management_spending_mandate_canceled_event",
        "V2MoneyManagementSpendingMandateCanceledEvent",
    ),
    "v2.money_management.spending_mandate.created": (
        "stripe.events._v2_money_management_spending_mandate_created_event",
        "V2MoneyManagementSpendingMandateCreatedEvent",
    ),
    "v2.money_management.spending_mandate.expired": (
        "stripe.events._v2_money_management_spending_mandate_expired_event",
        "V2MoneyManagementSpendingMandateExpiredEvent",
    ),
    "v2.money_management.spending_mandate.pending_cancellation": (
        "stripe.events._v2_money_management_spending_mandate_pending_cancellation_event",
        "V2MoneyManagementSpendingMandatePendingCancellationEvent",
    ),
    "v2.money_management.spending_mandate.updated": (
        "stripe.events._v2_money_management_spending_mandate_updated_event",
        "V2MoneyManagementSpendingMandateUpdatedEvent",
    ),
    "v2.money_management.transaction.created": (
        "stripe.events._v2_money_management_transaction_created_event",
        "V2MoneyManagementTransactionCreatedEvent",
    ),
    "v2.money_management.transaction.updated": (
        "stripe.events._v2_money_management_transaction_updated_event",
        "V2MoneyManagementTransactionUpdatedEvent",
    ),
    "v2.orchestrated_commerce.agreement.confirmed": (
        "stripe.events._v2_orchestrated_commerce_agreement_confirmed_event",
        "V2OrchestratedCommerceAgreementConfirmedEvent",
    ),
    "v2.orchestrated_commerce.agreement.created": (
        "stripe.events._v2_orchestrated_commerce_agreement_created_event",
        "V2OrchestratedCommerceAgreementCreatedEvent",
    ),
    "v2.orchestrated_commerce.agreement.partially_confirmed": (
        "stripe.events._v2_orchestrated_commerce_agreement_partially_confirmed_event",
        "V2OrchestratedCommerceAgreementPartiallyConfirmedEvent",
    ),
    "v2.orchestrated_commerce.agreement.terminated": (
        "stripe.events._v2_orchestrated_commerce_agreement_terminated_event",
        "V2OrchestratedCommerceAgreementTerminatedEvent",
    ),
    "v2.payments.off_session_payment.attempt_failed": (
        "stripe.events._v2_payments_off_session_payment_attempt_failed_event",
        "V2PaymentsOffSessionPaymentAttemptFailedEvent",
    ),
    "v2.payments.off_session_payment.attempt_started": (
        "stripe.events._v2_payments_off_session_payment_attempt_started_event",
        "V2PaymentsOffSessionPaymentAttemptStartedEvent",
    ),
    "v2.payments.off_session_payment.canceled": (
        "stripe.events._v2_payments_off_session_payment_canceled_event",
        "V2PaymentsOffSessionPaymentCanceledEvent",
    ),
    "v2.payments.off_session_payment.created": (
        "stripe.events._v2_payments_off_session_payment_created_event",
        "V2PaymentsOffSessionPaymentCreatedEvent",
    ),
    "v2.payments.off_session_payment.failed": (
        "stripe.events._v2_payments_off_session_payment_failed_event",
        "V2PaymentsOffSessionPaymentFailedEvent",
    ),
    "v2.payments.off_session_payment.paused": (
        "stripe.events._v2_payments_off_session_payment_paused_event",
        "V2PaymentsOffSessionPaymentPausedEvent",
    ),
    "v2.payments.off_session_payment.resumed": (
        "stripe.events._v2_payments_off_session_payment_resumed_event",
        "V2PaymentsOffSessionPaymentResumedEvent",
    ),
    "v2.payments.off_session_payment.succeeded": (
        "stripe.events._v2_payments_off_session_payment_succeeded_event",
        "V2PaymentsOffSessionPaymentSucceededEvent",
    ),
    "v2.payments.settlement_allocation_intent.canceled": (
        "stripe.events._v2_payments_settlement_allocation_intent_canceled_event",
        "V2PaymentsSettlementAllocationIntentCanceledEvent",
    ),
    "v2.payments.settlement_allocation_intent.created": (
        "stripe.events._v2_payments_settlement_allocation_intent_created_event",
        "V2PaymentsSettlementAllocationIntentCreatedEvent",
    ),
    "v2.payments.settlement_allocation_intent.errored": (
        "stripe.events._v2_payments_settlement_allocation_intent_errored_event",
        "V2PaymentsSettlementAllocationIntentErroredEvent",
    ),
    "v2.payments.settlement_allocation_intent.funds_not_received": (
        "stripe.events._v2_payments_settlement_allocation_intent_funds_not_received_event",
        "V2PaymentsSettlementAllocationIntentFundsNotReceivedEvent",
    ),
    "v2.payments.settlement_allocation_intent.matched": (
        "stripe.events._v2_payments_settlement_allocation_intent_matched_event",
        "V2PaymentsSettlementAllocationIntentMatchedEvent",
    ),
    "v2.payments.settlement_allocation_intent.not_found": (
        "stripe.events._v2_payments_settlement_allocation_intent_not_found_event",
        "V2PaymentsSettlementAllocationIntentNotFoundEvent",
    ),
    "v2.payments.settlement_allocation_intent.settled": (
        "stripe.events._v2_payments_settlement_allocation_intent_settled_event",
        "V2PaymentsSettlementAllocationIntentSettledEvent",
    ),
    "v2.payments.settlement_allocation_intent_split.canceled": (
        "stripe.events._v2_payments_settlement_allocation_intent_split_canceled_event",
        "V2PaymentsSettlementAllocationIntentSplitCanceledEvent",
    ),
    "v2.payments.settlement_allocation_intent_split.created": (
        "stripe.events._v2_payments_settlement_allocation_intent_split_created_event",
        "V2PaymentsSettlementAllocationIntentSplitCreatedEvent",
    ),
    "v2.payments.settlement_allocation_intent_split.settled": (
        "stripe.events._v2_payments_settlement_allocation_intent_split_settled_event",
        "V2PaymentsSettlementAllocationIntentSplitSettledEvent",
    ),
    "v2.payments.settlement_allocation_intent.submitted": (
        "stripe.events._v2_payments_settlement_allocation_intent_submitted_event",
        "V2PaymentsSettlementAllocationIntentSubmittedEvent",
    ),
    "v2.reporting.report_run.created": (
        "stripe.events._v2_reporting_report_run_created_event",
        "V2ReportingReportRunCreatedEvent",
    ),
    "v2.reporting.report_run.failed": (
        "stripe.events._v2_reporting_report_run_failed_event",
        "V2ReportingReportRunFailedEvent",
    ),
    "v2.reporting.report_run.succeeded": (
        "stripe.events._v2_reporting_report_run_succeeded_event",
        "V2ReportingReportRunSucceededEvent",
    ),
    "v2.reporting.report_run.updated": (
        "stripe.events._v2_reporting_report_run_updated_event",
        "V2ReportingReportRunUpdatedEvent",
    ),
    "v2.risk.evaluation_outcome.delinquency_ready": (
        "stripe.events._v2_risk_evaluation_outcome_delinquency_ready_event",
        "V2RiskEvaluationOutcomeDelinquencyReadyEvent",
    ),
    "v2.signals.account_evaluation.complete": (
        "stripe.events._v2_signals_account_evaluation_complete_event",
        "V2SignalsAccountEvaluationCompleteEvent",
    ),
    "v2.signals.account_signal.customer_risk_ready": (
        "stripe.events._v2_signals_account_signal_customer_risk_ready_event",
        "V2SignalsAccountSignalCustomerRiskReadyEvent",
    ),
    "v2.signals.account_signal.fraudulent_merchant_ready": (
        "stripe.events._v2_signals_account_signal_fraudulent_merchant_ready_event",
        "V2SignalsAccountSignalFraudulentMerchantReadyEvent",
    ),
    "v2.signals.account_signal.fraudulent_website_ready": (
        "stripe.events._v2_signals_account_signal_fraudulent_website_ready_event",
        "V2SignalsAccountSignalFraudulentWebsiteReadyEvent",
    ),
    "v2.signals.account_signal.merchant_delinquency_ready": (
        "stripe.events._v2_signals_account_signal_merchant_delinquency_ready_event",
        "V2SignalsAccountSignalMerchantDelinquencyReadyEvent",
    ),
    "v2.signals.account_signal.payment_delinquency_exposure_ready": (
        "stripe.events._v2_signals_account_signal_payment_delinquency_exposure_ready_event",
        "V2SignalsAccountSignalPaymentDelinquencyExposureReadyEvent",
    ),
    "v2.signals.payment_retry_evaluation.canceled": (
        "stripe.events._v2_signals_payment_retry_evaluation_canceled_event",
        "V2SignalsPaymentRetryEvaluationCanceledEvent",
    ),
    "v2.signals.payment_retry_evaluation.completed": (
        "stripe.events._v2_signals_payment_retry_evaluation_completed_event",
        "V2SignalsPaymentRetryEvaluationCompletedEvent",
    ),
    "v2.signals.payment_retry_evaluation.created": (
        "stripe.events._v2_signals_payment_retry_evaluation_created_event",
        "V2SignalsPaymentRetryEvaluationCreatedEvent",
    ),
    "v2.signals.payment_retry_evaluation.expired": (
        "stripe.events._v2_signals_payment_retry_evaluation_expired_event",
        "V2SignalsPaymentRetryEvaluationExpiredEvent",
    ),
    "v2.signals.payment_retry_evaluations.retry_recommended": (
        "stripe.events._v2_signals_payment_retry_evaluations_retry_recommended_event",
        "V2SignalsPaymentRetryEvaluationsRetryRecommendedEvent",
    ),
    "v2.signals.payment_retry_evaluation.updated": (
        "stripe.events._v2_signals_payment_retry_evaluation_updated_event",
        "V2SignalsPaymentRetryEvaluationUpdatedEvent",
    ),
}


def get_v2_event_class(type_: str):
    if type_ not in _V2_EVENT_CLASS_LOOKUP:
        return StripeObject

    import_path, class_name = _V2_EVENT_CLASS_LOOKUP[type_]
    return getattr(
        import_module(import_path),
        class_name,
    )


_V2_EVENT_NOTIFICATION_CLASS_LOOKUP = {
    "v1.account.application.authorized": (
        "stripe.events._v1_account_application_authorized_event",
        "V1AccountApplicationAuthorizedEventNotification",
    ),
    "v1.account.application.deauthorized": (
        "stripe.events._v1_account_application_deauthorized_event",
        "V1AccountApplicationDeauthorizedEventNotification",
    ),
    "v1.account.business_type_changed": (
        "stripe.events._v1_account_business_type_changed_event",
        "V1AccountBusinessTypeChangedEventNotification",
    ),
    "v1.account.details_submitted": (
        "stripe.events._v1_account_details_submitted_event",
        "V1AccountDetailsSubmittedEventNotification",
    ),
    "v1.account.external_account.created": (
        "stripe.events._v1_account_external_account_created_event",
        "V1AccountExternalAccountCreatedEventNotification",
    ),
    "v1.account.external_account.default_for_currency_changed": (
        "stripe.events._v1_account_external_account_default_for_currency_changed_event",
        "V1AccountExternalAccountDefaultForCurrencyChangedEventNotification",
    ),
    "v1.account.external_account.deleted": (
        "stripe.events._v1_account_external_account_deleted_event",
        "V1AccountExternalAccountDeletedEventNotification",
    ),
    "v1.account.external_account.errored": (
        "stripe.events._v1_account_external_account_errored_event",
        "V1AccountExternalAccountErroredEventNotification",
    ),
    "v1.account.external_account.payout_method_added": (
        "stripe.events._v1_account_external_account_payout_method_added_event",
        "V1AccountExternalAccountPayoutMethodAddedEventNotification",
    ),
    "v1.account.external_account.payout_method_removed": (
        "stripe.events._v1_account_external_account_payout_method_removed_event",
        "V1AccountExternalAccountPayoutMethodRemovedEventNotification",
    ),
    "v1.account.external_account.tokenized_account_number_deactivated": (
        "stripe.events._v1_account_external_account_tokenized_account_number_deactivated_event",
        "V1AccountExternalAccountTokenizedAccountNumberDeactivatedEventNotification",
    ),
    "v1.account.external_account.updated": (
        "stripe.events._v1_account_external_account_updated_event",
        "V1AccountExternalAccountUpdatedEventNotification",
    ),
    "v1.account.external_account.verification_failed": (
        "stripe.events._v1_account_external_account_verification_failed_event",
        "V1AccountExternalAccountVerificationFailedEventNotification",
    ),
    "v1.account.requirements_changed": (
        "stripe.events._v1_account_requirements_changed_event",
        "V1AccountRequirementsChangedEventNotification",
    ),
    "v1.account_signals[delinquency].created": (
        "stripe.events._v1_account_signals_including_delinquency_created_event",
        "V1AccountSignalsIncludingDelinquencyCreatedEventNotification",
    ),
    "v1.account.tos_acceptance_changed": (
        "stripe.events._v1_account_tos_acceptance_changed_event",
        "V1AccountTosAcceptanceChangedEventNotification",
    ),
    "v1.account.updated": (
        "stripe.events._v1_account_updated_event",
        "V1AccountUpdatedEventNotification",
    ),
    "v1.application_fee.created": (
        "stripe.events._v1_application_fee_created_event",
        "V1ApplicationFeeCreatedEventNotification",
    ),
    "v1.application_fee.refunded": (
        "stripe.events._v1_application_fee_refunded_event",
        "V1ApplicationFeeRefundedEventNotification",
    ),
    "v1.application_fee.refund.updated": (
        "stripe.events._v1_application_fee_refund_updated_event",
        "V1ApplicationFeeRefundUpdatedEventNotification",
    ),
    "v1.balance.available": (
        "stripe.events._v1_balance_available_event",
        "V1BalanceAvailableEventNotification",
    ),
    "v1.balance_settings.updated": (
        "stripe.events._v1_balance_settings_updated_event",
        "V1BalanceSettingsUpdatedEventNotification",
    ),
    "v1.billing.alert.triggered": (
        "stripe.events._v1_billing_alert_triggered_event",
        "V1BillingAlertTriggeredEventNotification",
    ),
    "v1.billing.credit_balance_transaction.created": (
        "stripe.events._v1_billing_credit_balance_transaction_created_event",
        "V1BillingCreditBalanceTransactionCreatedEventNotification",
    ),
    "v1.billing.credit_grant.created": (
        "stripe.events._v1_billing_credit_grant_created_event",
        "V1BillingCreditGrantCreatedEventNotification",
    ),
    "v1.billing.credit_grant.expires_at_changed": (
        "stripe.events._v1_billing_credit_grant_expires_at_changed_event",
        "V1BillingCreditGrantExpiresAtChangedEventNotification",
    ),
    "v1.billing.credit_grant.updated": (
        "stripe.events._v1_billing_credit_grant_updated_event",
        "V1BillingCreditGrantUpdatedEventNotification",
    ),
    "v1.billing.credit_grant.voided": (
        "stripe.events._v1_billing_credit_grant_voided_event",
        "V1BillingCreditGrantVoidedEventNotification",
    ),
    "v1.billing.meter.created": (
        "stripe.events._v1_billing_meter_created_event",
        "V1BillingMeterCreatedEventNotification",
    ),
    "v1.billing.meter.deactivated": (
        "stripe.events._v1_billing_meter_deactivated_event",
        "V1BillingMeterDeactivatedEventNotification",
    ),
    "v1.billing.meter.error_report_triggered": (
        "stripe.events._v1_billing_meter_error_report_triggered_event",
        "V1BillingMeterErrorReportTriggeredEventNotification",
    ),
    "v1.billing.meter.no_meter_found": (
        "stripe.events._v1_billing_meter_no_meter_found_event",
        "V1BillingMeterNoMeterFoundEventNotification",
    ),
    "v1.billing.meter.reactivated": (
        "stripe.events._v1_billing_meter_reactivated_event",
        "V1BillingMeterReactivatedEventNotification",
    ),
    "v1.billing.meter.updated": (
        "stripe.events._v1_billing_meter_updated_event",
        "V1BillingMeterUpdatedEventNotification",
    ),
    "v1.billing_portal.configuration.created": (
        "stripe.events._v1_billing_portal_configuration_created_event",
        "V1BillingPortalConfigurationCreatedEventNotification",
    ),
    "v1.billing_portal.configuration.deactivated": (
        "stripe.events._v1_billing_portal_configuration_deactivated_event",
        "V1BillingPortalConfigurationDeactivatedEventNotification",
    ),
    "v1.billing_portal.configuration.features_changed": (
        "stripe.events._v1_billing_portal_configuration_features_changed_event",
        "V1BillingPortalConfigurationFeaturesChangedEventNotification",
    ),
    "v1.billing_portal.configuration.reactivated": (
        "stripe.events._v1_billing_portal_configuration_reactivated_event",
        "V1BillingPortalConfigurationReactivatedEventNotification",
    ),
    "v1.billing_portal.configuration.updated": (
        "stripe.events._v1_billing_portal_configuration_updated_event",
        "V1BillingPortalConfigurationUpdatedEventNotification",
    ),
    "v1.billing_portal.session.created": (
        "stripe.events._v1_billing_portal_session_created_event",
        "V1BillingPortalSessionCreatedEventNotification",
    ),
    "v1.capability.active": (
        "stripe.events._v1_capability_active_event",
        "V1CapabilityActiveEventNotification",
    ),
    "v1.capability.inactive": (
        "stripe.events._v1_capability_inactive_event",
        "V1CapabilityInactiveEventNotification",
    ),
    "v1.capability.requirements_changed": (
        "stripe.events._v1_capability_requirements_changed_event",
        "V1CapabilityRequirementsChangedEventNotification",
    ),
    "v1.capability.unrequested": (
        "stripe.events._v1_capability_unrequested_event",
        "V1CapabilityUnrequestedEventNotification",
    ),
    "v1.capability.updated": (
        "stripe.events._v1_capability_updated_event",
        "V1CapabilityUpdatedEventNotification",
    ),
    "v1.cash_balance.funds_available": (
        "stripe.events._v1_cash_balance_funds_available_event",
        "V1CashBalanceFundsAvailableEventNotification",
    ),
    "v1.charge.balance_transaction_created": (
        "stripe.events._v1_charge_balance_transaction_created_event",
        "V1ChargeBalanceTransactionCreatedEventNotification",
    ),
    "v1.charge.captured": (
        "stripe.events._v1_charge_captured_event",
        "V1ChargeCapturedEventNotification",
    ),
    "v1.charge.dispute.appeal_needs_response": (
        "stripe.events._v1_charge_dispute_appeal_needs_response_event",
        "V1ChargeDisputeAppealNeedsResponseEventNotification",
    ),
    "v1.charge.dispute.appeal_under_review": (
        "stripe.events._v1_charge_dispute_appeal_under_review_event",
        "V1ChargeDisputeAppealUnderReviewEventNotification",
    ),
    "v1.charge.dispute.closed": (
        "stripe.events._v1_charge_dispute_closed_event",
        "V1ChargeDisputeClosedEventNotification",
    ),
    "v1.charge.dispute.created": (
        "stripe.events._v1_charge_dispute_created_event",
        "V1ChargeDisputeCreatedEventNotification",
    ),
    "v1.charge.disputed": (
        "stripe.events._v1_charge_disputed_event",
        "V1ChargeDisputedEventNotification",
    ),
    "v1.charge.dispute.enhanced_eligibility_changed": (
        "stripe.events._v1_charge_dispute_enhanced_eligibility_changed_event",
        "V1ChargeDisputeEnhancedEligibilityChangedEventNotification",
    ),
    "v1.charge.dispute.evidence_due_by_changed": (
        "stripe.events._v1_charge_dispute_evidence_due_by_changed_event",
        "V1ChargeDisputeEvidenceDueByChangedEventNotification",
    ),
    "v1.charge.dispute.funds_reinstated": (
        "stripe.events._v1_charge_dispute_funds_reinstated_event",
        "V1ChargeDisputeFundsReinstatedEventNotification",
    ),
    "v1.charge.dispute.funds_withdrawn": (
        "stripe.events._v1_charge_dispute_funds_withdrawn_event",
        "V1ChargeDisputeFundsWithdrawnEventNotification",
    ),
    "v1.charge.dispute.lost": (
        "stripe.events._v1_charge_dispute_lost_event",
        "V1ChargeDisputeLostEventNotification",
    ),
    "v1.charge.dispute.needs_response": (
        "stripe.events._v1_charge_dispute_needs_response_event",
        "V1ChargeDisputeNeedsResponseEventNotification",
    ),
    "v1.charge.dispute.prevented": (
        "stripe.events._v1_charge_dispute_prevented_event",
        "V1ChargeDisputePreventedEventNotification",
    ),
    "v1.charge.dispute.smart_disputes_available": (
        "stripe.events._v1_charge_dispute_smart_disputes_available_event",
        "V1ChargeDisputeSmartDisputesAvailableEventNotification",
    ),
    "v1.charge.dispute.smart_disputes_requires_evidence": (
        "stripe.events._v1_charge_dispute_smart_disputes_requires_evidence_event",
        "V1ChargeDisputeSmartDisputesRequiresEvidenceEventNotification",
    ),
    "v1.charge.dispute.smart_disputes_unavailable": (
        "stripe.events._v1_charge_dispute_smart_disputes_unavailable_event",
        "V1ChargeDisputeSmartDisputesUnavailableEventNotification",
    ),
    "v1.charge.dispute.under_review": (
        "stripe.events._v1_charge_dispute_under_review_event",
        "V1ChargeDisputeUnderReviewEventNotification",
    ),
    "v1.charge.dispute.updated": (
        "stripe.events._v1_charge_dispute_updated_event",
        "V1ChargeDisputeUpdatedEventNotification",
    ),
    "v1.charge.dispute.warning_closed": (
        "stripe.events._v1_charge_dispute_warning_closed_event",
        "V1ChargeDisputeWarningClosedEventNotification",
    ),
    "v1.charge.dispute.warning_needs_response": (
        "stripe.events._v1_charge_dispute_warning_needs_response_event",
        "V1ChargeDisputeWarningNeedsResponseEventNotification",
    ),
    "v1.charge.dispute.warning_under_review": (
        "stripe.events._v1_charge_dispute_warning_under_review_event",
        "V1ChargeDisputeWarningUnderReviewEventNotification",
    ),
    "v1.charge.dispute.won": (
        "stripe.events._v1_charge_dispute_won_event",
        "V1ChargeDisputeWonEventNotification",
    ),
    "v1.charge.expired": (
        "stripe.events._v1_charge_expired_event",
        "V1ChargeExpiredEventNotification",
    ),
    "v1.charge.failed": (
        "stripe.events._v1_charge_failed_event",
        "V1ChargeFailedEventNotification",
    ),
    "v1.charge.fraud_details_updated": (
        "stripe.events._v1_charge_fraud_details_updated_event",
        "V1ChargeFraudDetailsUpdatedEventNotification",
    ),
    "v1.charge.pending": (
        "stripe.events._v1_charge_pending_event",
        "V1ChargePendingEventNotification",
    ),
    "v1.charge.reauthorization_failed": (
        "stripe.events._v1_charge_reauthorization_failed_event",
        "V1ChargeReauthorizationFailedEventNotification",
    ),
    "v1.charge.reauthorization_succeeded": (
        "stripe.events._v1_charge_reauthorization_succeeded_event",
        "V1ChargeReauthorizationSucceededEventNotification",
    ),
    "v1.charge.refunded": (
        "stripe.events._v1_charge_refunded_event",
        "V1ChargeRefundedEventNotification",
    ),
    "v1.charge.refund.updated": (
        "stripe.events._v1_charge_refund_updated_event",
        "V1ChargeRefundUpdatedEventNotification",
    ),
    "v1.charge.succeeded": (
        "stripe.events._v1_charge_succeeded_event",
        "V1ChargeSucceededEventNotification",
    ),
    "v1.charge.updated": (
        "stripe.events._v1_charge_updated_event",
        "V1ChargeUpdatedEventNotification",
    ),
    "v1.checkout.session.async_payment_failed": (
        "stripe.events._v1_checkout_session_async_payment_failed_event",
        "V1CheckoutSessionAsyncPaymentFailedEventNotification",
    ),
    "v1.checkout.session.async_payment_succeeded": (
        "stripe.events._v1_checkout_session_async_payment_succeeded_event",
        "V1CheckoutSessionAsyncPaymentSucceededEventNotification",
    ),
    "v1.checkout.session.completed": (
        "stripe.events._v1_checkout_session_completed_event",
        "V1CheckoutSessionCompletedEventNotification",
    ),
    "v1.checkout.session.created": (
        "stripe.events._v1_checkout_session_created_event",
        "V1CheckoutSessionCreatedEventNotification",
    ),
    "v1.checkout.session.expired": (
        "stripe.events._v1_checkout_session_expired_event",
        "V1CheckoutSessionExpiredEventNotification",
    ),
    "v1.climate.order.canceled": (
        "stripe.events._v1_climate_order_canceled_event",
        "V1ClimateOrderCanceledEventNotification",
    ),
    "v1.climate.order.created": (
        "stripe.events._v1_climate_order_created_event",
        "V1ClimateOrderCreatedEventNotification",
    ),
    "v1.climate.order.delayed": (
        "stripe.events._v1_climate_order_delayed_event",
        "V1ClimateOrderDelayedEventNotification",
    ),
    "v1.climate.order.delivered": (
        "stripe.events._v1_climate_order_delivered_event",
        "V1ClimateOrderDeliveredEventNotification",
    ),
    "v1.climate.order.product_substituted": (
        "stripe.events._v1_climate_order_product_substituted_event",
        "V1ClimateOrderProductSubstitutedEventNotification",
    ),
    "v1.climate.product.created": (
        "stripe.events._v1_climate_product_created_event",
        "V1ClimateProductCreatedEventNotification",
    ),
    "v1.climate.product.pricing_updated": (
        "stripe.events._v1_climate_product_pricing_updated_event",
        "V1ClimateProductPricingUpdatedEventNotification",
    ),
    "v1.coupon.created": (
        "stripe.events._v1_coupon_created_event",
        "V1CouponCreatedEventNotification",
    ),
    "v1.coupon.deleted": (
        "stripe.events._v1_coupon_deleted_event",
        "V1CouponDeletedEventNotification",
    ),
    "v1.coupon.updated": (
        "stripe.events._v1_coupon_updated_event",
        "V1CouponUpdatedEventNotification",
    ),
    "v1.credit_note.created": (
        "stripe.events._v1_credit_note_created_event",
        "V1CreditNoteCreatedEventNotification",
    ),
    "v1.credit_note.updated": (
        "stripe.events._v1_credit_note_updated_event",
        "V1CreditNoteUpdatedEventNotification",
    ),
    "v1.credit_note.voided": (
        "stripe.events._v1_credit_note_voided_event",
        "V1CreditNoteVoidedEventNotification",
    ),
    "v1.customer.address_changed": (
        "stripe.events._v1_customer_address_changed_event",
        "V1CustomerAddressChangedEventNotification",
    ),
    "v1.customer_cash_balance_transaction.created": (
        "stripe.events._v1_customer_cash_balance_transaction_created_event",
        "V1CustomerCashBalanceTransactionCreatedEventNotification",
    ),
    "v1.customer.created": (
        "stripe.events._v1_customer_created_event",
        "V1CustomerCreatedEventNotification",
    ),
    "v1.customer.default_source_changed": (
        "stripe.events._v1_customer_default_source_changed_event",
        "V1CustomerDefaultSourceChangedEventNotification",
    ),
    "v1.customer.deleted": (
        "stripe.events._v1_customer_deleted_event",
        "V1CustomerDeletedEventNotification",
    ),
    "v1.customer.delinquent": (
        "stripe.events._v1_customer_delinquent_event",
        "V1CustomerDelinquentEventNotification",
    ),
    "v1.customer.discount.source_changed": (
        "stripe.events._v1_customer_discount_source_changed_event",
        "V1CustomerDiscountSourceChangedEventNotification",
    ),
    "v1.customer.invoice_settings_changed": (
        "stripe.events._v1_customer_invoice_settings_changed_event",
        "V1CustomerInvoiceSettingsChangedEventNotification",
    ),
    "v1.customer.no_longer_delinquent": (
        "stripe.events._v1_customer_no_longer_delinquent_event",
        "V1CustomerNoLongerDelinquentEventNotification",
    ),
    "v1.customer.no_longer_tax_exempt": (
        "stripe.events._v1_customer_no_longer_tax_exempt_event",
        "V1CustomerNoLongerTaxExemptEventNotification",
    ),
    "v1.customer.source.errored": (
        "stripe.events._v1_customer_source_errored_event",
        "V1CustomerSourceErroredEventNotification",
    ),
    "v1.customer.source.expiration_changed": (
        "stripe.events._v1_customer_source_expiration_changed_event",
        "V1CustomerSourceExpirationChangedEventNotification",
    ),
    "v1.customer.source.tokenized_account_number_deactivated": (
        "stripe.events._v1_customer_source_tokenized_account_number_deactivated_event",
        "V1CustomerSourceTokenizedAccountNumberDeactivatedEventNotification",
    ),
    "v1.customer.source.validated": (
        "stripe.events._v1_customer_source_validated_event",
        "V1CustomerSourceValidatedEventNotification",
    ),
    "v1.customer.source.verification_failed": (
        "stripe.events._v1_customer_source_verification_failed_event",
        "V1CustomerSourceVerificationFailedEventNotification",
    ),
    "v1.customer.source.verified": (
        "stripe.events._v1_customer_source_verified_event",
        "V1CustomerSourceVerifiedEventNotification",
    ),
    "v1.customer.subscription.active": (
        "stripe.events._v1_customer_subscription_active_event",
        "V1CustomerSubscriptionActiveEventNotification",
    ),
    "v1.customer.subscription.cancel_at_changed": (
        "stripe.events._v1_customer_subscription_cancel_at_changed_event",
        "V1CustomerSubscriptionCancelAtChangedEventNotification",
    ),
    "v1.customer.subscription.created": (
        "stripe.events._v1_customer_subscription_created_event",
        "V1CustomerSubscriptionCreatedEventNotification",
    ),
    "v1.customer.subscription.default_payment_method_changed": (
        "stripe.events._v1_customer_subscription_default_payment_method_changed_event",
        "V1CustomerSubscriptionDefaultPaymentMethodChangedEventNotification",
    ),
    "v1.customer.subscription.deleted": (
        "stripe.events._v1_customer_subscription_deleted_event",
        "V1CustomerSubscriptionDeletedEventNotification",
    ),
    "v1.customer.subscription.incomplete": (
        "stripe.events._v1_customer_subscription_incomplete_event",
        "V1CustomerSubscriptionIncompleteEventNotification",
    ),
    "v1.customer.subscription.incomplete_expired": (
        "stripe.events._v1_customer_subscription_incomplete_expired_event",
        "V1CustomerSubscriptionIncompleteExpiredEventNotification",
    ),
    "v1.customer.subscription.item_added": (
        "stripe.events._v1_customer_subscription_item_added_event",
        "V1CustomerSubscriptionItemAddedEventNotification",
    ),
    "v1.customer.subscription.item_price_changed": (
        "stripe.events._v1_customer_subscription_item_price_changed_event",
        "V1CustomerSubscriptionItemPriceChangedEventNotification",
    ),
    "v1.customer.subscription.item_quantity_changed": (
        "stripe.events._v1_customer_subscription_item_quantity_changed_event",
        "V1CustomerSubscriptionItemQuantityChangedEventNotification",
    ),
    "v1.customer.subscription.item_removed": (
        "stripe.events._v1_customer_subscription_item_removed_event",
        "V1CustomerSubscriptionItemRemovedEventNotification",
    ),
    "v1.customer.subscription.item_tax_rates_changed": (
        "stripe.events._v1_customer_subscription_item_tax_rates_changed_event",
        "V1CustomerSubscriptionItemTaxRatesChangedEventNotification",
    ),
    "v1.customer.subscription.past_due": (
        "stripe.events._v1_customer_subscription_past_due_event",
        "V1CustomerSubscriptionPastDueEventNotification",
    ),
    "v1.customer.subscription.paused": (
        "stripe.events._v1_customer_subscription_paused_event",
        "V1CustomerSubscriptionPausedEventNotification",
    ),
    "v1.customer.subscription.pending_update_applied": (
        "stripe.events._v1_customer_subscription_pending_update_applied_event",
        "V1CustomerSubscriptionPendingUpdateAppliedEventNotification",
    ),
    "v1.customer.subscription.pending_update_expired": (
        "stripe.events._v1_customer_subscription_pending_update_expired_event",
        "V1CustomerSubscriptionPendingUpdateExpiredEventNotification",
    ),
    "v1.customer.subscription.resumed": (
        "stripe.events._v1_customer_subscription_resumed_event",
        "V1CustomerSubscriptionResumedEventNotification",
    ),
    "v1.customer.subscription.trial_end_changed": (
        "stripe.events._v1_customer_subscription_trial_end_changed_event",
        "V1CustomerSubscriptionTrialEndChangedEventNotification",
    ),
    "v1.customer.subscription.trialing": (
        "stripe.events._v1_customer_subscription_trialing_event",
        "V1CustomerSubscriptionTrialingEventNotification",
    ),
    "v1.customer.subscription.trial_will_end": (
        "stripe.events._v1_customer_subscription_trial_will_end_event",
        "V1CustomerSubscriptionTrialWillEndEventNotification",
    ),
    "v1.customer.subscription.unpaid": (
        "stripe.events._v1_customer_subscription_unpaid_event",
        "V1CustomerSubscriptionUnpaidEventNotification",
    ),
    "v1.customer.subscription.updated": (
        "stripe.events._v1_customer_subscription_updated_event",
        "V1CustomerSubscriptionUpdatedEventNotification",
    ),
    "v1.customer.tax_exempt": (
        "stripe.events._v1_customer_tax_exempt_event",
        "V1CustomerTaxExemptEventNotification",
    ),
    "v1.customer.tax_exempt_reverse": (
        "stripe.events._v1_customer_tax_exempt_reverse_event",
        "V1CustomerTaxExemptReverseEventNotification",
    ),
    "v1.customer.tax_id.created": (
        "stripe.events._v1_customer_tax_id_created_event",
        "V1CustomerTaxIdCreatedEventNotification",
    ),
    "v1.customer.tax_id.deleted": (
        "stripe.events._v1_customer_tax_id_deleted_event",
        "V1CustomerTaxIdDeletedEventNotification",
    ),
    "v1.customer.tax_id.unavailable": (
        "stripe.events._v1_customer_tax_id_unavailable_event",
        "V1CustomerTaxIdUnavailableEventNotification",
    ),
    "v1.customer.tax_id.unverified": (
        "stripe.events._v1_customer_tax_id_unverified_event",
        "V1CustomerTaxIdUnverifiedEventNotification",
    ),
    "v1.customer.tax_id.updated": (
        "stripe.events._v1_customer_tax_id_updated_event",
        "V1CustomerTaxIdUpdatedEventNotification",
    ),
    "v1.customer.tax_id.verified": (
        "stripe.events._v1_customer_tax_id_verified_event",
        "V1CustomerTaxIdVerifiedEventNotification",
    ),
    "v1.customer.updated": (
        "stripe.events._v1_customer_updated_event",
        "V1CustomerUpdatedEventNotification",
    ),
    "v1.entitlements.active_entitlement_summary.entitlement_added": (
        "stripe.events._v1_entitlements_active_entitlement_summary_entitlement_added_event",
        "V1EntitlementsActiveEntitlementSummaryEntitlementAddedEventNotification",
    ),
    "v1.entitlements.active_entitlement_summary.entitlement_removed": (
        "stripe.events._v1_entitlements_active_entitlement_summary_entitlement_removed_event",
        "V1EntitlementsActiveEntitlementSummaryEntitlementRemovedEventNotification",
    ),
    "v1.entitlements.active_entitlement_summary.updated": (
        "stripe.events._v1_entitlements_active_entitlement_summary_updated_event",
        "V1EntitlementsActiveEntitlementSummaryUpdatedEventNotification",
    ),
    "v1.file.created": (
        "stripe.events._v1_file_created_event",
        "V1FileCreatedEventNotification",
    ),
    "v1.financial_connections.account.account_numbers_updated": (
        "stripe.events._v1_financial_connections_account_account_numbers_updated_event",
        "V1FinancialConnectionsAccountAccountNumbersUpdatedEventNotification",
    ),
    "v1.financial_connections.account.balance_refresh_failed": (
        "stripe.events._v1_financial_connections_account_balance_refresh_failed_event",
        "V1FinancialConnectionsAccountBalanceRefreshFailedEventNotification",
    ),
    "v1.financial_connections.account.balance_refresh_succeeded": (
        "stripe.events._v1_financial_connections_account_balance_refresh_succeeded_event",
        "V1FinancialConnectionsAccountBalanceRefreshSucceededEventNotification",
    ),
    "v1.financial_connections.account.created": (
        "stripe.events._v1_financial_connections_account_created_event",
        "V1FinancialConnectionsAccountCreatedEventNotification",
    ),
    "v1.financial_connections.account.deactivated": (
        "stripe.events._v1_financial_connections_account_deactivated_event",
        "V1FinancialConnectionsAccountDeactivatedEventNotification",
    ),
    "v1.financial_connections.account.disconnected": (
        "stripe.events._v1_financial_connections_account_disconnected_event",
        "V1FinancialConnectionsAccountDisconnectedEventNotification",
    ),
    "v1.financial_connections.account.expected_deactivation_date_updated": (
        "stripe.events._v1_financial_connections_account_expected_deactivation_date_updated_event",
        "V1FinancialConnectionsAccountExpectedDeactivationDateUpdatedEventNotification",
    ),
    "v1.financial_connections.account.inferred_balances_refresh_failed": (
        "stripe.events._v1_financial_connections_account_inferred_balances_refresh_failed_event",
        "V1FinancialConnectionsAccountInferredBalancesRefreshFailedEventNotification",
    ),
    "v1.financial_connections.account.inferred_balances_refresh_succeeded": (
        "stripe.events._v1_financial_connections_account_inferred_balances_refresh_succeeded_event",
        "V1FinancialConnectionsAccountInferredBalancesRefreshSucceededEventNotification",
    ),
    "v1.financial_connections.account.ownership_refresh_failed": (
        "stripe.events._v1_financial_connections_account_ownership_refresh_failed_event",
        "V1FinancialConnectionsAccountOwnershipRefreshFailedEventNotification",
    ),
    "v1.financial_connections.account.ownership_refresh_succeeded": (
        "stripe.events._v1_financial_connections_account_ownership_refresh_succeeded_event",
        "V1FinancialConnectionsAccountOwnershipRefreshSucceededEventNotification",
    ),
    "v1.financial_connections.account.reactivated": (
        "stripe.events._v1_financial_connections_account_reactivated_event",
        "V1FinancialConnectionsAccountReactivatedEventNotification",
    ),
    "v1.financial_connections.account.refreshed_balance": (
        "stripe.events._v1_financial_connections_account_refreshed_balance_event",
        "V1FinancialConnectionsAccountRefreshedBalanceEventNotification",
    ),
    "v1.financial_connections.account.refreshed_ownership": (
        "stripe.events._v1_financial_connections_account_refreshed_ownership_event",
        "V1FinancialConnectionsAccountRefreshedOwnershipEventNotification",
    ),
    "v1.financial_connections.account.refreshed_transactions": (
        "stripe.events._v1_financial_connections_account_refreshed_transactions_event",
        "V1FinancialConnectionsAccountRefreshedTransactionsEventNotification",
    ),
    "v1.financial_connections.account.risk_intelligence_refresh_failed": (
        "stripe.events._v1_financial_connections_account_risk_intelligence_refresh_failed_event",
        "V1FinancialConnectionsAccountRiskIntelligenceRefreshFailedEventNotification",
    ),
    "v1.financial_connections.account.risk_intelligence_refresh_succeeded": (
        "stripe.events._v1_financial_connections_account_risk_intelligence_refresh_succeeded_event",
        "V1FinancialConnectionsAccountRiskIntelligenceRefreshSucceededEventNotification",
    ),
    "v1.financial_connections.account.supported_payment_method_types_updated": (
        "stripe.events._v1_financial_connections_account_supported_payment_method_types_updated_event",
        "V1FinancialConnectionsAccountSupportedPaymentMethodTypesUpdatedEventNotification",
    ),
    "v1.financial_connections.account.transactions_refresh_failed": (
        "stripe.events._v1_financial_connections_account_transactions_refresh_failed_event",
        "V1FinancialConnectionsAccountTransactionsRefreshFailedEventNotification",
    ),
    "v1.financial_connections.account.transactions_refresh_succeeded": (
        "stripe.events._v1_financial_connections_account_transactions_refresh_succeeded_event",
        "V1FinancialConnectionsAccountTransactionsRefreshSucceededEventNotification",
    ),
    "v1.financial_connections.account.upcoming_account_number_expiry": (
        "stripe.events._v1_financial_connections_account_upcoming_account_number_expiry_event",
        "V1FinancialConnectionsAccountUpcomingAccountNumberExpiryEventNotification",
    ),
    "v1.financial_connections.account.upcoming_deactivation": (
        "stripe.events._v1_financial_connections_account_upcoming_deactivation_event",
        "V1FinancialConnectionsAccountUpcomingDeactivationEventNotification",
    ),
    "v1.identity.verification_session.canceled": (
        "stripe.events._v1_identity_verification_session_canceled_event",
        "V1IdentityVerificationSessionCanceledEventNotification",
    ),
    "v1.identity.verification_session.created": (
        "stripe.events._v1_identity_verification_session_created_event",
        "V1IdentityVerificationSessionCreatedEventNotification",
    ),
    "v1.identity.verification_session.processing": (
        "stripe.events._v1_identity_verification_session_processing_event",
        "V1IdentityVerificationSessionProcessingEventNotification",
    ),
    "v1.identity.verification_session.redacted": (
        "stripe.events._v1_identity_verification_session_redacted_event",
        "V1IdentityVerificationSessionRedactedEventNotification",
    ),
    "v1.identity.verification_session.requires_input": (
        "stripe.events._v1_identity_verification_session_requires_input_event",
        "V1IdentityVerificationSessionRequiresInputEventNotification",
    ),
    "v1.identity.verification_session.verified": (
        "stripe.events._v1_identity_verification_session_verified_event",
        "V1IdentityVerificationSessionVerifiedEventNotification",
    ),
    "v1.invoice.created": (
        "stripe.events._v1_invoice_created_event",
        "V1InvoiceCreatedEventNotification",
    ),
    "v1.invoice.deleted": (
        "stripe.events._v1_invoice_deleted_event",
        "V1InvoiceDeletedEventNotification",
    ),
    "v1.invoice.discount_added": (
        "stripe.events._v1_invoice_discount_added_event",
        "V1InvoiceDiscountAddedEventNotification",
    ),
    "v1.invoice.discount_removed": (
        "stripe.events._v1_invoice_discount_removed_event",
        "V1InvoiceDiscountRemovedEventNotification",
    ),
    "v1.invoice.finalization_failed": (
        "stripe.events._v1_invoice_finalization_failed_event",
        "V1InvoiceFinalizationFailedEventNotification",
    ),
    "v1.invoice.finalized": (
        "stripe.events._v1_invoice_finalized_event",
        "V1InvoiceFinalizedEventNotification",
    ),
    "v1.invoiceitem.amount_changed": (
        "stripe.events._v1_invoiceitem_amount_changed_event",
        "V1InvoiceitemAmountChangedEventNotification",
    ),
    "v1.invoiceitem.created": (
        "stripe.events._v1_invoiceitem_created_event",
        "V1InvoiceitemCreatedEventNotification",
    ),
    "v1.invoiceitem.deleted": (
        "stripe.events._v1_invoiceitem_deleted_event",
        "V1InvoiceitemDeletedEventNotification",
    ),
    "v1.invoiceitem.discount_added": (
        "stripe.events._v1_invoiceitem_discount_added_event",
        "V1InvoiceitemDiscountAddedEventNotification",
    ),
    "v1.invoiceitem.discount_removed": (
        "stripe.events._v1_invoiceitem_discount_removed_event",
        "V1InvoiceitemDiscountRemovedEventNotification",
    ),
    "v1.invoice.line_item_added": (
        "stripe.events._v1_invoice_line_item_added_event",
        "V1InvoiceLineItemAddedEventNotification",
    ),
    "v1.invoice.line_item_pricing_changed": (
        "stripe.events._v1_invoice_line_item_pricing_changed_event",
        "V1InvoiceLineItemPricingChangedEventNotification",
    ),
    "v1.invoice.line_item_quantity_changed": (
        "stripe.events._v1_invoice_line_item_quantity_changed_event",
        "V1InvoiceLineItemQuantityChangedEventNotification",
    ),
    "v1.invoice.line_item_removed": (
        "stripe.events._v1_invoice_line_item_removed_event",
        "V1InvoiceLineItemRemovedEventNotification",
    ),
    "v1.invoice.marked_uncollectible": (
        "stripe.events._v1_invoice_marked_uncollectible_event",
        "V1InvoiceMarkedUncollectibleEventNotification",
    ),
    "v1.invoice.overdue": (
        "stripe.events._v1_invoice_overdue_event",
        "V1InvoiceOverdueEventNotification",
    ),
    "v1.invoice.overpaid": (
        "stripe.events._v1_invoice_overpaid_event",
        "V1InvoiceOverpaidEventNotification",
    ),
    "v1.invoice.paid": (
        "stripe.events._v1_invoice_paid_event",
        "V1InvoicePaidEventNotification",
    ),
    "v1.invoice.payment_action_required": (
        "stripe.events._v1_invoice_payment_action_required_event",
        "V1InvoicePaymentActionRequiredEventNotification",
    ),
    "v1.invoice.payment_attempt_required": (
        "stripe.events._v1_invoice_payment_attempt_required_event",
        "V1InvoicePaymentAttemptRequiredEventNotification",
    ),
    "v1.invoice_payment.canceled": (
        "stripe.events._v1_invoice_payment_canceled_event",
        "V1InvoicePaymentCanceledEventNotification",
    ),
    "v1.invoice.payment_failed": (
        "stripe.events._v1_invoice_payment_failed_event",
        "V1InvoicePaymentFailedEventNotification",
    ),
    "v1.invoice_payment.open": (
        "stripe.events._v1_invoice_payment_open_event",
        "V1InvoicePaymentOpenEventNotification",
    ),
    "v1.invoice_payment.paid": (
        "stripe.events._v1_invoice_payment_paid_event",
        "V1InvoicePaymentPaidEventNotification",
    ),
    "v1.invoice.payment_succeeded": (
        "stripe.events._v1_invoice_payment_succeeded_event",
        "V1InvoicePaymentSucceededEventNotification",
    ),
    "v1.invoice.sent": (
        "stripe.events._v1_invoice_sent_event",
        "V1InvoiceSentEventNotification",
    ),
    "v1.invoice.upcoming": (
        "stripe.events._v1_invoice_upcoming_event",
        "V1InvoiceUpcomingEventNotification",
    ),
    "v1.invoice.updated": (
        "stripe.events._v1_invoice_updated_event",
        "V1InvoiceUpdatedEventNotification",
    ),
    "v1.invoice.voided": (
        "stripe.events._v1_invoice_voided_event",
        "V1InvoiceVoidedEventNotification",
    ),
    "v1.invoice.will_be_due": (
        "stripe.events._v1_invoice_will_be_due_event",
        "V1InvoiceWillBeDueEventNotification",
    ),
    "v1.issuing_authorization.closed": (
        "stripe.events._v1_issuing_authorization_closed_event",
        "V1IssuingAuthorizationClosedEventNotification",
    ),
    "v1.issuing_authorization.created": (
        "stripe.events._v1_issuing_authorization_created_event",
        "V1IssuingAuthorizationCreatedEventNotification",
    ),
    "v1.issuing_authorization.expired": (
        "stripe.events._v1_issuing_authorization_expired_event",
        "V1IssuingAuthorizationExpiredEventNotification",
    ),
    "v1.issuing_authorization.request": (
        "stripe.events._v1_issuing_authorization_request_event",
        "V1IssuingAuthorizationRequestEventNotification",
    ),
    "v1.issuing_authorization.reversed": (
        "stripe.events._v1_issuing_authorization_reversed_event",
        "V1IssuingAuthorizationReversedEventNotification",
    ),
    "v1.issuing_authorization.updated": (
        "stripe.events._v1_issuing_authorization_updated_event",
        "V1IssuingAuthorizationUpdatedEventNotification",
    ),
    "v1.issuing_card.activated": (
        "stripe.events._v1_issuing_card_activated_event",
        "V1IssuingCardActivatedEventNotification",
    ),
    "v1.issuing_card.canceled": (
        "stripe.events._v1_issuing_card_canceled_event",
        "V1IssuingCardCanceledEventNotification",
    ),
    "v1.issuing_card.card_delivered": (
        "stripe.events._v1_issuing_card_card_delivered_event",
        "V1IssuingCardCardDeliveredEventNotification",
    ),
    "v1.issuing_card.card_delivery_failed": (
        "stripe.events._v1_issuing_card_card_delivery_failed_event",
        "V1IssuingCardCardDeliveryFailedEventNotification",
    ),
    "v1.issuing_card.card_returned": (
        "stripe.events._v1_issuing_card_card_returned_event",
        "V1IssuingCardCardReturnedEventNotification",
    ),
    "v1.issuing_card.card_shipped": (
        "stripe.events._v1_issuing_card_card_shipped_event",
        "V1IssuingCardCardShippedEventNotification",
    ),
    "v1.issuing_card.created": (
        "stripe.events._v1_issuing_card_created_event",
        "V1IssuingCardCreatedEventNotification",
    ),
    "v1.issuing_card.deactivated": (
        "stripe.events._v1_issuing_card_deactivated_event",
        "V1IssuingCardDeactivatedEventNotification",
    ),
    "v1.issuing_cardholder.activated": (
        "stripe.events._v1_issuing_cardholder_activated_event",
        "V1IssuingCardholderActivatedEventNotification",
    ),
    "v1.issuing_cardholder.billing_address_changed": (
        "stripe.events._v1_issuing_cardholder_billing_address_changed_event",
        "V1IssuingCardholderBillingAddressChangedEventNotification",
    ),
    "v1.issuing_cardholder.blocked": (
        "stripe.events._v1_issuing_cardholder_blocked_event",
        "V1IssuingCardholderBlockedEventNotification",
    ),
    "v1.issuing_cardholder.created": (
        "stripe.events._v1_issuing_cardholder_created_event",
        "V1IssuingCardholderCreatedEventNotification",
    ),
    "v1.issuing_cardholder.deactivated": (
        "stripe.events._v1_issuing_cardholder_deactivated_event",
        "V1IssuingCardholderDeactivatedEventNotification",
    ),
    "v1.issuing_cardholder.requirements_changed": (
        "stripe.events._v1_issuing_cardholder_requirements_changed_event",
        "V1IssuingCardholderRequirementsChangedEventNotification",
    ),
    "v1.issuing_cardholder.spending_controls_changed": (
        "stripe.events._v1_issuing_cardholder_spending_controls_changed_event",
        "V1IssuingCardholderSpendingControlsChangedEventNotification",
    ),
    "v1.issuing_cardholder.updated": (
        "stripe.events._v1_issuing_cardholder_updated_event",
        "V1IssuingCardholderUpdatedEventNotification",
    ),
    "v1.issuing_card.offline_pin_active": (
        "stripe.events._v1_issuing_card_offline_pin_active_event",
        "V1IssuingCardOfflinePinActiveEventNotification",
    ),
    "v1.issuing_card.offline_pin_blocked": (
        "stripe.events._v1_issuing_card_offline_pin_blocked_event",
        "V1IssuingCardOfflinePinBlockedEventNotification",
    ),
    "v1.issuing_card.offline_pin_updating": (
        "stripe.events._v1_issuing_card_offline_pin_updating_event",
        "V1IssuingCardOfflinePinUpdatingEventNotification",
    ),
    "v1.issuing_card.online_pin_active": (
        "stripe.events._v1_issuing_card_online_pin_active_event",
        "V1IssuingCardOnlinePinActiveEventNotification",
    ),
    "v1.issuing_card.online_pin_blocked": (
        "stripe.events._v1_issuing_card_online_pin_blocked_event",
        "V1IssuingCardOnlinePinBlockedEventNotification",
    ),
    "v1.issuing_card.replaced": (
        "stripe.events._v1_issuing_card_replaced_event",
        "V1IssuingCardReplacedEventNotification",
    ),
    "v1.issuing_card.updated": (
        "stripe.events._v1_issuing_card_updated_event",
        "V1IssuingCardUpdatedEventNotification",
    ),
    "v1.issuing_dispute.closed": (
        "stripe.events._v1_issuing_dispute_closed_event",
        "V1IssuingDisputeClosedEventNotification",
    ),
    "v1.issuing_dispute.created": (
        "stripe.events._v1_issuing_dispute_created_event",
        "V1IssuingDisputeCreatedEventNotification",
    ),
    "v1.issuing_dispute.expired": (
        "stripe.events._v1_issuing_dispute_expired_event",
        "V1IssuingDisputeExpiredEventNotification",
    ),
    "v1.issuing_dispute.funds_reinstated": (
        "stripe.events._v1_issuing_dispute_funds_reinstated_event",
        "V1IssuingDisputeFundsReinstatedEventNotification",
    ),
    "v1.issuing_dispute.funds_rescinded": (
        "stripe.events._v1_issuing_dispute_funds_rescinded_event",
        "V1IssuingDisputeFundsRescindedEventNotification",
    ),
    "v1.issuing_dispute.lost": (
        "stripe.events._v1_issuing_dispute_lost_event",
        "V1IssuingDisputeLostEventNotification",
    ),
    "v1.issuing_dispute.submitted": (
        "stripe.events._v1_issuing_dispute_submitted_event",
        "V1IssuingDisputeSubmittedEventNotification",
    ),
    "v1.issuing_dispute.updated": (
        "stripe.events._v1_issuing_dispute_updated_event",
        "V1IssuingDisputeUpdatedEventNotification",
    ),
    "v1.issuing_dispute.won": (
        "stripe.events._v1_issuing_dispute_won_event",
        "V1IssuingDisputeWonEventNotification",
    ),
    "v1.issuing_personalization_design.activated": (
        "stripe.events._v1_issuing_personalization_design_activated_event",
        "V1IssuingPersonalizationDesignActivatedEventNotification",
    ),
    "v1.issuing_personalization_design.created": (
        "stripe.events._v1_issuing_personalization_design_created_event",
        "V1IssuingPersonalizationDesignCreatedEventNotification",
    ),
    "v1.issuing_personalization_design.deactivated": (
        "stripe.events._v1_issuing_personalization_design_deactivated_event",
        "V1IssuingPersonalizationDesignDeactivatedEventNotification",
    ),
    "v1.issuing_personalization_design.rejected": (
        "stripe.events._v1_issuing_personalization_design_rejected_event",
        "V1IssuingPersonalizationDesignRejectedEventNotification",
    ),
    "v1.issuing_personalization_design.updated": (
        "stripe.events._v1_issuing_personalization_design_updated_event",
        "V1IssuingPersonalizationDesignUpdatedEventNotification",
    ),
    "v1.issuing_token.activated": (
        "stripe.events._v1_issuing_token_activated_event",
        "V1IssuingTokenActivatedEventNotification",
    ),
    "v1.issuing_token.created": (
        "stripe.events._v1_issuing_token_created_event",
        "V1IssuingTokenCreatedEventNotification",
    ),
    "v1.issuing_token.deleted": (
        "stripe.events._v1_issuing_token_deleted_event",
        "V1IssuingTokenDeletedEventNotification",
    ),
    "v1.issuing_token.migrated": (
        "stripe.events._v1_issuing_token_migrated_event",
        "V1IssuingTokenMigratedEventNotification",
    ),
    "v1.issuing_token.suspended": (
        "stripe.events._v1_issuing_token_suspended_event",
        "V1IssuingTokenSuspendedEventNotification",
    ),
    "v1.issuing_token.updated": (
        "stripe.events._v1_issuing_token_updated_event",
        "V1IssuingTokenUpdatedEventNotification",
    ),
    "v1.issuing_transaction.created": (
        "stripe.events._v1_issuing_transaction_created_event",
        "V1IssuingTransactionCreatedEventNotification",
    ),
    "v1.issuing_transaction.dispute_linked": (
        "stripe.events._v1_issuing_transaction_dispute_linked_event",
        "V1IssuingTransactionDisputeLinkedEventNotification",
    ),
    "v1.issuing_transaction.purchase_details_receipt_updated": (
        "stripe.events._v1_issuing_transaction_purchase_details_receipt_updated_event",
        "V1IssuingTransactionPurchaseDetailsReceiptUpdatedEventNotification",
    ),
    "v1.issuing_transaction.updated": (
        "stripe.events._v1_issuing_transaction_updated_event",
        "V1IssuingTransactionUpdatedEventNotification",
    ),
    "v1.mandate.active": (
        "stripe.events._v1_mandate_active_event",
        "V1MandateActiveEventNotification",
    ),
    "v1.mandate.inactive": (
        "stripe.events._v1_mandate_inactive_event",
        "V1MandateInactiveEventNotification",
    ),
    "v1.mandate.pending": (
        "stripe.events._v1_mandate_pending_event",
        "V1MandatePendingEventNotification",
    ),
    "v1.mandate.updated": (
        "stripe.events._v1_mandate_updated_event",
        "V1MandateUpdatedEventNotification",
    ),
    "v1.payment_attempt_record_entry.anomalous_guaranteed": (
        "stripe.events._v1_payment_attempt_record_entry_anomalous_guaranteed_event",
        "V1PaymentAttemptRecordEntryAnomalousGuaranteedEventNotification",
    ),
    "v1.payment_attempt_record_entry.authenticated": (
        "stripe.events._v1_payment_attempt_record_entry_authenticated_event",
        "V1PaymentAttemptRecordEntryAuthenticatedEventNotification",
    ),
    "v1.payment_attempt_record_entry.authorized": (
        "stripe.events._v1_payment_attempt_record_entry_authorized_event",
        "V1PaymentAttemptRecordEntryAuthorizedEventNotification",
    ),
    "v1.payment_attempt_record_entry.canceled": (
        "stripe.events._v1_payment_attempt_record_entry_canceled_event",
        "V1PaymentAttemptRecordEntryCanceledEventNotification",
    ),
    "v1.payment_attempt_record_entry.capture_initiated": (
        "stripe.events._v1_payment_attempt_record_entry_capture_initiated_event",
        "V1PaymentAttemptRecordEntryCaptureInitiatedEventNotification",
    ),
    "v1.payment_attempt_record_entry.capture_settled": (
        "stripe.events._v1_payment_attempt_record_entry_capture_settled_event",
        "V1PaymentAttemptRecordEntryCaptureSettledEventNotification",
    ),
    "v1.payment_attempt_record_entry.failed": (
        "stripe.events._v1_payment_attempt_record_entry_failed_event",
        "V1PaymentAttemptRecordEntryFailedEventNotification",
    ),
    "v1.payment_attempt_record_entry.guaranteed": (
        "stripe.events._v1_payment_attempt_record_entry_guaranteed_event",
        "V1PaymentAttemptRecordEntryGuaranteedEventNotification",
    ),
    "v1.payment_attempt_record_entry.initiated": (
        "stripe.events._v1_payment_attempt_record_entry_initiated_event",
        "V1PaymentAttemptRecordEntryInitiatedEventNotification",
    ),
    "v1.payment_attempt_record_entry.refunded": (
        "stripe.events._v1_payment_attempt_record_entry_refunded_event",
        "V1PaymentAttemptRecordEntryRefundedEventNotification",
    ),
    "v1.payment_attempt_record_entry.refund_failed": (
        "stripe.events._v1_payment_attempt_record_entry_refund_failed_event",
        "V1PaymentAttemptRecordEntryRefundFailedEventNotification",
    ),
    "v1.payment_attempt_record_entry.refund_initiated": (
        "stripe.events._v1_payment_attempt_record_entry_refund_initiated_event",
        "V1PaymentAttemptRecordEntryRefundInitiatedEventNotification",
    ),
    "v1.payment_intent.amount_capturable_updated": (
        "stripe.events._v1_payment_intent_amount_capturable_updated_event",
        "V1PaymentIntentAmountCapturableUpdatedEventNotification",
    ),
    "v1.payment_intent.canceled": (
        "stripe.events._v1_payment_intent_canceled_event",
        "V1PaymentIntentCanceledEventNotification",
    ),
    "v1.payment_intent.created": (
        "stripe.events._v1_payment_intent_created_event",
        "V1PaymentIntentCreatedEventNotification",
    ),
    "v1.payment_intent.partially_funded": (
        "stripe.events._v1_payment_intent_partially_funded_event",
        "V1PaymentIntentPartiallyFundedEventNotification",
    ),
    "v1.payment_intent.payment_failed": (
        "stripe.events._v1_payment_intent_payment_failed_event",
        "V1PaymentIntentPaymentFailedEventNotification",
    ),
    "v1.payment_intent.processing": (
        "stripe.events._v1_payment_intent_processing_event",
        "V1PaymentIntentProcessingEventNotification",
    ),
    "v1.payment_intent.requires_action": (
        "stripe.events._v1_payment_intent_requires_action_event",
        "V1PaymentIntentRequiresActionEventNotification",
    ),
    "v1.payment_intent.requires_capture": (
        "stripe.events._v1_payment_intent_requires_capture_event",
        "V1PaymentIntentRequiresCaptureEventNotification",
    ),
    "v1.payment_intent.requires_reauthorization": (
        "stripe.events._v1_payment_intent_requires_reauthorization_event",
        "V1PaymentIntentRequiresReauthorizationEventNotification",
    ),
    "v1.payment_intent.succeeded": (
        "stripe.events._v1_payment_intent_succeeded_event",
        "V1PaymentIntentSucceededEventNotification",
    ),
    "v1.payment_link.activated": (
        "stripe.events._v1_payment_link_activated_event",
        "V1PaymentLinkActivatedEventNotification",
    ),
    "v1.payment_link.created": (
        "stripe.events._v1_payment_link_created_event",
        "V1PaymentLinkCreatedEventNotification",
    ),
    "v1.payment_link.deactivated": (
        "stripe.events._v1_payment_link_deactivated_event",
        "V1PaymentLinkDeactivatedEventNotification",
    ),
    "v1.payment_link.updated": (
        "stripe.events._v1_payment_link_updated_event",
        "V1PaymentLinkUpdatedEventNotification",
    ),
    "v1.payment_method.allow_redisplay_changed": (
        "stripe.events._v1_payment_method_allow_redisplay_changed_event",
        "V1PaymentMethodAllowRedisplayChangedEventNotification",
    ),
    "v1.payment_method.attached": (
        "stripe.events._v1_payment_method_attached_event",
        "V1PaymentMethodAttachedEventNotification",
    ),
    "v1.payment_method.automatically_updated": (
        "stripe.events._v1_payment_method_automatically_updated_event",
        "V1PaymentMethodAutomaticallyUpdatedEventNotification",
    ),
    "v1.payment_method.created": (
        "stripe.events._v1_payment_method_created_event",
        "V1PaymentMethodCreatedEventNotification",
    ),
    "v1.payment_method.detached": (
        "stripe.events._v1_payment_method_detached_event",
        "V1PaymentMethodDetachedEventNotification",
    ),
    "v1.payment_method.updated": (
        "stripe.events._v1_payment_method_updated_event",
        "V1PaymentMethodUpdatedEventNotification",
    ),
    "v1.payout.canceled": (
        "stripe.events._v1_payout_canceled_event",
        "V1PayoutCanceledEventNotification",
    ),
    "v1.payout.created": (
        "stripe.events._v1_payout_created_event",
        "V1PayoutCreatedEventNotification",
    ),
    "v1.payout.failed": (
        "stripe.events._v1_payout_failed_event",
        "V1PayoutFailedEventNotification",
    ),
    "v1.payout.in_transit": (
        "stripe.events._v1_payout_in_transit_event",
        "V1PayoutInTransitEventNotification",
    ),
    "v1.payout.paid": (
        "stripe.events._v1_payout_paid_event",
        "V1PayoutPaidEventNotification",
    ),
    "v1.payout.reconciliation_completed": (
        "stripe.events._v1_payout_reconciliation_completed_event",
        "V1PayoutReconciliationCompletedEventNotification",
    ),
    "v1.payout.updated": (
        "stripe.events._v1_payout_updated_event",
        "V1PayoutUpdatedEventNotification",
    ),
    "v1.person.address_changed": (
        "stripe.events._v1_person_address_changed_event",
        "V1PersonAddressChangedEventNotification",
    ),
    "v1.person.created": (
        "stripe.events._v1_person_created_event",
        "V1PersonCreatedEventNotification",
    ),
    "v1.person.deleted": (
        "stripe.events._v1_person_deleted_event",
        "V1PersonDeletedEventNotification",
    ),
    "v1.person.id_number_changed": (
        "stripe.events._v1_person_id_number_changed_event",
        "V1PersonIdNumberChangedEventNotification",
    ),
    "v1.person.relationship_changed": (
        "stripe.events._v1_person_relationship_changed_event",
        "V1PersonRelationshipChangedEventNotification",
    ),
    "v1.person.requirements_changed": (
        "stripe.events._v1_person_requirements_changed_event",
        "V1PersonRequirementsChangedEventNotification",
    ),
    "v1.person.updated": (
        "stripe.events._v1_person_updated_event",
        "V1PersonUpdatedEventNotification",
    ),
    "v1.plan.created": (
        "stripe.events._v1_plan_created_event",
        "V1PlanCreatedEventNotification",
    ),
    "v1.plan.deleted": (
        "stripe.events._v1_plan_deleted_event",
        "V1PlanDeletedEventNotification",
    ),
    "v1.plan.updated": (
        "stripe.events._v1_plan_updated_event",
        "V1PlanUpdatedEventNotification",
    ),
    "v1.price.activated": (
        "stripe.events._v1_price_activated_event",
        "V1PriceActivatedEventNotification",
    ),
    "v1.price.created": (
        "stripe.events._v1_price_created_event",
        "V1PriceCreatedEventNotification",
    ),
    "v1.price.deactivated": (
        "stripe.events._v1_price_deactivated_event",
        "V1PriceDeactivatedEventNotification",
    ),
    "v1.price.deleted": (
        "stripe.events._v1_price_deleted_event",
        "V1PriceDeletedEventNotification",
    ),
    "v1.price.lookup_key_changed": (
        "stripe.events._v1_price_lookup_key_changed_event",
        "V1PriceLookupKeyChangedEventNotification",
    ),
    "v1.price.tax_behavior_changed": (
        "stripe.events._v1_price_tax_behavior_changed_event",
        "V1PriceTaxBehaviorChangedEventNotification",
    ),
    "v1.price.updated": (
        "stripe.events._v1_price_updated_event",
        "V1PriceUpdatedEventNotification",
    ),
    "v1.product.activated": (
        "stripe.events._v1_product_activated_event",
        "V1ProductActivatedEventNotification",
    ),
    "v1.product.created": (
        "stripe.events._v1_product_created_event",
        "V1ProductCreatedEventNotification",
    ),
    "v1.product.deactivated": (
        "stripe.events._v1_product_deactivated_event",
        "V1ProductDeactivatedEventNotification",
    ),
    "v1.product.default_price_changed": (
        "stripe.events._v1_product_default_price_changed_event",
        "V1ProductDefaultPriceChangedEventNotification",
    ),
    "v1.product.deleted": (
        "stripe.events._v1_product_deleted_event",
        "V1ProductDeletedEventNotification",
    ),
    "v1.product.tax_code_changed": (
        "stripe.events._v1_product_tax_code_changed_event",
        "V1ProductTaxCodeChangedEventNotification",
    ),
    "v1.product.updated": (
        "stripe.events._v1_product_updated_event",
        "V1ProductUpdatedEventNotification",
    ),
    "v1.promotion_code.created": (
        "stripe.events._v1_promotion_code_created_event",
        "V1PromotionCodeCreatedEventNotification",
    ),
    "v1.promotion_code.fully_redeemed": (
        "stripe.events._v1_promotion_code_fully_redeemed_event",
        "V1PromotionCodeFullyRedeemedEventNotification",
    ),
    "v1.promotion_code.updated": (
        "stripe.events._v1_promotion_code_updated_event",
        "V1PromotionCodeUpdatedEventNotification",
    ),
    "v1.quote.accepted": (
        "stripe.events._v1_quote_accepted_event",
        "V1QuoteAcceptedEventNotification",
    ),
    "v1.quote.canceled": (
        "stripe.events._v1_quote_canceled_event",
        "V1QuoteCanceledEventNotification",
    ),
    "v1.quote.created": (
        "stripe.events._v1_quote_created_event",
        "V1QuoteCreatedEventNotification",
    ),
    "v1.quote.finalized": (
        "stripe.events._v1_quote_finalized_event",
        "V1QuoteFinalizedEventNotification",
    ),
    "v1.radar.early_fraud_warning.actionable_changed": (
        "stripe.events._v1_radar_early_fraud_warning_actionable_changed_event",
        "V1RadarEarlyFraudWarningActionableChangedEventNotification",
    ),
    "v1.radar.early_fraud_warning.created": (
        "stripe.events._v1_radar_early_fraud_warning_created_event",
        "V1RadarEarlyFraudWarningCreatedEventNotification",
    ),
    "v1.radar.early_fraud_warning.updated": (
        "stripe.events._v1_radar_early_fraud_warning_updated_event",
        "V1RadarEarlyFraudWarningUpdatedEventNotification",
    ),
    "v1.refund.canceled": (
        "stripe.events._v1_refund_canceled_event",
        "V1RefundCanceledEventNotification",
    ),
    "v1.refund.created": (
        "stripe.events._v1_refund_created_event",
        "V1RefundCreatedEventNotification",
    ),
    "v1.refund.failed": (
        "stripe.events._v1_refund_failed_event",
        "V1RefundFailedEventNotification",
    ),
    "v1.refund.pending": (
        "stripe.events._v1_refund_pending_event",
        "V1RefundPendingEventNotification",
    ),
    "v1.refund.requires_action": (
        "stripe.events._v1_refund_requires_action_event",
        "V1RefundRequiresActionEventNotification",
    ),
    "v1.refund.succeeded": (
        "stripe.events._v1_refund_succeeded_event",
        "V1RefundSucceededEventNotification",
    ),
    "v1.refund.updated": (
        "stripe.events._v1_refund_updated_event",
        "V1RefundUpdatedEventNotification",
    ),
    "v1.reporting.report_type.data_available": (
        "stripe.events._v1_reporting_report_type_data_available_event",
        "V1ReportingReportTypeDataAvailableEventNotification",
    ),
    "v1.reserve.hold.release_schedule_changed": (
        "stripe.events._v1_reserve_hold_release_schedule_changed_event",
        "V1ReserveHoldReleaseScheduleChangedEventNotification",
    ),
    "v1.reserve.plan.percent_changed": (
        "stripe.events._v1_reserve_plan_percent_changed_event",
        "V1ReservePlanPercentChangedEventNotification",
    ),
    "v1.review.approved": (
        "stripe.events._v1_review_approved_event",
        "V1ReviewApprovedEventNotification",
    ),
    "v1.review.closed": (
        "stripe.events._v1_review_closed_event",
        "V1ReviewClosedEventNotification",
    ),
    "v1.review.opened": (
        "stripe.events._v1_review_opened_event",
        "V1ReviewOpenedEventNotification",
    ),
    "v1.setup_intent.canceled": (
        "stripe.events._v1_setup_intent_canceled_event",
        "V1SetupIntentCanceledEventNotification",
    ),
    "v1.setup_intent.created": (
        "stripe.events._v1_setup_intent_created_event",
        "V1SetupIntentCreatedEventNotification",
    ),
    "v1.setup_intent.processing": (
        "stripe.events._v1_setup_intent_processing_event",
        "V1SetupIntentProcessingEventNotification",
    ),
    "v1.setup_intent.requires_action": (
        "stripe.events._v1_setup_intent_requires_action_event",
        "V1SetupIntentRequiresActionEventNotification",
    ),
    "v1.setup_intent.requires_confirmation": (
        "stripe.events._v1_setup_intent_requires_confirmation_event",
        "V1SetupIntentRequiresConfirmationEventNotification",
    ),
    "v1.setup_intent.requires_payment_method": (
        "stripe.events._v1_setup_intent_requires_payment_method_event",
        "V1SetupIntentRequiresPaymentMethodEventNotification",
    ),
    "v1.setup_intent.setup_failed": (
        "stripe.events._v1_setup_intent_setup_failed_event",
        "V1SetupIntentSetupFailedEventNotification",
    ),
    "v1.setup_intent.succeeded": (
        "stripe.events._v1_setup_intent_succeeded_event",
        "V1SetupIntentSucceededEventNotification",
    ),
    "v1.sigma.scheduled_query_run.created": (
        "stripe.events._v1_sigma_scheduled_query_run_created_event",
        "V1SigmaScheduledQueryRunCreatedEventNotification",
    ),
    "v1.source.canceled": (
        "stripe.events._v1_source_canceled_event",
        "V1SourceCanceledEventNotification",
    ),
    "v1.source.chargeable": (
        "stripe.events._v1_source_chargeable_event",
        "V1SourceChargeableEventNotification",
    ),
    "v1.source.consumed": (
        "stripe.events._v1_source_consumed_event",
        "V1SourceConsumedEventNotification",
    ),
    "v1.source.failed": (
        "stripe.events._v1_source_failed_event",
        "V1SourceFailedEventNotification",
    ),
    "v1.source.mandate_notification.pending": (
        "stripe.events._v1_source_mandate_notification_pending_event",
        "V1SourceMandateNotificationPendingEventNotification",
    ),
    "v1.source.mandate_notification.submitted": (
        "stripe.events._v1_source_mandate_notification_submitted_event",
        "V1SourceMandateNotificationSubmittedEventNotification",
    ),
    "v1.source.mandate_revoked": (
        "stripe.events._v1_source_mandate_revoked_event",
        "V1SourceMandateRevokedEventNotification",
    ),
    "v1.source.pending": (
        "stripe.events._v1_source_pending_event",
        "V1SourcePendingEventNotification",
    ),
    "v1.source.refund_attributes_required": (
        "stripe.events._v1_source_refund_attributes_required_event",
        "V1SourceRefundAttributesRequiredEventNotification",
    ),
    "v1.source.transaction.failed": (
        "stripe.events._v1_source_transaction_failed_event",
        "V1SourceTransactionFailedEventNotification",
    ),
    "v1.source.transaction.pending": (
        "stripe.events._v1_source_transaction_pending_event",
        "V1SourceTransactionPendingEventNotification",
    ),
    "v1.source.transaction.succeeded": (
        "stripe.events._v1_source_transaction_succeeded_event",
        "V1SourceTransactionSucceededEventNotification",
    ),
    "v1.subscription_schedule.aborted": (
        "stripe.events._v1_subscription_schedule_aborted_event",
        "V1SubscriptionScheduleAbortedEventNotification",
    ),
    "v1.subscription_schedule.canceled": (
        "stripe.events._v1_subscription_schedule_canceled_event",
        "V1SubscriptionScheduleCanceledEventNotification",
    ),
    "v1.subscription_schedule.completed": (
        "stripe.events._v1_subscription_schedule_completed_event",
        "V1SubscriptionScheduleCompletedEventNotification",
    ),
    "v1.subscription_schedule.created": (
        "stripe.events._v1_subscription_schedule_created_event",
        "V1SubscriptionScheduleCreatedEventNotification",
    ),
    "v1.subscription_schedule.expiring": (
        "stripe.events._v1_subscription_schedule_expiring_event",
        "V1SubscriptionScheduleExpiringEventNotification",
    ),
    "v1.subscription_schedule.phase_added": (
        "stripe.events._v1_subscription_schedule_phase_added_event",
        "V1SubscriptionSchedulePhaseAddedEventNotification",
    ),
    "v1.subscription_schedule.phase_default_tax_rates_changed": (
        "stripe.events._v1_subscription_schedule_phase_default_tax_rates_changed_event",
        "V1SubscriptionSchedulePhaseDefaultTaxRatesChangedEventNotification",
    ),
    "v1.subscription_schedule.phase_end_date_changed": (
        "stripe.events._v1_subscription_schedule_phase_end_date_changed_event",
        "V1SubscriptionSchedulePhaseEndDateChangedEventNotification",
    ),
    "v1.subscription_schedule.phase_removed": (
        "stripe.events._v1_subscription_schedule_phase_removed_event",
        "V1SubscriptionSchedulePhaseRemovedEventNotification",
    ),
    "v1.subscription_schedule.phase_started": (
        "stripe.events._v1_subscription_schedule_phase_started_event",
        "V1SubscriptionSchedulePhaseStartedEventNotification",
    ),
    "v1.subscription_schedule.phase_trial_end_changed": (
        "stripe.events._v1_subscription_schedule_phase_trial_end_changed_event",
        "V1SubscriptionSchedulePhaseTrialEndChangedEventNotification",
    ),
    "v1.subscription_schedule.released": (
        "stripe.events._v1_subscription_schedule_released_event",
        "V1SubscriptionScheduleReleasedEventNotification",
    ),
    "v1.subscription_schedule.updated": (
        "stripe.events._v1_subscription_schedule_updated_event",
        "V1SubscriptionScheduleUpdatedEventNotification",
    ),
    "v1.tax_rate.activated": (
        "stripe.events._v1_tax_rate_activated_event",
        "V1TaxRateActivatedEventNotification",
    ),
    "v1.tax_rate.created": (
        "stripe.events._v1_tax_rate_created_event",
        "V1TaxRateCreatedEventNotification",
    ),
    "v1.tax_rate.deactivated": (
        "stripe.events._v1_tax_rate_deactivated_event",
        "V1TaxRateDeactivatedEventNotification",
    ),
    "v1.tax_rate.updated": (
        "stripe.events._v1_tax_rate_updated_event",
        "V1TaxRateUpdatedEventNotification",
    ),
    "v1.tax.settings.active": (
        "stripe.events._v1_tax_settings_active_event",
        "V1TaxSettingsActiveEventNotification",
    ),
    "v1.tax.settings.pending": (
        "stripe.events._v1_tax_settings_pending_event",
        "V1TaxSettingsPendingEventNotification",
    ),
    "v1.tax.settings.updated": (
        "stripe.events._v1_tax_settings_updated_event",
        "V1TaxSettingsUpdatedEventNotification",
    ),
    "v1.terminal.reader.action_failed": (
        "stripe.events._v1_terminal_reader_action_failed_event",
        "V1TerminalReaderActionFailedEventNotification",
    ),
    "v1.terminal.reader.action_succeeded": (
        "stripe.events._v1_terminal_reader_action_succeeded_event",
        "V1TerminalReaderActionSucceededEventNotification",
    ),
    "v1.terminal.reader.action_updated": (
        "stripe.events._v1_terminal_reader_action_updated_event",
        "V1TerminalReaderActionUpdatedEventNotification",
    ),
    "v1.test_helpers.test_clock.advancing": (
        "stripe.events._v1_test_helpers_test_clock_advancing_event",
        "V1TestHelpersTestClockAdvancingEventNotification",
    ),
    "v1.test_helpers.test_clock.created": (
        "stripe.events._v1_test_helpers_test_clock_created_event",
        "V1TestHelpersTestClockCreatedEventNotification",
    ),
    "v1.test_helpers.test_clock.deleted": (
        "stripe.events._v1_test_helpers_test_clock_deleted_event",
        "V1TestHelpersTestClockDeletedEventNotification",
    ),
    "v1.test_helpers.test_clock.internal_failure": (
        "stripe.events._v1_test_helpers_test_clock_internal_failure_event",
        "V1TestHelpersTestClockInternalFailureEventNotification",
    ),
    "v1.test_helpers.test_clock.ready": (
        "stripe.events._v1_test_helpers_test_clock_ready_event",
        "V1TestHelpersTestClockReadyEventNotification",
    ),
    "v1.topup.canceled": (
        "stripe.events._v1_topup_canceled_event",
        "V1TopupCanceledEventNotification",
    ),
    "v1.topup.created": (
        "stripe.events._v1_topup_created_event",
        "V1TopupCreatedEventNotification",
    ),
    "v1.topup.failed": (
        "stripe.events._v1_topup_failed_event",
        "V1TopupFailedEventNotification",
    ),
    "v1.topup.reversed": (
        "stripe.events._v1_topup_reversed_event",
        "V1TopupReversedEventNotification",
    ),
    "v1.topup.succeeded": (
        "stripe.events._v1_topup_succeeded_event",
        "V1TopupSucceededEventNotification",
    ),
    "v1.transfer.created": (
        "stripe.events._v1_transfer_created_event",
        "V1TransferCreatedEventNotification",
    ),
    "v1.transfer.reversed": (
        "stripe.events._v1_transfer_reversed_event",
        "V1TransferReversedEventNotification",
    ),
    "v1.transfer.updated": (
        "stripe.events._v1_transfer_updated_event",
        "V1TransferUpdatedEventNotification",
    ),
    "v1.treasury.received_debit.failed": (
        "stripe.events._v1_treasury_received_debit_failed_event",
        "V1TreasuryReceivedDebitFailedEventNotification",
    ),
    "v1.treasury.received_debit.succeeded": (
        "stripe.events._v1_treasury_received_debit_succeeded_event",
        "V1TreasuryReceivedDebitSucceededEventNotification",
    ),
    "v2.billing.contract.activated": (
        "stripe.events._v2_billing_contract_activated_event",
        "V2BillingContractActivatedEventNotification",
    ),
    "v2.billing.contract.canceled": (
        "stripe.events._v2_billing_contract_canceled_event",
        "V2BillingContractCanceledEventNotification",
    ),
    "v2.billing.contract.collection_blocked": (
        "stripe.events._v2_billing_contract_collection_blocked_event",
        "V2BillingContractCollectionBlockedEventNotification",
    ),
    "v2.billing.contract.collection_current": (
        "stripe.events._v2_billing_contract_collection_current_event",
        "V2BillingContractCollectionCurrentEventNotification",
    ),
    "v2.billing.contract.collection_past_due": (
        "stripe.events._v2_billing_contract_collection_past_due_event",
        "V2BillingContractCollectionPastDueEventNotification",
    ),
    "v2.billing.contract.collection_unpaid": (
        "stripe.events._v2_billing_contract_collection_unpaid_event",
        "V2BillingContractCollectionUnpaidEventNotification",
    ),
    "v2.billing.contract.created": (
        "stripe.events._v2_billing_contract_created_event",
        "V2BillingContractCreatedEventNotification",
    ),
    "v2.billing.contract.ended": (
        "stripe.events._v2_billing_contract_ended_event",
        "V2BillingContractEndedEventNotification",
    ),
    "v2.billing.contract_term.created": (
        "stripe.events._v2_billing_contract_term_created_event",
        "V2BillingContractTermCreatedEventNotification",
    ),
    "v2.billing.contract_term.deleted": (
        "stripe.events._v2_billing_contract_term_deleted_event",
        "V2BillingContractTermDeletedEventNotification",
    ),
    "v2.billing.contract_term.pricing_override_ended": (
        "stripe.events._v2_billing_contract_term_pricing_override_ended_event",
        "V2BillingContractTermPricingOverrideEndedEventNotification",
    ),
    "v2.billing.contract_term.pricing_override_started": (
        "stripe.events._v2_billing_contract_term_pricing_override_started_event",
        "V2BillingContractTermPricingOverrideStartedEventNotification",
    ),
    "v2.billing.contract_term.recurring_price_ended": (
        "stripe.events._v2_billing_contract_term_recurring_price_ended_event",
        "V2BillingContractTermRecurringPriceEndedEventNotification",
    ),
    "v2.billing.contract_term.recurring_price_started": (
        "stripe.events._v2_billing_contract_term_recurring_price_started_event",
        "V2BillingContractTermRecurringPriceStartedEventNotification",
    ),
    "v2.billing.contract_term.scheduled_fee_service_period_ended": (
        "stripe.events._v2_billing_contract_term_scheduled_fee_service_period_ended_event",
        "V2BillingContractTermScheduledFeeServicePeriodEndedEventNotification",
    ),
    "v2.billing.contract_term.scheduled_fee_service_period_started": (
        "stripe.events._v2_billing_contract_term_scheduled_fee_service_period_started_event",
        "V2BillingContractTermScheduledFeeServicePeriodStartedEventNotification",
    ),
    "v2.billing.contract_term.updated": (
        "stripe.events._v2_billing_contract_term_updated_event",
        "V2BillingContractTermUpdatedEventNotification",
    ),
    "v2.billing.contract.updated": (
        "stripe.events._v2_billing_contract_updated_event",
        "V2BillingContractUpdatedEventNotification",
    ),
    "v2.billing.licensed_item.created": (
        "stripe.events._v2_billing_licensed_item_created_event",
        "V2BillingLicensedItemCreatedEventNotification",
    ),
    "v2.billing.licensed_item.updated": (
        "stripe.events._v2_billing_licensed_item_updated_event",
        "V2BillingLicensedItemUpdatedEventNotification",
    ),
    "v2.billing.license_fee.created": (
        "stripe.events._v2_billing_license_fee_created_event",
        "V2BillingLicenseFeeCreatedEventNotification",
    ),
    "v2.billing.license_fee.updated": (
        "stripe.events._v2_billing_license_fee_updated_event",
        "V2BillingLicenseFeeUpdatedEventNotification",
    ),
    "v2.billing.license_fee_version.created": (
        "stripe.events._v2_billing_license_fee_version_created_event",
        "V2BillingLicenseFeeVersionCreatedEventNotification",
    ),
    "v2.billing.metered_item.created": (
        "stripe.events._v2_billing_metered_item_created_event",
        "V2BillingMeteredItemCreatedEventNotification",
    ),
    "v2.billing.metered_item.updated": (
        "stripe.events._v2_billing_metered_item_updated_event",
        "V2BillingMeteredItemUpdatedEventNotification",
    ),
    "v2.billing.pricing_plan_component.created": (
        "stripe.events._v2_billing_pricing_plan_component_created_event",
        "V2BillingPricingPlanComponentCreatedEventNotification",
    ),
    "v2.billing.pricing_plan_component.updated": (
        "stripe.events._v2_billing_pricing_plan_component_updated_event",
        "V2BillingPricingPlanComponentUpdatedEventNotification",
    ),
    "v2.billing.pricing_plan.created": (
        "stripe.events._v2_billing_pricing_plan_created_event",
        "V2BillingPricingPlanCreatedEventNotification",
    ),
    "v2.billing.pricing_plan_subscription.collection_awaiting_customer_action": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_awaiting_customer_action_event",
        "V2BillingPricingPlanSubscriptionCollectionAwaitingCustomerActionEventNotification",
    ),
    "v2.billing.pricing_plan_subscription.collection_current": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_current_event",
        "V2BillingPricingPlanSubscriptionCollectionCurrentEventNotification",
    ),
    "v2.billing.pricing_plan_subscription.collection_past_due": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_past_due_event",
        "V2BillingPricingPlanSubscriptionCollectionPastDueEventNotification",
    ),
    "v2.billing.pricing_plan_subscription.collection_paused": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_paused_event",
        "V2BillingPricingPlanSubscriptionCollectionPausedEventNotification",
    ),
    "v2.billing.pricing_plan_subscription.collection_unpaid": (
        "stripe.events._v2_billing_pricing_plan_subscription_collection_unpaid_event",
        "V2BillingPricingPlanSubscriptionCollectionUnpaidEventNotification",
    ),
    "v2.billing.pricing_plan_subscription.servicing_activated": (
        "stripe.events._v2_billing_pricing_plan_subscription_servicing_activated_event",
        "V2BillingPricingPlanSubscriptionServicingActivatedEventNotification",
    ),
    "v2.billing.pricing_plan_subscription.servicing_canceled": (
        "stripe.events._v2_billing_pricing_plan_subscription_servicing_canceled_event",
        "V2BillingPricingPlanSubscriptionServicingCanceledEventNotification",
    ),
    "v2.billing.pricing_plan_subscription.servicing_paused": (
        "stripe.events._v2_billing_pricing_plan_subscription_servicing_paused_event",
        "V2BillingPricingPlanSubscriptionServicingPausedEventNotification",
    ),
    "v2.billing.pricing_plan.updated": (
        "stripe.events._v2_billing_pricing_plan_updated_event",
        "V2BillingPricingPlanUpdatedEventNotification",
    ),
    "v2.billing.pricing_plan_version.created": (
        "stripe.events._v2_billing_pricing_plan_version_created_event",
        "V2BillingPricingPlanVersionCreatedEventNotification",
    ),
    "v2.billing.rate_card.created": (
        "stripe.events._v2_billing_rate_card_created_event",
        "V2BillingRateCardCreatedEventNotification",
    ),
    "v2.billing.rate_card_custom_pricing_unit_overage_rate.created": (
        "stripe.events._v2_billing_rate_card_custom_pricing_unit_overage_rate_created_event",
        "V2BillingRateCardCustomPricingUnitOverageRateCreatedEventNotification",
    ),
    "v2.billing.rate_card_rate.created": (
        "stripe.events._v2_billing_rate_card_rate_created_event",
        "V2BillingRateCardRateCreatedEventNotification",
    ),
    "v2.billing.rate_card_subscription.activated": (
        "stripe.events._v2_billing_rate_card_subscription_activated_event",
        "V2BillingRateCardSubscriptionActivatedEventNotification",
    ),
    "v2.billing.rate_card_subscription.canceled": (
        "stripe.events._v2_billing_rate_card_subscription_canceled_event",
        "V2BillingRateCardSubscriptionCanceledEventNotification",
    ),
    "v2.billing.rate_card_subscription.collection_awaiting_customer_action": (
        "stripe.events._v2_billing_rate_card_subscription_collection_awaiting_customer_action_event",
        "V2BillingRateCardSubscriptionCollectionAwaitingCustomerActionEventNotification",
    ),
    "v2.billing.rate_card_subscription.collection_current": (
        "stripe.events._v2_billing_rate_card_subscription_collection_current_event",
        "V2BillingRateCardSubscriptionCollectionCurrentEventNotification",
    ),
    "v2.billing.rate_card_subscription.collection_past_due": (
        "stripe.events._v2_billing_rate_card_subscription_collection_past_due_event",
        "V2BillingRateCardSubscriptionCollectionPastDueEventNotification",
    ),
    "v2.billing.rate_card_subscription.collection_paused": (
        "stripe.events._v2_billing_rate_card_subscription_collection_paused_event",
        "V2BillingRateCardSubscriptionCollectionPausedEventNotification",
    ),
    "v2.billing.rate_card_subscription.collection_unpaid": (
        "stripe.events._v2_billing_rate_card_subscription_collection_unpaid_event",
        "V2BillingRateCardSubscriptionCollectionUnpaidEventNotification",
    ),
    "v2.billing.rate_card_subscription.servicing_activated": (
        "stripe.events._v2_billing_rate_card_subscription_servicing_activated_event",
        "V2BillingRateCardSubscriptionServicingActivatedEventNotification",
    ),
    "v2.billing.rate_card_subscription.servicing_canceled": (
        "stripe.events._v2_billing_rate_card_subscription_servicing_canceled_event",
        "V2BillingRateCardSubscriptionServicingCanceledEventNotification",
    ),
    "v2.billing.rate_card_subscription.servicing_paused": (
        "stripe.events._v2_billing_rate_card_subscription_servicing_paused_event",
        "V2BillingRateCardSubscriptionServicingPausedEventNotification",
    ),
    "v2.billing.rate_card.updated": (
        "stripe.events._v2_billing_rate_card_updated_event",
        "V2BillingRateCardUpdatedEventNotification",
    ),
    "v2.billing.rate_card_version.created": (
        "stripe.events._v2_billing_rate_card_version_created_event",
        "V2BillingRateCardVersionCreatedEventNotification",
    ),
    "v2.commerce.product_catalog.imports.failed": (
        "stripe.events._v2_commerce_product_catalog_imports_failed_event",
        "V2CommerceProductCatalogImportsFailedEventNotification",
    ),
    "v2.commerce.product_catalog.imports.processing": (
        "stripe.events._v2_commerce_product_catalog_imports_processing_event",
        "V2CommerceProductCatalogImportsProcessingEventNotification",
    ),
    "v2.commerce.product_catalog.imports.succeeded": (
        "stripe.events._v2_commerce_product_catalog_imports_succeeded_event",
        "V2CommerceProductCatalogImportsSucceededEventNotification",
    ),
    "v2.commerce.product_catalog.imports.succeeded_with_errors": (
        "stripe.events._v2_commerce_product_catalog_imports_succeeded_with_errors_event",
        "V2CommerceProductCatalogImportsSucceededWithErrorsEventNotification",
    ),
    "v2.core.account.closed": (
        "stripe.events._v2_core_account_closed_event",
        "V2CoreAccountClosedEventNotification",
    ),
    "v2.core.account.connected": (
        "stripe.events._v2_core_account_connected_event",
        "V2CoreAccountConnectedEventNotification",
    ),
    "v2.core.account.created": (
        "stripe.events._v2_core_account_created_event",
        "V2CoreAccountCreatedEventNotification",
    ),
    "v2.core.account.disconnected": (
        "stripe.events._v2_core_account_disconnected_event",
        "V2CoreAccountDisconnectedEventNotification",
    ),
    "v2.core.account[configuration.card_creator].capability_status_updated": (
        "stripe.events._v2_core_account_including_configuration_card_creator_capability_status_updated_event",
        "V2CoreAccountIncludingConfigurationCardCreatorCapabilityStatusUpdatedEventNotification",
    ),
    "v2.core.account[configuration.card_creator].updated": (
        "stripe.events._v2_core_account_including_configuration_card_creator_updated_event",
        "V2CoreAccountIncludingConfigurationCardCreatorUpdatedEventNotification",
    ),
    "v2.core.account[configuration.customer].capability_status_updated": (
        "stripe.events._v2_core_account_including_configuration_customer_capability_status_updated_event",
        "V2CoreAccountIncludingConfigurationCustomerCapabilityStatusUpdatedEventNotification",
    ),
    "v2.core.account[configuration.customer].updated": (
        "stripe.events._v2_core_account_including_configuration_customer_updated_event",
        "V2CoreAccountIncludingConfigurationCustomerUpdatedEventNotification",
    ),
    "v2.core.account[configuration.merchant].capability_status_updated": (
        "stripe.events._v2_core_account_including_configuration_merchant_capability_status_updated_event",
        "V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEventNotification",
    ),
    "v2.core.account[configuration.merchant].updated": (
        "stripe.events._v2_core_account_including_configuration_merchant_updated_event",
        "V2CoreAccountIncludingConfigurationMerchantUpdatedEventNotification",
    ),
    "v2.core.account[configuration.money_manager].capability_status_updated": (
        "stripe.events._v2_core_account_including_configuration_money_manager_capability_status_updated_event",
        "V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEventNotification",
    ),
    "v2.core.account[configuration.money_manager].updated": (
        "stripe.events._v2_core_account_including_configuration_money_manager_updated_event",
        "V2CoreAccountIncludingConfigurationMoneyManagerUpdatedEventNotification",
    ),
    "v2.core.account[configuration.recipient].capability_status_updated": (
        "stripe.events._v2_core_account_including_configuration_recipient_capability_status_updated_event",
        "V2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEventNotification",
    ),
    "v2.core.account[configuration.recipient].updated": (
        "stripe.events._v2_core_account_including_configuration_recipient_updated_event",
        "V2CoreAccountIncludingConfigurationRecipientUpdatedEventNotification",
    ),
    "v2.core.account[defaults].updated": (
        "stripe.events._v2_core_account_including_defaults_updated_event",
        "V2CoreAccountIncludingDefaultsUpdatedEventNotification",
    ),
    "v2.core.account[future_requirements].updated": (
        "stripe.events._v2_core_account_including_future_requirements_updated_event",
        "V2CoreAccountIncludingFutureRequirementsUpdatedEventNotification",
    ),
    "v2.core.account[identity].updated": (
        "stripe.events._v2_core_account_including_identity_updated_event",
        "V2CoreAccountIncludingIdentityUpdatedEventNotification",
    ),
    "v2.core.account[requirements].updated": (
        "stripe.events._v2_core_account_including_requirements_updated_event",
        "V2CoreAccountIncludingRequirementsUpdatedEventNotification",
    ),
    "v2.core.account_link.returned": (
        "stripe.events._v2_core_account_link_returned_event",
        "V2CoreAccountLinkReturnedEventNotification",
    ),
    "v2.core.account_merge.created": (
        "stripe.events._v2_core_account_merge_created_event",
        "V2CoreAccountMergeCreatedEventNotification",
    ),
    "v2.core.account_merge.failed": (
        "stripe.events._v2_core_account_merge_failed_event",
        "V2CoreAccountMergeFailedEventNotification",
    ),
    "v2.core.account_merge.pending": (
        "stripe.events._v2_core_account_merge_pending_event",
        "V2CoreAccountMergePendingEventNotification",
    ),
    "v2.core.account_merge.reverted": (
        "stripe.events._v2_core_account_merge_reverted_event",
        "V2CoreAccountMergeRevertedEventNotification",
    ),
    "v2.core.account_merge.succeeded": (
        "stripe.events._v2_core_account_merge_succeeded_event",
        "V2CoreAccountMergeSucceededEventNotification",
    ),
    "v2.core.account_merge.updated": (
        "stripe.events._v2_core_account_merge_updated_event",
        "V2CoreAccountMergeUpdatedEventNotification",
    ),
    "v2.core.account_person.created": (
        "stripe.events._v2_core_account_person_created_event",
        "V2CoreAccountPersonCreatedEventNotification",
    ),
    "v2.core.account_person.deleted": (
        "stripe.events._v2_core_account_person_deleted_event",
        "V2CoreAccountPersonDeletedEventNotification",
    ),
    "v2.core.account_person.updated": (
        "stripe.events._v2_core_account_person_updated_event",
        "V2CoreAccountPersonUpdatedEventNotification",
    ),
    "v2.core.account_signals.fraudulent_website_ready": (
        "stripe.events._v2_core_account_signals_fraudulent_website_ready_event",
        "V2CoreAccountSignalsFraudulentWebsiteReadyEventNotification",
    ),
    "v2.core.account.updated": (
        "stripe.events._v2_core_account_updated_event",
        "V2CoreAccountUpdatedEventNotification",
    ),
    "v2.core.approval_request.approved": (
        "stripe.events._v2_core_approval_request_approved_event",
        "V2CoreApprovalRequestApprovedEventNotification",
    ),
    "v2.core.approval_request.canceled": (
        "stripe.events._v2_core_approval_request_canceled_event",
        "V2CoreApprovalRequestCanceledEventNotification",
    ),
    "v2.core.approval_request.created": (
        "stripe.events._v2_core_approval_request_created_event",
        "V2CoreApprovalRequestCreatedEventNotification",
    ),
    "v2.core.approval_request.expired": (
        "stripe.events._v2_core_approval_request_expired_event",
        "V2CoreApprovalRequestExpiredEventNotification",
    ),
    "v2.core.approval_request.failed": (
        "stripe.events._v2_core_approval_request_failed_event",
        "V2CoreApprovalRequestFailedEventNotification",
    ),
    "v2.core.approval_request.rejected": (
        "stripe.events._v2_core_approval_request_rejected_event",
        "V2CoreApprovalRequestRejectedEventNotification",
    ),
    "v2.core.approval_request.succeeded": (
        "stripe.events._v2_core_approval_request_succeeded_event",
        "V2CoreApprovalRequestSucceededEventNotification",
    ),
    "v2.core.batch_job.batch_failed": (
        "stripe.events._v2_core_batch_job_batch_failed_event",
        "V2CoreBatchJobBatchFailedEventNotification",
    ),
    "v2.core.batch_job.canceled": (
        "stripe.events._v2_core_batch_job_canceled_event",
        "V2CoreBatchJobCanceledEventNotification",
    ),
    "v2.core.batch_job.completed": (
        "stripe.events._v2_core_batch_job_completed_event",
        "V2CoreBatchJobCompletedEventNotification",
    ),
    "v2.core.batch_job.created": (
        "stripe.events._v2_core_batch_job_created_event",
        "V2CoreBatchJobCreatedEventNotification",
    ),
    "v2.core.batch_job.ready_for_upload": (
        "stripe.events._v2_core_batch_job_ready_for_upload_event",
        "V2CoreBatchJobReadyForUploadEventNotification",
    ),
    "v2.core.batch_job.timeout": (
        "stripe.events._v2_core_batch_job_timeout_event",
        "V2CoreBatchJobTimeoutEventNotification",
    ),
    "v2.core.batch_job.updated": (
        "stripe.events._v2_core_batch_job_updated_event",
        "V2CoreBatchJobUpdatedEventNotification",
    ),
    "v2.core.batch_job.upload_timeout": (
        "stripe.events._v2_core_batch_job_upload_timeout_event",
        "V2CoreBatchJobUploadTimeoutEventNotification",
    ),
    "v2.core.batch_job.validating": (
        "stripe.events._v2_core_batch_job_validating_event",
        "V2CoreBatchJobValidatingEventNotification",
    ),
    "v2.core.batch_job.validation_failed": (
        "stripe.events._v2_core_batch_job_validation_failed_event",
        "V2CoreBatchJobValidationFailedEventNotification",
    ),
    "v2.core.claimable_sandbox.claimed": (
        "stripe.events._v2_core_claimable_sandbox_claimed_event",
        "V2CoreClaimableSandboxClaimedEventNotification",
    ),
    "v2.core.claimable_sandbox.created": (
        "stripe.events._v2_core_claimable_sandbox_created_event",
        "V2CoreClaimableSandboxCreatedEventNotification",
    ),
    "v2.core.claimable_sandbox.expired": (
        "stripe.events._v2_core_claimable_sandbox_expired_event",
        "V2CoreClaimableSandboxExpiredEventNotification",
    ),
    "v2.core.claimable_sandbox.expiring": (
        "stripe.events._v2_core_claimable_sandbox_expiring_event",
        "V2CoreClaimableSandboxExpiringEventNotification",
    ),
    "v2.core.claimable_sandbox.updated": (
        "stripe.events._v2_core_claimable_sandbox_updated_event",
        "V2CoreClaimableSandboxUpdatedEventNotification",
    ),
    "v2.core.event_destination.ping": (
        "stripe.events._v2_core_event_destination_ping_event",
        "V2CoreEventDestinationPingEventNotification",
    ),
    "v2.core.health.api_error.firing": (
        "stripe.events._v2_core_health_api_error_firing_event",
        "V2CoreHealthApiErrorFiringEventNotification",
    ),
    "v2.core.health.api_error.resolved": (
        "stripe.events._v2_core_health_api_error_resolved_event",
        "V2CoreHealthApiErrorResolvedEventNotification",
    ),
    "v2.core.health.api_latency.firing": (
        "stripe.events._v2_core_health_api_latency_firing_event",
        "V2CoreHealthApiLatencyFiringEventNotification",
    ),
    "v2.core.health.api_latency.resolved": (
        "stripe.events._v2_core_health_api_latency_resolved_event",
        "V2CoreHealthApiLatencyResolvedEventNotification",
    ),
    "v2.core.health.authorization_rate_drop.firing": (
        "stripe.events._v2_core_health_authorization_rate_drop_firing_event",
        "V2CoreHealthAuthorizationRateDropFiringEventNotification",
    ),
    "v2.core.health.authorization_rate_drop.resolved": (
        "stripe.events._v2_core_health_authorization_rate_drop_resolved_event",
        "V2CoreHealthAuthorizationRateDropResolvedEventNotification",
    ),
    "v2.core.health.custom_payment_method_adapter_degraded.firing": (
        "stripe.events._v2_core_health_custom_payment_method_adapter_degraded_firing_event",
        "V2CoreHealthCustomPaymentMethodAdapterDegradedFiringEventNotification",
    ),
    "v2.core.health.custom_payment_method_adapter_degraded.resolved": (
        "stripe.events._v2_core_health_custom_payment_method_adapter_degraded_resolved_event",
        "V2CoreHealthCustomPaymentMethodAdapterDegradedResolvedEventNotification",
    ),
    "v2.core.health.elements_error.firing": (
        "stripe.events._v2_core_health_elements_error_firing_event",
        "V2CoreHealthElementsErrorFiringEventNotification",
    ),
    "v2.core.health.elements_error.resolved": (
        "stripe.events._v2_core_health_elements_error_resolved_event",
        "V2CoreHealthElementsErrorResolvedEventNotification",
    ),
    "v2.core.health.event_generation_failure.resolved": (
        "stripe.events._v2_core_health_event_generation_failure_resolved_event",
        "V2CoreHealthEventGenerationFailureResolvedEventNotification",
    ),
    "v2.core.health.fraud_rate.increased": (
        "stripe.events._v2_core_health_fraud_rate_increased_event",
        "V2CoreHealthFraudRateIncreasedEventNotification",
    ),
    "v2.core.health.invoice_count_dropped.firing": (
        "stripe.events._v2_core_health_invoice_count_dropped_firing_event",
        "V2CoreHealthInvoiceCountDroppedFiringEventNotification",
    ),
    "v2.core.health.invoice_count_dropped.resolved": (
        "stripe.events._v2_core_health_invoice_count_dropped_resolved_event",
        "V2CoreHealthInvoiceCountDroppedResolvedEventNotification",
    ),
    "v2.core.health.issuing_authorization_request_errors.firing": (
        "stripe.events._v2_core_health_issuing_authorization_request_errors_firing_event",
        "V2CoreHealthIssuingAuthorizationRequestErrorsFiringEventNotification",
    ),
    "v2.core.health.issuing_authorization_request_errors.resolved": (
        "stripe.events._v2_core_health_issuing_authorization_request_errors_resolved_event",
        "V2CoreHealthIssuingAuthorizationRequestErrorsResolvedEventNotification",
    ),
    "v2.core.health.issuing_authorization_request_timeout.firing": (
        "stripe.events._v2_core_health_issuing_authorization_request_timeout_firing_event",
        "V2CoreHealthIssuingAuthorizationRequestTimeoutFiringEventNotification",
    ),
    "v2.core.health.issuing_authorization_request_timeout.resolved": (
        "stripe.events._v2_core_health_issuing_authorization_request_timeout_resolved_event",
        "V2CoreHealthIssuingAuthorizationRequestTimeoutResolvedEventNotification",
    ),
    "v2.core.health.meter_event_summaries_delayed.firing": (
        "stripe.events._v2_core_health_meter_event_summaries_delayed_firing_event",
        "V2CoreHealthMeterEventSummariesDelayedFiringEventNotification",
    ),
    "v2.core.health.meter_event_summaries_delayed.resolved": (
        "stripe.events._v2_core_health_meter_event_summaries_delayed_resolved_event",
        "V2CoreHealthMeterEventSummariesDelayedResolvedEventNotification",
    ),
    "v2.core.health.metronome_notification_latency.firing": (
        "stripe.events._v2_core_health_metronome_notification_latency_firing_event",
        "V2CoreHealthMetronomeNotificationLatencyFiringEventNotification",
    ),
    "v2.core.health.metronome_notification_latency.resolved": (
        "stripe.events._v2_core_health_metronome_notification_latency_resolved_event",
        "V2CoreHealthMetronomeNotificationLatencyResolvedEventNotification",
    ),
    "v2.core.health.payment_method_error.firing": (
        "stripe.events._v2_core_health_payment_method_error_firing_event",
        "V2CoreHealthPaymentMethodErrorFiringEventNotification",
    ),
    "v2.core.health.payment_method_error.resolved": (
        "stripe.events._v2_core_health_payment_method_error_resolved_event",
        "V2CoreHealthPaymentMethodErrorResolvedEventNotification",
    ),
    "v2.core.health.payment_method_maintenance_window.rescheduled": (
        "stripe.events._v2_core_health_payment_method_maintenance_window_rescheduled_event",
        "V2CoreHealthPaymentMethodMaintenanceWindowRescheduledEventNotification",
    ),
    "v2.core.health.payment_method_maintenance_window.scheduled": (
        "stripe.events._v2_core_health_payment_method_maintenance_window_scheduled_event",
        "V2CoreHealthPaymentMethodMaintenanceWindowScheduledEventNotification",
    ),
    "v2.core.health.sepa_debit_delayed.firing": (
        "stripe.events._v2_core_health_sepa_debit_delayed_firing_event",
        "V2CoreHealthSepaDebitDelayedFiringEventNotification",
    ),
    "v2.core.health.sepa_debit_delayed.resolved": (
        "stripe.events._v2_core_health_sepa_debit_delayed_resolved_event",
        "V2CoreHealthSepaDebitDelayedResolvedEventNotification",
    ),
    "v2.core.health.traffic_volume_drop.firing": (
        "stripe.events._v2_core_health_traffic_volume_drop_firing_event",
        "V2CoreHealthTrafficVolumeDropFiringEventNotification",
    ),
    "v2.core.health.traffic_volume_drop.resolved": (
        "stripe.events._v2_core_health_traffic_volume_drop_resolved_event",
        "V2CoreHealthTrafficVolumeDropResolvedEventNotification",
    ),
    "v2.core.health.webhook_latency.firing": (
        "stripe.events._v2_core_health_webhook_latency_firing_event",
        "V2CoreHealthWebhookLatencyFiringEventNotification",
    ),
    "v2.core.health.webhook_latency.resolved": (
        "stripe.events._v2_core_health_webhook_latency_resolved_event",
        "V2CoreHealthWebhookLatencyResolvedEventNotification",
    ),
    "v2.core.vault.network_token.activated": (
        "stripe.events._v2_core_vault_network_token_activated_event",
        "V2CoreVaultNetworkTokenActivatedEventNotification",
    ),
    "v2.core.vault.network_token.authorization_requirements_changed": (
        "stripe.events._v2_core_vault_network_token_authorization_requirements_changed_event",
        "V2CoreVaultNetworkTokenAuthorizationRequirementsChangedEventNotification",
    ),
    "v2.core.vault.network_token.deactivated": (
        "stripe.events._v2_core_vault_network_token_deactivated_event",
        "V2CoreVaultNetworkTokenDeactivatedEventNotification",
    ),
    "v2.core.vault.network_token.details_updated": (
        "stripe.events._v2_core_vault_network_token_details_updated_event",
        "V2CoreVaultNetworkTokenDetailsUpdatedEventNotification",
    ),
    "v2.core.vault.network_token.suspended": (
        "stripe.events._v2_core_vault_network_token_suspended_event",
        "V2CoreVaultNetworkTokenSuspendedEventNotification",
    ),
    "v2.core.vault.network_token.underlying_card_updated": (
        "stripe.events._v2_core_vault_network_token_underlying_card_updated_event",
        "V2CoreVaultNetworkTokenUnderlyingCardUpdatedEventNotification",
    ),
    "v2.core.vault.outbound_route.created": (
        "stripe.events._v2_core_vault_outbound_route_created_event",
        "V2CoreVaultOutboundRouteCreatedEventNotification",
    ),
    "v2.core.vault.outbound_route.deleted": (
        "stripe.events._v2_core_vault_outbound_route_deleted_event",
        "V2CoreVaultOutboundRouteDeletedEventNotification",
    ),
    "v2.core.vault.outbound_route.updated": (
        "stripe.events._v2_core_vault_outbound_route_updated_event",
        "V2CoreVaultOutboundRouteUpdatedEventNotification",
    ),
    "v2.data.query_run.created": (
        "stripe.events._v2_data_query_run_created_event",
        "V2DataQueryRunCreatedEventNotification",
    ),
    "v2.data.query_run.failed": (
        "stripe.events._v2_data_query_run_failed_event",
        "V2DataQueryRunFailedEventNotification",
    ),
    "v2.data.query_run.succeeded": (
        "stripe.events._v2_data_query_run_succeeded_event",
        "V2DataQueryRunSucceededEventNotification",
    ),
    "v2.data.query_run.updated": (
        "stripe.events._v2_data_query_run_updated_event",
        "V2DataQueryRunUpdatedEventNotification",
    ),
    "v2.data.reporting.query_run.created": (
        "stripe.events._v2_data_reporting_query_run_created_event",
        "V2DataReportingQueryRunCreatedEventNotification",
    ),
    "v2.data.reporting.query_run.failed": (
        "stripe.events._v2_data_reporting_query_run_failed_event",
        "V2DataReportingQueryRunFailedEventNotification",
    ),
    "v2.data.reporting.query_run.succeeded": (
        "stripe.events._v2_data_reporting_query_run_succeeded_event",
        "V2DataReportingQueryRunSucceededEventNotification",
    ),
    "v2.data.reporting.query_run.updated": (
        "stripe.events._v2_data_reporting_query_run_updated_event",
        "V2DataReportingQueryRunUpdatedEventNotification",
    ),
    "v2.data.report_run.created": (
        "stripe.events._v2_data_report_run_created_event",
        "V2DataReportRunCreatedEventNotification",
    ),
    "v2.data.report_run.failed": (
        "stripe.events._v2_data_report_run_failed_event",
        "V2DataReportRunFailedEventNotification",
    ),
    "v2.data.report_run.succeeded": (
        "stripe.events._v2_data_report_run_succeeded_event",
        "V2DataReportRunSucceededEventNotification",
    ),
    "v2.data.report_run.updated": (
        "stripe.events._v2_data_report_run_updated_event",
        "V2DataReportRunUpdatedEventNotification",
    ),
    "v2.extend.extension_run.failed": (
        "stripe.events._v2_extend_extension_run_failed_event",
        "V2ExtendExtensionRunFailedEventNotification",
    ),
    "v2.extend.object_definition.created": (
        "stripe.events._v2_extend_object_definition_created_event",
        "V2ExtendObjectDefinitionCreatedEventNotification",
    ),
    "v2.extend.object_definition_version.created": (
        "stripe.events._v2_extend_object_definition_version_created_event",
        "V2ExtendObjectDefinitionVersionCreatedEventNotification",
    ),
    "v2.extend.workflow_run.failed": (
        "stripe.events._v2_extend_workflow_run_failed_event",
        "V2ExtendWorkflowRunFailedEventNotification",
    ),
    "v2.extend.workflow_run.started": (
        "stripe.events._v2_extend_workflow_run_started_event",
        "V2ExtendWorkflowRunStartedEventNotification",
    ),
    "v2.extend.workflow_run.succeeded": (
        "stripe.events._v2_extend_workflow_run_succeeded_event",
        "V2ExtendWorkflowRunSucceededEventNotification",
    ),
    "v2.iam.api_key.created": (
        "stripe.events._v2_iam_api_key_created_event",
        "V2IamApiKeyCreatedEventNotification",
    ),
    "v2.iam.api_key.default_secret_revealed": (
        "stripe.events._v2_iam_api_key_default_secret_revealed_event",
        "V2IamApiKeyDefaultSecretRevealedEventNotification",
    ),
    "v2.iam.api_key.expired": (
        "stripe.events._v2_iam_api_key_expired_event",
        "V2IamApiKeyExpiredEventNotification",
    ),
    "v2.iam.api_key.permissions_updated": (
        "stripe.events._v2_iam_api_key_permissions_updated_event",
        "V2IamApiKeyPermissionsUpdatedEventNotification",
    ),
    "v2.iam.api_key.rotated": (
        "stripe.events._v2_iam_api_key_rotated_event",
        "V2IamApiKeyRotatedEventNotification",
    ),
    "v2.iam.api_key.updated": (
        "stripe.events._v2_iam_api_key_updated_event",
        "V2IamApiKeyUpdatedEventNotification",
    ),
    "v2.iam.stripe_access_grant.approved": (
        "stripe.events._v2_iam_stripe_access_grant_approved_event",
        "V2IamStripeAccessGrantApprovedEventNotification",
    ),
    "v2.iam.stripe_access_grant.canceled": (
        "stripe.events._v2_iam_stripe_access_grant_canceled_event",
        "V2IamStripeAccessGrantCanceledEventNotification",
    ),
    "v2.iam.stripe_access_grant.denied": (
        "stripe.events._v2_iam_stripe_access_grant_denied_event",
        "V2IamStripeAccessGrantDeniedEventNotification",
    ),
    "v2.iam.stripe_access_grant.removed": (
        "stripe.events._v2_iam_stripe_access_grant_removed_event",
        "V2IamStripeAccessGrantRemovedEventNotification",
    ),
    "v2.iam.stripe_access_grant.requested": (
        "stripe.events._v2_iam_stripe_access_grant_requested_event",
        "V2IamStripeAccessGrantRequestedEventNotification",
    ),
    "v2.iam.stripe_access_grant.updated": (
        "stripe.events._v2_iam_stripe_access_grant_updated_event",
        "V2IamStripeAccessGrantUpdatedEventNotification",
    ),
    "v2.money_management.adjustment.created": (
        "stripe.events._v2_money_management_adjustment_created_event",
        "V2MoneyManagementAdjustmentCreatedEventNotification",
    ),
    "v2.money_management.debit_dispute.failed": (
        "stripe.events._v2_money_management_debit_dispute_failed_event",
        "V2MoneyManagementDebitDisputeFailedEventNotification",
    ),
    "v2.money_management.debit_dispute.submitted": (
        "stripe.events._v2_money_management_debit_dispute_submitted_event",
        "V2MoneyManagementDebitDisputeSubmittedEventNotification",
    ),
    "v2.money_management.debit_dispute.succeeded": (
        "stripe.events._v2_money_management_debit_dispute_succeeded_event",
        "V2MoneyManagementDebitDisputeSucceededEventNotification",
    ),
    "v2.money_management.dispute_adjustment.created": (
        "stripe.events._v2_money_management_dispute_adjustment_created_event",
        "V2MoneyManagementDisputeAdjustmentCreatedEventNotification",
    ),
    "v2.money_management.dispute.created": (
        "stripe.events._v2_money_management_dispute_created_event",
        "V2MoneyManagementDisputeCreatedEventNotification",
    ),
    "v2.money_management.dispute.lost": (
        "stripe.events._v2_money_management_dispute_lost_event",
        "V2MoneyManagementDisputeLostEventNotification",
    ),
    "v2.money_management.dispute.updated": (
        "stripe.events._v2_money_management_dispute_updated_event",
        "V2MoneyManagementDisputeUpdatedEventNotification",
    ),
    "v2.money_management.dispute.won": (
        "stripe.events._v2_money_management_dispute_won_event",
        "V2MoneyManagementDisputeWonEventNotification",
    ),
    "v2.money_management.earned_credit.succeeded": (
        "stripe.events._v2_money_management_earned_credit_succeeded_event",
        "V2MoneyManagementEarnedCreditSucceededEventNotification",
    ),
    "v2.money_management.financial_account.created": (
        "stripe.events._v2_money_management_financial_account_created_event",
        "V2MoneyManagementFinancialAccountCreatedEventNotification",
    ),
    "v2.money_management.financial_account_statement.created": (
        "stripe.events._v2_money_management_financial_account_statement_created_event",
        "V2MoneyManagementFinancialAccountStatementCreatedEventNotification",
    ),
    "v2.money_management.financial_account_statement.restated": (
        "stripe.events._v2_money_management_financial_account_statement_restated_event",
        "V2MoneyManagementFinancialAccountStatementRestatedEventNotification",
    ),
    "v2.money_management.financial_account.updated": (
        "stripe.events._v2_money_management_financial_account_updated_event",
        "V2MoneyManagementFinancialAccountUpdatedEventNotification",
    ),
    "v2.money_management.financial_account.wallet_export.completed": (
        "stripe.events._v2_money_management_financial_account_wallet_export_completed_event",
        "V2MoneyManagementFinancialAccountWalletExportCompletedEventNotification",
    ),
    "v2.money_management.financial_account.wallet_export.pending": (
        "stripe.events._v2_money_management_financial_account_wallet_export_pending_event",
        "V2MoneyManagementFinancialAccountWalletExportPendingEventNotification",
    ),
    "v2.money_management.financial_account.wallet_export.ready": (
        "stripe.events._v2_money_management_financial_account_wallet_export_ready_event",
        "V2MoneyManagementFinancialAccountWalletExportReadyEventNotification",
    ),
    "v2.money_management.financial_address.activated": (
        "stripe.events._v2_money_management_financial_address_activated_event",
        "V2MoneyManagementFinancialAddressActivatedEventNotification",
    ),
    "v2.money_management.financial_address.failed": (
        "stripe.events._v2_money_management_financial_address_failed_event",
        "V2MoneyManagementFinancialAddressFailedEventNotification",
    ),
    "v2.money_management.funding_intent.canceled": (
        "stripe.events._v2_money_management_funding_intent_canceled_event",
        "V2MoneyManagementFundingIntentCanceledEventNotification",
    ),
    "v2.money_management.funding_intent.created": (
        "stripe.events._v2_money_management_funding_intent_created_event",
        "V2MoneyManagementFundingIntentCreatedEventNotification",
    ),
    "v2.money_management.funding_intent.processing": (
        "stripe.events._v2_money_management_funding_intent_processing_event",
        "V2MoneyManagementFundingIntentProcessingEventNotification",
    ),
    "v2.money_management.funding_intent.requires_action": (
        "stripe.events._v2_money_management_funding_intent_requires_action_event",
        "V2MoneyManagementFundingIntentRequiresActionEventNotification",
    ),
    "v2.money_management.funding_intent.requires_confirmation": (
        "stripe.events._v2_money_management_funding_intent_requires_confirmation_event",
        "V2MoneyManagementFundingIntentRequiresConfirmationEventNotification",
    ),
    "v2.money_management.funding_intent.succeeded": (
        "stripe.events._v2_money_management_funding_intent_succeeded_event",
        "V2MoneyManagementFundingIntentSucceededEventNotification",
    ),
    "v2.money_management.funding_intent.updated": (
        "stripe.events._v2_money_management_funding_intent_updated_event",
        "V2MoneyManagementFundingIntentUpdatedEventNotification",
    ),
    "v2.money_management.funding_intent.validating": (
        "stripe.events._v2_money_management_funding_intent_validating_event",
        "V2MoneyManagementFundingIntentValidatingEventNotification",
    ),
    "v2.money_management.inbound_funding.available": (
        "stripe.events._v2_money_management_inbound_funding_available_event",
        "V2MoneyManagementInboundFundingAvailableEventNotification",
    ),
    "v2.money_management.inbound_funding.check_failed": (
        "stripe.events._v2_money_management_inbound_funding_check_failed_event",
        "V2MoneyManagementInboundFundingCheckFailedEventNotification",
    ),
    "v2.money_management.inbound_funding.check_processing": (
        "stripe.events._v2_money_management_inbound_funding_check_processing_event",
        "V2MoneyManagementInboundFundingCheckProcessingEventNotification",
    ),
    "v2.money_management.inbound_funding.check_queued": (
        "stripe.events._v2_money_management_inbound_funding_check_queued_event",
        "V2MoneyManagementInboundFundingCheckQueuedEventNotification",
    ),
    "v2.money_management.inbound_funding.check_returned": (
        "stripe.events._v2_money_management_inbound_funding_check_returned_event",
        "V2MoneyManagementInboundFundingCheckReturnedEventNotification",
    ),
    "v2.money_management.inbound_funding.check_succeeded": (
        "stripe.events._v2_money_management_inbound_funding_check_succeeded_event",
        "V2MoneyManagementInboundFundingCheckSucceededEventNotification",
    ),
    "v2.money_management.inbound_funding.created": (
        "stripe.events._v2_money_management_inbound_funding_created_event",
        "V2MoneyManagementInboundFundingCreatedEventNotification",
    ),
    "v2.money_management.inbound_funding.updated": (
        "stripe.events._v2_money_management_inbound_funding_updated_event",
        "V2MoneyManagementInboundFundingUpdatedEventNotification",
    ),
    "v2.money_management.inbound_transfer.available": (
        "stripe.events._v2_money_management_inbound_transfer_available_event",
        "V2MoneyManagementInboundTransferAvailableEventNotification",
    ),
    "v2.money_management.inbound_transfer.bank_debit_failed": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_failed_event",
        "V2MoneyManagementInboundTransferBankDebitFailedEventNotification",
    ),
    "v2.money_management.inbound_transfer.bank_debit_processing": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_processing_event",
        "V2MoneyManagementInboundTransferBankDebitProcessingEventNotification",
    ),
    "v2.money_management.inbound_transfer.bank_debit_queued": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_queued_event",
        "V2MoneyManagementInboundTransferBankDebitQueuedEventNotification",
    ),
    "v2.money_management.inbound_transfer.bank_debit_returned": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_returned_event",
        "V2MoneyManagementInboundTransferBankDebitReturnedEventNotification",
    ),
    "v2.money_management.inbound_transfer.bank_debit_succeeded": (
        "stripe.events._v2_money_management_inbound_transfer_bank_debit_succeeded_event",
        "V2MoneyManagementInboundTransferBankDebitSucceededEventNotification",
    ),
    "v2.money_management.inbound_transfer_mandate.activated": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_activated_event",
        "V2MoneyManagementInboundTransferMandateActivatedEventNotification",
    ),
    "v2.money_management.inbound_transfer_mandate.created": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_created_event",
        "V2MoneyManagementInboundTransferMandateCreatedEventNotification",
    ),
    "v2.money_management.inbound_transfer_mandate.expired": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_expired_event",
        "V2MoneyManagementInboundTransferMandateExpiredEventNotification",
    ),
    "v2.money_management.inbound_transfer_mandate.refused": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_refused_event",
        "V2MoneyManagementInboundTransferMandateRefusedEventNotification",
    ),
    "v2.money_management.inbound_transfer_mandate.revoked": (
        "stripe.events._v2_money_management_inbound_transfer_mandate_revoked_event",
        "V2MoneyManagementInboundTransferMandateRevokedEventNotification",
    ),
    "v2.money_management.outbound_payment.canceled": (
        "stripe.events._v2_money_management_outbound_payment_canceled_event",
        "V2MoneyManagementOutboundPaymentCanceledEventNotification",
    ),
    "v2.money_management.outbound_payment.created": (
        "stripe.events._v2_money_management_outbound_payment_created_event",
        "V2MoneyManagementOutboundPaymentCreatedEventNotification",
    ),
    "v2.money_management.outbound_payment.failed": (
        "stripe.events._v2_money_management_outbound_payment_failed_event",
        "V2MoneyManagementOutboundPaymentFailedEventNotification",
    ),
    "v2.money_management.outbound_payment.posted": (
        "stripe.events._v2_money_management_outbound_payment_posted_event",
        "V2MoneyManagementOutboundPaymentPostedEventNotification",
    ),
    "v2.money_management.outbound_payment.returned": (
        "stripe.events._v2_money_management_outbound_payment_returned_event",
        "V2MoneyManagementOutboundPaymentReturnedEventNotification",
    ),
    "v2.money_management.outbound_payment.under_review": (
        "stripe.events._v2_money_management_outbound_payment_under_review_event",
        "V2MoneyManagementOutboundPaymentUnderReviewEventNotification",
    ),
    "v2.money_management.outbound_payment.updated": (
        "stripe.events._v2_money_management_outbound_payment_updated_event",
        "V2MoneyManagementOutboundPaymentUpdatedEventNotification",
    ),
    "v2.money_management.outbound_transfer.canceled": (
        "stripe.events._v2_money_management_outbound_transfer_canceled_event",
        "V2MoneyManagementOutboundTransferCanceledEventNotification",
    ),
    "v2.money_management.outbound_transfer.created": (
        "stripe.events._v2_money_management_outbound_transfer_created_event",
        "V2MoneyManagementOutboundTransferCreatedEventNotification",
    ),
    "v2.money_management.outbound_transfer.failed": (
        "stripe.events._v2_money_management_outbound_transfer_failed_event",
        "V2MoneyManagementOutboundTransferFailedEventNotification",
    ),
    "v2.money_management.outbound_transfer.posted": (
        "stripe.events._v2_money_management_outbound_transfer_posted_event",
        "V2MoneyManagementOutboundTransferPostedEventNotification",
    ),
    "v2.money_management.outbound_transfer.returned": (
        "stripe.events._v2_money_management_outbound_transfer_returned_event",
        "V2MoneyManagementOutboundTransferReturnedEventNotification",
    ),
    "v2.money_management.outbound_transfer.under_review": (
        "stripe.events._v2_money_management_outbound_transfer_under_review_event",
        "V2MoneyManagementOutboundTransferUnderReviewEventNotification",
    ),
    "v2.money_management.outbound_transfer.updated": (
        "stripe.events._v2_money_management_outbound_transfer_updated_event",
        "V2MoneyManagementOutboundTransferUpdatedEventNotification",
    ),
    "v2.money_management.payout_intent.canceled": (
        "stripe.events._v2_money_management_payout_intent_canceled_event",
        "V2MoneyManagementPayoutIntentCanceledEventNotification",
    ),
    "v2.money_management.payout_intent.created": (
        "stripe.events._v2_money_management_payout_intent_created_event",
        "V2MoneyManagementPayoutIntentCreatedEventNotification",
    ),
    "v2.money_management.payout_intent.pending": (
        "stripe.events._v2_money_management_payout_intent_pending_event",
        "V2MoneyManagementPayoutIntentPendingEventNotification",
    ),
    "v2.money_management.payout_intent.posted": (
        "stripe.events._v2_money_management_payout_intent_posted_event",
        "V2MoneyManagementPayoutIntentPostedEventNotification",
    ),
    "v2.money_management.payout_intent.processing": (
        "stripe.events._v2_money_management_payout_intent_processing_event",
        "V2MoneyManagementPayoutIntentProcessingEventNotification",
    ),
    "v2.money_management.payout_intent.requires_action": (
        "stripe.events._v2_money_management_payout_intent_requires_action_event",
        "V2MoneyManagementPayoutIntentRequiresActionEventNotification",
    ),
    "v2.money_management.payout_intent.updated": (
        "stripe.events._v2_money_management_payout_intent_updated_event",
        "V2MoneyManagementPayoutIntentUpdatedEventNotification",
    ),
    "v2.money_management.payout_method.created": (
        "stripe.events._v2_money_management_payout_method_created_event",
        "V2MoneyManagementPayoutMethodCreatedEventNotification",
    ),
    "v2.money_management.payout_method.updated": (
        "stripe.events._v2_money_management_payout_method_updated_event",
        "V2MoneyManagementPayoutMethodUpdatedEventNotification",
    ),
    "v2.money_management.received_credit.available": (
        "stripe.events._v2_money_management_received_credit_available_event",
        "V2MoneyManagementReceivedCreditAvailableEventNotification",
    ),
    "v2.money_management.received_credit.failed": (
        "stripe.events._v2_money_management_received_credit_failed_event",
        "V2MoneyManagementReceivedCreditFailedEventNotification",
    ),
    "v2.money_management.received_credit.returned": (
        "stripe.events._v2_money_management_received_credit_returned_event",
        "V2MoneyManagementReceivedCreditReturnedEventNotification",
    ),
    "v2.money_management.received_credit.succeeded": (
        "stripe.events._v2_money_management_received_credit_succeeded_event",
        "V2MoneyManagementReceivedCreditSucceededEventNotification",
    ),
    "v2.money_management.received_debit.canceled": (
        "stripe.events._v2_money_management_received_debit_canceled_event",
        "V2MoneyManagementReceivedDebitCanceledEventNotification",
    ),
    "v2.money_management.received_debit.created": (
        "stripe.events._v2_money_management_received_debit_created_event",
        "V2MoneyManagementReceivedDebitCreatedEventNotification",
    ),
    "v2.money_management.received_debit.failed": (
        "stripe.events._v2_money_management_received_debit_failed_event",
        "V2MoneyManagementReceivedDebitFailedEventNotification",
    ),
    "v2.money_management.received_debit_mandate.canceled": (
        "stripe.events._v2_money_management_received_debit_mandate_canceled_event",
        "V2MoneyManagementReceivedDebitMandateCanceledEventNotification",
    ),
    "v2.money_management.received_debit_mandate.created": (
        "stripe.events._v2_money_management_received_debit_mandate_created_event",
        "V2MoneyManagementReceivedDebitMandateCreatedEventNotification",
    ),
    "v2.money_management.received_debit_mandate.expired": (
        "stripe.events._v2_money_management_received_debit_mandate_expired_event",
        "V2MoneyManagementReceivedDebitMandateExpiredEventNotification",
    ),
    "v2.money_management.received_debit_mandate.pending_cancellation": (
        "stripe.events._v2_money_management_received_debit_mandate_pending_cancellation_event",
        "V2MoneyManagementReceivedDebitMandatePendingCancellationEventNotification",
    ),
    "v2.money_management.received_debit_mandate.updated": (
        "stripe.events._v2_money_management_received_debit_mandate_updated_event",
        "V2MoneyManagementReceivedDebitMandateUpdatedEventNotification",
    ),
    "v2.money_management.received_debit.pending": (
        "stripe.events._v2_money_management_received_debit_pending_event",
        "V2MoneyManagementReceivedDebitPendingEventNotification",
    ),
    "v2.money_management.received_debit.scheduled": (
        "stripe.events._v2_money_management_received_debit_scheduled_event",
        "V2MoneyManagementReceivedDebitScheduledEventNotification",
    ),
    "v2.money_management.received_debit.succeeded": (
        "stripe.events._v2_money_management_received_debit_succeeded_event",
        "V2MoneyManagementReceivedDebitSucceededEventNotification",
    ),
    "v2.money_management.received_debit.updated": (
        "stripe.events._v2_money_management_received_debit_updated_event",
        "V2MoneyManagementReceivedDebitUpdatedEventNotification",
    ),
    "v2.money_management.recipient_verification.created": (
        "stripe.events._v2_money_management_recipient_verification_created_event",
        "V2MoneyManagementRecipientVerificationCreatedEventNotification",
    ),
    "v2.money_management.recipient_verification.updated": (
        "stripe.events._v2_money_management_recipient_verification_updated_event",
        "V2MoneyManagementRecipientVerificationUpdatedEventNotification",
    ),
    "v2.money_management.reward_program.reward_earned": (
        "stripe.events._v2_money_management_reward_program_reward_earned_event",
        "V2MoneyManagementRewardProgramRewardEarnedEventNotification",
    ),
    "v2.money_management.reward_program.reward_reversed": (
        "stripe.events._v2_money_management_reward_program_reward_reversed_event",
        "V2MoneyManagementRewardProgramRewardReversedEventNotification",
    ),
    "v2.money_management.spending_mandate.canceled": (
        "stripe.events._v2_money_management_spending_mandate_canceled_event",
        "V2MoneyManagementSpendingMandateCanceledEventNotification",
    ),
    "v2.money_management.spending_mandate.created": (
        "stripe.events._v2_money_management_spending_mandate_created_event",
        "V2MoneyManagementSpendingMandateCreatedEventNotification",
    ),
    "v2.money_management.spending_mandate.expired": (
        "stripe.events._v2_money_management_spending_mandate_expired_event",
        "V2MoneyManagementSpendingMandateExpiredEventNotification",
    ),
    "v2.money_management.spending_mandate.pending_cancellation": (
        "stripe.events._v2_money_management_spending_mandate_pending_cancellation_event",
        "V2MoneyManagementSpendingMandatePendingCancellationEventNotification",
    ),
    "v2.money_management.spending_mandate.updated": (
        "stripe.events._v2_money_management_spending_mandate_updated_event",
        "V2MoneyManagementSpendingMandateUpdatedEventNotification",
    ),
    "v2.money_management.transaction.created": (
        "stripe.events._v2_money_management_transaction_created_event",
        "V2MoneyManagementTransactionCreatedEventNotification",
    ),
    "v2.money_management.transaction.updated": (
        "stripe.events._v2_money_management_transaction_updated_event",
        "V2MoneyManagementTransactionUpdatedEventNotification",
    ),
    "v2.orchestrated_commerce.agreement.confirmed": (
        "stripe.events._v2_orchestrated_commerce_agreement_confirmed_event",
        "V2OrchestratedCommerceAgreementConfirmedEventNotification",
    ),
    "v2.orchestrated_commerce.agreement.created": (
        "stripe.events._v2_orchestrated_commerce_agreement_created_event",
        "V2OrchestratedCommerceAgreementCreatedEventNotification",
    ),
    "v2.orchestrated_commerce.agreement.partially_confirmed": (
        "stripe.events._v2_orchestrated_commerce_agreement_partially_confirmed_event",
        "V2OrchestratedCommerceAgreementPartiallyConfirmedEventNotification",
    ),
    "v2.orchestrated_commerce.agreement.terminated": (
        "stripe.events._v2_orchestrated_commerce_agreement_terminated_event",
        "V2OrchestratedCommerceAgreementTerminatedEventNotification",
    ),
    "v2.payments.off_session_payment.attempt_failed": (
        "stripe.events._v2_payments_off_session_payment_attempt_failed_event",
        "V2PaymentsOffSessionPaymentAttemptFailedEventNotification",
    ),
    "v2.payments.off_session_payment.attempt_started": (
        "stripe.events._v2_payments_off_session_payment_attempt_started_event",
        "V2PaymentsOffSessionPaymentAttemptStartedEventNotification",
    ),
    "v2.payments.off_session_payment.canceled": (
        "stripe.events._v2_payments_off_session_payment_canceled_event",
        "V2PaymentsOffSessionPaymentCanceledEventNotification",
    ),
    "v2.payments.off_session_payment.created": (
        "stripe.events._v2_payments_off_session_payment_created_event",
        "V2PaymentsOffSessionPaymentCreatedEventNotification",
    ),
    "v2.payments.off_session_payment.failed": (
        "stripe.events._v2_payments_off_session_payment_failed_event",
        "V2PaymentsOffSessionPaymentFailedEventNotification",
    ),
    "v2.payments.off_session_payment.paused": (
        "stripe.events._v2_payments_off_session_payment_paused_event",
        "V2PaymentsOffSessionPaymentPausedEventNotification",
    ),
    "v2.payments.off_session_payment.resumed": (
        "stripe.events._v2_payments_off_session_payment_resumed_event",
        "V2PaymentsOffSessionPaymentResumedEventNotification",
    ),
    "v2.payments.off_session_payment.succeeded": (
        "stripe.events._v2_payments_off_session_payment_succeeded_event",
        "V2PaymentsOffSessionPaymentSucceededEventNotification",
    ),
    "v2.payments.settlement_allocation_intent.canceled": (
        "stripe.events._v2_payments_settlement_allocation_intent_canceled_event",
        "V2PaymentsSettlementAllocationIntentCanceledEventNotification",
    ),
    "v2.payments.settlement_allocation_intent.created": (
        "stripe.events._v2_payments_settlement_allocation_intent_created_event",
        "V2PaymentsSettlementAllocationIntentCreatedEventNotification",
    ),
    "v2.payments.settlement_allocation_intent.errored": (
        "stripe.events._v2_payments_settlement_allocation_intent_errored_event",
        "V2PaymentsSettlementAllocationIntentErroredEventNotification",
    ),
    "v2.payments.settlement_allocation_intent.funds_not_received": (
        "stripe.events._v2_payments_settlement_allocation_intent_funds_not_received_event",
        "V2PaymentsSettlementAllocationIntentFundsNotReceivedEventNotification",
    ),
    "v2.payments.settlement_allocation_intent.matched": (
        "stripe.events._v2_payments_settlement_allocation_intent_matched_event",
        "V2PaymentsSettlementAllocationIntentMatchedEventNotification",
    ),
    "v2.payments.settlement_allocation_intent.not_found": (
        "stripe.events._v2_payments_settlement_allocation_intent_not_found_event",
        "V2PaymentsSettlementAllocationIntentNotFoundEventNotification",
    ),
    "v2.payments.settlement_allocation_intent.settled": (
        "stripe.events._v2_payments_settlement_allocation_intent_settled_event",
        "V2PaymentsSettlementAllocationIntentSettledEventNotification",
    ),
    "v2.payments.settlement_allocation_intent_split.canceled": (
        "stripe.events._v2_payments_settlement_allocation_intent_split_canceled_event",
        "V2PaymentsSettlementAllocationIntentSplitCanceledEventNotification",
    ),
    "v2.payments.settlement_allocation_intent_split.created": (
        "stripe.events._v2_payments_settlement_allocation_intent_split_created_event",
        "V2PaymentsSettlementAllocationIntentSplitCreatedEventNotification",
    ),
    "v2.payments.settlement_allocation_intent_split.settled": (
        "stripe.events._v2_payments_settlement_allocation_intent_split_settled_event",
        "V2PaymentsSettlementAllocationIntentSplitSettledEventNotification",
    ),
    "v2.payments.settlement_allocation_intent.submitted": (
        "stripe.events._v2_payments_settlement_allocation_intent_submitted_event",
        "V2PaymentsSettlementAllocationIntentSubmittedEventNotification",
    ),
    "v2.reporting.report_run.created": (
        "stripe.events._v2_reporting_report_run_created_event",
        "V2ReportingReportRunCreatedEventNotification",
    ),
    "v2.reporting.report_run.failed": (
        "stripe.events._v2_reporting_report_run_failed_event",
        "V2ReportingReportRunFailedEventNotification",
    ),
    "v2.reporting.report_run.succeeded": (
        "stripe.events._v2_reporting_report_run_succeeded_event",
        "V2ReportingReportRunSucceededEventNotification",
    ),
    "v2.reporting.report_run.updated": (
        "stripe.events._v2_reporting_report_run_updated_event",
        "V2ReportingReportRunUpdatedEventNotification",
    ),
    "v2.risk.evaluation_outcome.delinquency_ready": (
        "stripe.events._v2_risk_evaluation_outcome_delinquency_ready_event",
        "V2RiskEvaluationOutcomeDelinquencyReadyEventNotification",
    ),
    "v2.signals.account_evaluation.complete": (
        "stripe.events._v2_signals_account_evaluation_complete_event",
        "V2SignalsAccountEvaluationCompleteEventNotification",
    ),
    "v2.signals.account_signal.customer_risk_ready": (
        "stripe.events._v2_signals_account_signal_customer_risk_ready_event",
        "V2SignalsAccountSignalCustomerRiskReadyEventNotification",
    ),
    "v2.signals.account_signal.fraudulent_merchant_ready": (
        "stripe.events._v2_signals_account_signal_fraudulent_merchant_ready_event",
        "V2SignalsAccountSignalFraudulentMerchantReadyEventNotification",
    ),
    "v2.signals.account_signal.fraudulent_website_ready": (
        "stripe.events._v2_signals_account_signal_fraudulent_website_ready_event",
        "V2SignalsAccountSignalFraudulentWebsiteReadyEventNotification",
    ),
    "v2.signals.account_signal.merchant_delinquency_ready": (
        "stripe.events._v2_signals_account_signal_merchant_delinquency_ready_event",
        "V2SignalsAccountSignalMerchantDelinquencyReadyEventNotification",
    ),
    "v2.signals.account_signal.payment_delinquency_exposure_ready": (
        "stripe.events._v2_signals_account_signal_payment_delinquency_exposure_ready_event",
        "V2SignalsAccountSignalPaymentDelinquencyExposureReadyEventNotification",
    ),
    "v2.signals.payment_retry_evaluation.canceled": (
        "stripe.events._v2_signals_payment_retry_evaluation_canceled_event",
        "V2SignalsPaymentRetryEvaluationCanceledEventNotification",
    ),
    "v2.signals.payment_retry_evaluation.completed": (
        "stripe.events._v2_signals_payment_retry_evaluation_completed_event",
        "V2SignalsPaymentRetryEvaluationCompletedEventNotification",
    ),
    "v2.signals.payment_retry_evaluation.created": (
        "stripe.events._v2_signals_payment_retry_evaluation_created_event",
        "V2SignalsPaymentRetryEvaluationCreatedEventNotification",
    ),
    "v2.signals.payment_retry_evaluation.expired": (
        "stripe.events._v2_signals_payment_retry_evaluation_expired_event",
        "V2SignalsPaymentRetryEvaluationExpiredEventNotification",
    ),
    "v2.signals.payment_retry_evaluations.retry_recommended": (
        "stripe.events._v2_signals_payment_retry_evaluations_retry_recommended_event",
        "V2SignalsPaymentRetryEvaluationsRetryRecommendedEventNotification",
    ),
    "v2.signals.payment_retry_evaluation.updated": (
        "stripe.events._v2_signals_payment_retry_evaluation_updated_event",
        "V2SignalsPaymentRetryEvaluationUpdatedEventNotification",
    ),
}


def get_v2_event_notification_class(type_: str):
    if type_ not in _V2_EVENT_NOTIFICATION_CLASS_LOOKUP:
        return UnknownEventNotification

    import_path, class_name = _V2_EVENT_NOTIFICATION_CLASS_LOOKUP[type_]
    return getattr(
        import_module(import_path),
        class_name,
    )


ALL_EVENT_NOTIFICATIONS = Union[
    "V1AccountApplicationAuthorizedEventNotification",
    "V1AccountApplicationDeauthorizedEventNotification",
    "V1AccountBusinessTypeChangedEventNotification",
    "V1AccountDetailsSubmittedEventNotification",
    "V1AccountExternalAccountCreatedEventNotification",
    "V1AccountExternalAccountDefaultForCurrencyChangedEventNotification",
    "V1AccountExternalAccountDeletedEventNotification",
    "V1AccountExternalAccountErroredEventNotification",
    "V1AccountExternalAccountPayoutMethodAddedEventNotification",
    "V1AccountExternalAccountPayoutMethodRemovedEventNotification",
    "V1AccountExternalAccountTokenizedAccountNumberDeactivatedEventNotification",
    "V1AccountExternalAccountUpdatedEventNotification",
    "V1AccountExternalAccountVerificationFailedEventNotification",
    "V1AccountRequirementsChangedEventNotification",
    "V1AccountSignalsIncludingDelinquencyCreatedEventNotification",
    "V1AccountTosAcceptanceChangedEventNotification",
    "V1AccountUpdatedEventNotification",
    "V1ApplicationFeeCreatedEventNotification",
    "V1ApplicationFeeRefundedEventNotification",
    "V1ApplicationFeeRefundUpdatedEventNotification",
    "V1BalanceAvailableEventNotification",
    "V1BalanceSettingsUpdatedEventNotification",
    "V1BillingAlertTriggeredEventNotification",
    "V1BillingCreditBalanceTransactionCreatedEventNotification",
    "V1BillingCreditGrantCreatedEventNotification",
    "V1BillingCreditGrantExpiresAtChangedEventNotification",
    "V1BillingCreditGrantUpdatedEventNotification",
    "V1BillingCreditGrantVoidedEventNotification",
    "V1BillingMeterCreatedEventNotification",
    "V1BillingMeterDeactivatedEventNotification",
    "V1BillingMeterErrorReportTriggeredEventNotification",
    "V1BillingMeterNoMeterFoundEventNotification",
    "V1BillingMeterReactivatedEventNotification",
    "V1BillingMeterUpdatedEventNotification",
    "V1BillingPortalConfigurationCreatedEventNotification",
    "V1BillingPortalConfigurationDeactivatedEventNotification",
    "V1BillingPortalConfigurationFeaturesChangedEventNotification",
    "V1BillingPortalConfigurationReactivatedEventNotification",
    "V1BillingPortalConfigurationUpdatedEventNotification",
    "V1BillingPortalSessionCreatedEventNotification",
    "V1CapabilityActiveEventNotification",
    "V1CapabilityInactiveEventNotification",
    "V1CapabilityRequirementsChangedEventNotification",
    "V1CapabilityUnrequestedEventNotification",
    "V1CapabilityUpdatedEventNotification",
    "V1CashBalanceFundsAvailableEventNotification",
    "V1ChargeBalanceTransactionCreatedEventNotification",
    "V1ChargeCapturedEventNotification",
    "V1ChargeDisputeAppealNeedsResponseEventNotification",
    "V1ChargeDisputeAppealUnderReviewEventNotification",
    "V1ChargeDisputeClosedEventNotification",
    "V1ChargeDisputeCreatedEventNotification",
    "V1ChargeDisputedEventNotification",
    "V1ChargeDisputeEnhancedEligibilityChangedEventNotification",
    "V1ChargeDisputeEvidenceDueByChangedEventNotification",
    "V1ChargeDisputeFundsReinstatedEventNotification",
    "V1ChargeDisputeFundsWithdrawnEventNotification",
    "V1ChargeDisputeLostEventNotification",
    "V1ChargeDisputeNeedsResponseEventNotification",
    "V1ChargeDisputePreventedEventNotification",
    "V1ChargeDisputeSmartDisputesAvailableEventNotification",
    "V1ChargeDisputeSmartDisputesRequiresEvidenceEventNotification",
    "V1ChargeDisputeSmartDisputesUnavailableEventNotification",
    "V1ChargeDisputeUnderReviewEventNotification",
    "V1ChargeDisputeUpdatedEventNotification",
    "V1ChargeDisputeWarningClosedEventNotification",
    "V1ChargeDisputeWarningNeedsResponseEventNotification",
    "V1ChargeDisputeWarningUnderReviewEventNotification",
    "V1ChargeDisputeWonEventNotification",
    "V1ChargeExpiredEventNotification",
    "V1ChargeFailedEventNotification",
    "V1ChargeFraudDetailsUpdatedEventNotification",
    "V1ChargePendingEventNotification",
    "V1ChargeReauthorizationFailedEventNotification",
    "V1ChargeReauthorizationSucceededEventNotification",
    "V1ChargeRefundedEventNotification",
    "V1ChargeRefundUpdatedEventNotification",
    "V1ChargeSucceededEventNotification",
    "V1ChargeUpdatedEventNotification",
    "V1CheckoutSessionAsyncPaymentFailedEventNotification",
    "V1CheckoutSessionAsyncPaymentSucceededEventNotification",
    "V1CheckoutSessionCompletedEventNotification",
    "V1CheckoutSessionCreatedEventNotification",
    "V1CheckoutSessionExpiredEventNotification",
    "V1ClimateOrderCanceledEventNotification",
    "V1ClimateOrderCreatedEventNotification",
    "V1ClimateOrderDelayedEventNotification",
    "V1ClimateOrderDeliveredEventNotification",
    "V1ClimateOrderProductSubstitutedEventNotification",
    "V1ClimateProductCreatedEventNotification",
    "V1ClimateProductPricingUpdatedEventNotification",
    "V1CouponCreatedEventNotification",
    "V1CouponDeletedEventNotification",
    "V1CouponUpdatedEventNotification",
    "V1CreditNoteCreatedEventNotification",
    "V1CreditNoteUpdatedEventNotification",
    "V1CreditNoteVoidedEventNotification",
    "V1CustomerAddressChangedEventNotification",
    "V1CustomerCashBalanceTransactionCreatedEventNotification",
    "V1CustomerCreatedEventNotification",
    "V1CustomerDefaultSourceChangedEventNotification",
    "V1CustomerDeletedEventNotification",
    "V1CustomerDelinquentEventNotification",
    "V1CustomerDiscountSourceChangedEventNotification",
    "V1CustomerInvoiceSettingsChangedEventNotification",
    "V1CustomerNoLongerDelinquentEventNotification",
    "V1CustomerNoLongerTaxExemptEventNotification",
    "V1CustomerSourceErroredEventNotification",
    "V1CustomerSourceExpirationChangedEventNotification",
    "V1CustomerSourceTokenizedAccountNumberDeactivatedEventNotification",
    "V1CustomerSourceValidatedEventNotification",
    "V1CustomerSourceVerificationFailedEventNotification",
    "V1CustomerSourceVerifiedEventNotification",
    "V1CustomerSubscriptionActiveEventNotification",
    "V1CustomerSubscriptionCancelAtChangedEventNotification",
    "V1CustomerSubscriptionCreatedEventNotification",
    "V1CustomerSubscriptionDefaultPaymentMethodChangedEventNotification",
    "V1CustomerSubscriptionDeletedEventNotification",
    "V1CustomerSubscriptionIncompleteEventNotification",
    "V1CustomerSubscriptionIncompleteExpiredEventNotification",
    "V1CustomerSubscriptionItemAddedEventNotification",
    "V1CustomerSubscriptionItemPriceChangedEventNotification",
    "V1CustomerSubscriptionItemQuantityChangedEventNotification",
    "V1CustomerSubscriptionItemRemovedEventNotification",
    "V1CustomerSubscriptionItemTaxRatesChangedEventNotification",
    "V1CustomerSubscriptionPastDueEventNotification",
    "V1CustomerSubscriptionPausedEventNotification",
    "V1CustomerSubscriptionPendingUpdateAppliedEventNotification",
    "V1CustomerSubscriptionPendingUpdateExpiredEventNotification",
    "V1CustomerSubscriptionResumedEventNotification",
    "V1CustomerSubscriptionTrialEndChangedEventNotification",
    "V1CustomerSubscriptionTrialingEventNotification",
    "V1CustomerSubscriptionTrialWillEndEventNotification",
    "V1CustomerSubscriptionUnpaidEventNotification",
    "V1CustomerSubscriptionUpdatedEventNotification",
    "V1CustomerTaxExemptEventNotification",
    "V1CustomerTaxExemptReverseEventNotification",
    "V1CustomerTaxIdCreatedEventNotification",
    "V1CustomerTaxIdDeletedEventNotification",
    "V1CustomerTaxIdUnavailableEventNotification",
    "V1CustomerTaxIdUnverifiedEventNotification",
    "V1CustomerTaxIdUpdatedEventNotification",
    "V1CustomerTaxIdVerifiedEventNotification",
    "V1CustomerUpdatedEventNotification",
    "V1EntitlementsActiveEntitlementSummaryEntitlementAddedEventNotification",
    "V1EntitlementsActiveEntitlementSummaryEntitlementRemovedEventNotification",
    "V1EntitlementsActiveEntitlementSummaryUpdatedEventNotification",
    "V1FileCreatedEventNotification",
    "V1FinancialConnectionsAccountAccountNumbersUpdatedEventNotification",
    "V1FinancialConnectionsAccountBalanceRefreshFailedEventNotification",
    "V1FinancialConnectionsAccountBalanceRefreshSucceededEventNotification",
    "V1FinancialConnectionsAccountCreatedEventNotification",
    "V1FinancialConnectionsAccountDeactivatedEventNotification",
    "V1FinancialConnectionsAccountDisconnectedEventNotification",
    "V1FinancialConnectionsAccountExpectedDeactivationDateUpdatedEventNotification",
    "V1FinancialConnectionsAccountInferredBalancesRefreshFailedEventNotification",
    "V1FinancialConnectionsAccountInferredBalancesRefreshSucceededEventNotification",
    "V1FinancialConnectionsAccountOwnershipRefreshFailedEventNotification",
    "V1FinancialConnectionsAccountOwnershipRefreshSucceededEventNotification",
    "V1FinancialConnectionsAccountReactivatedEventNotification",
    "V1FinancialConnectionsAccountRefreshedBalanceEventNotification",
    "V1FinancialConnectionsAccountRefreshedOwnershipEventNotification",
    "V1FinancialConnectionsAccountRefreshedTransactionsEventNotification",
    "V1FinancialConnectionsAccountRiskIntelligenceRefreshFailedEventNotification",
    "V1FinancialConnectionsAccountRiskIntelligenceRefreshSucceededEventNotification",
    "V1FinancialConnectionsAccountSupportedPaymentMethodTypesUpdatedEventNotification",
    "V1FinancialConnectionsAccountTransactionsRefreshFailedEventNotification",
    "V1FinancialConnectionsAccountTransactionsRefreshSucceededEventNotification",
    "V1FinancialConnectionsAccountUpcomingAccountNumberExpiryEventNotification",
    "V1FinancialConnectionsAccountUpcomingDeactivationEventNotification",
    "V1IdentityVerificationSessionCanceledEventNotification",
    "V1IdentityVerificationSessionCreatedEventNotification",
    "V1IdentityVerificationSessionProcessingEventNotification",
    "V1IdentityVerificationSessionRedactedEventNotification",
    "V1IdentityVerificationSessionRequiresInputEventNotification",
    "V1IdentityVerificationSessionVerifiedEventNotification",
    "V1InvoiceCreatedEventNotification",
    "V1InvoiceDeletedEventNotification",
    "V1InvoiceDiscountAddedEventNotification",
    "V1InvoiceDiscountRemovedEventNotification",
    "V1InvoiceFinalizationFailedEventNotification",
    "V1InvoiceFinalizedEventNotification",
    "V1InvoiceitemAmountChangedEventNotification",
    "V1InvoiceitemCreatedEventNotification",
    "V1InvoiceitemDeletedEventNotification",
    "V1InvoiceitemDiscountAddedEventNotification",
    "V1InvoiceitemDiscountRemovedEventNotification",
    "V1InvoiceLineItemAddedEventNotification",
    "V1InvoiceLineItemPricingChangedEventNotification",
    "V1InvoiceLineItemQuantityChangedEventNotification",
    "V1InvoiceLineItemRemovedEventNotification",
    "V1InvoiceMarkedUncollectibleEventNotification",
    "V1InvoiceOverdueEventNotification",
    "V1InvoiceOverpaidEventNotification",
    "V1InvoicePaidEventNotification",
    "V1InvoicePaymentActionRequiredEventNotification",
    "V1InvoicePaymentAttemptRequiredEventNotification",
    "V1InvoicePaymentCanceledEventNotification",
    "V1InvoicePaymentFailedEventNotification",
    "V1InvoicePaymentOpenEventNotification",
    "V1InvoicePaymentPaidEventNotification",
    "V1InvoicePaymentSucceededEventNotification",
    "V1InvoiceSentEventNotification",
    "V1InvoiceUpcomingEventNotification",
    "V1InvoiceUpdatedEventNotification",
    "V1InvoiceVoidedEventNotification",
    "V1InvoiceWillBeDueEventNotification",
    "V1IssuingAuthorizationClosedEventNotification",
    "V1IssuingAuthorizationCreatedEventNotification",
    "V1IssuingAuthorizationExpiredEventNotification",
    "V1IssuingAuthorizationRequestEventNotification",
    "V1IssuingAuthorizationReversedEventNotification",
    "V1IssuingAuthorizationUpdatedEventNotification",
    "V1IssuingCardActivatedEventNotification",
    "V1IssuingCardCanceledEventNotification",
    "V1IssuingCardCardDeliveredEventNotification",
    "V1IssuingCardCardDeliveryFailedEventNotification",
    "V1IssuingCardCardReturnedEventNotification",
    "V1IssuingCardCardShippedEventNotification",
    "V1IssuingCardCreatedEventNotification",
    "V1IssuingCardDeactivatedEventNotification",
    "V1IssuingCardholderActivatedEventNotification",
    "V1IssuingCardholderBillingAddressChangedEventNotification",
    "V1IssuingCardholderBlockedEventNotification",
    "V1IssuingCardholderCreatedEventNotification",
    "V1IssuingCardholderDeactivatedEventNotification",
    "V1IssuingCardholderRequirementsChangedEventNotification",
    "V1IssuingCardholderSpendingControlsChangedEventNotification",
    "V1IssuingCardholderUpdatedEventNotification",
    "V1IssuingCardOfflinePinActiveEventNotification",
    "V1IssuingCardOfflinePinBlockedEventNotification",
    "V1IssuingCardOfflinePinUpdatingEventNotification",
    "V1IssuingCardOnlinePinActiveEventNotification",
    "V1IssuingCardOnlinePinBlockedEventNotification",
    "V1IssuingCardReplacedEventNotification",
    "V1IssuingCardUpdatedEventNotification",
    "V1IssuingDisputeClosedEventNotification",
    "V1IssuingDisputeCreatedEventNotification",
    "V1IssuingDisputeExpiredEventNotification",
    "V1IssuingDisputeFundsReinstatedEventNotification",
    "V1IssuingDisputeFundsRescindedEventNotification",
    "V1IssuingDisputeLostEventNotification",
    "V1IssuingDisputeSubmittedEventNotification",
    "V1IssuingDisputeUpdatedEventNotification",
    "V1IssuingDisputeWonEventNotification",
    "V1IssuingPersonalizationDesignActivatedEventNotification",
    "V1IssuingPersonalizationDesignCreatedEventNotification",
    "V1IssuingPersonalizationDesignDeactivatedEventNotification",
    "V1IssuingPersonalizationDesignRejectedEventNotification",
    "V1IssuingPersonalizationDesignUpdatedEventNotification",
    "V1IssuingTokenActivatedEventNotification",
    "V1IssuingTokenCreatedEventNotification",
    "V1IssuingTokenDeletedEventNotification",
    "V1IssuingTokenMigratedEventNotification",
    "V1IssuingTokenSuspendedEventNotification",
    "V1IssuingTokenUpdatedEventNotification",
    "V1IssuingTransactionCreatedEventNotification",
    "V1IssuingTransactionDisputeLinkedEventNotification",
    "V1IssuingTransactionPurchaseDetailsReceiptUpdatedEventNotification",
    "V1IssuingTransactionUpdatedEventNotification",
    "V1MandateActiveEventNotification",
    "V1MandateInactiveEventNotification",
    "V1MandatePendingEventNotification",
    "V1MandateUpdatedEventNotification",
    "V1PaymentAttemptRecordEntryAnomalousGuaranteedEventNotification",
    "V1PaymentAttemptRecordEntryAuthenticatedEventNotification",
    "V1PaymentAttemptRecordEntryAuthorizedEventNotification",
    "V1PaymentAttemptRecordEntryCanceledEventNotification",
    "V1PaymentAttemptRecordEntryCaptureInitiatedEventNotification",
    "V1PaymentAttemptRecordEntryCaptureSettledEventNotification",
    "V1PaymentAttemptRecordEntryFailedEventNotification",
    "V1PaymentAttemptRecordEntryGuaranteedEventNotification",
    "V1PaymentAttemptRecordEntryInitiatedEventNotification",
    "V1PaymentAttemptRecordEntryRefundedEventNotification",
    "V1PaymentAttemptRecordEntryRefundFailedEventNotification",
    "V1PaymentAttemptRecordEntryRefundInitiatedEventNotification",
    "V1PaymentIntentAmountCapturableUpdatedEventNotification",
    "V1PaymentIntentCanceledEventNotification",
    "V1PaymentIntentCreatedEventNotification",
    "V1PaymentIntentPartiallyFundedEventNotification",
    "V1PaymentIntentPaymentFailedEventNotification",
    "V1PaymentIntentProcessingEventNotification",
    "V1PaymentIntentRequiresActionEventNotification",
    "V1PaymentIntentRequiresCaptureEventNotification",
    "V1PaymentIntentRequiresReauthorizationEventNotification",
    "V1PaymentIntentSucceededEventNotification",
    "V1PaymentLinkActivatedEventNotification",
    "V1PaymentLinkCreatedEventNotification",
    "V1PaymentLinkDeactivatedEventNotification",
    "V1PaymentLinkUpdatedEventNotification",
    "V1PaymentMethodAllowRedisplayChangedEventNotification",
    "V1PaymentMethodAttachedEventNotification",
    "V1PaymentMethodAutomaticallyUpdatedEventNotification",
    "V1PaymentMethodCreatedEventNotification",
    "V1PaymentMethodDetachedEventNotification",
    "V1PaymentMethodUpdatedEventNotification",
    "V1PayoutCanceledEventNotification",
    "V1PayoutCreatedEventNotification",
    "V1PayoutFailedEventNotification",
    "V1PayoutInTransitEventNotification",
    "V1PayoutPaidEventNotification",
    "V1PayoutReconciliationCompletedEventNotification",
    "V1PayoutUpdatedEventNotification",
    "V1PersonAddressChangedEventNotification",
    "V1PersonCreatedEventNotification",
    "V1PersonDeletedEventNotification",
    "V1PersonIdNumberChangedEventNotification",
    "V1PersonRelationshipChangedEventNotification",
    "V1PersonRequirementsChangedEventNotification",
    "V1PersonUpdatedEventNotification",
    "V1PlanCreatedEventNotification",
    "V1PlanDeletedEventNotification",
    "V1PlanUpdatedEventNotification",
    "V1PriceActivatedEventNotification",
    "V1PriceCreatedEventNotification",
    "V1PriceDeactivatedEventNotification",
    "V1PriceDeletedEventNotification",
    "V1PriceLookupKeyChangedEventNotification",
    "V1PriceTaxBehaviorChangedEventNotification",
    "V1PriceUpdatedEventNotification",
    "V1ProductActivatedEventNotification",
    "V1ProductCreatedEventNotification",
    "V1ProductDeactivatedEventNotification",
    "V1ProductDefaultPriceChangedEventNotification",
    "V1ProductDeletedEventNotification",
    "V1ProductTaxCodeChangedEventNotification",
    "V1ProductUpdatedEventNotification",
    "V1PromotionCodeCreatedEventNotification",
    "V1PromotionCodeFullyRedeemedEventNotification",
    "V1PromotionCodeUpdatedEventNotification",
    "V1QuoteAcceptedEventNotification",
    "V1QuoteCanceledEventNotification",
    "V1QuoteCreatedEventNotification",
    "V1QuoteFinalizedEventNotification",
    "V1RadarEarlyFraudWarningActionableChangedEventNotification",
    "V1RadarEarlyFraudWarningCreatedEventNotification",
    "V1RadarEarlyFraudWarningUpdatedEventNotification",
    "V1RefundCanceledEventNotification",
    "V1RefundCreatedEventNotification",
    "V1RefundFailedEventNotification",
    "V1RefundPendingEventNotification",
    "V1RefundRequiresActionEventNotification",
    "V1RefundSucceededEventNotification",
    "V1RefundUpdatedEventNotification",
    "V1ReportingReportTypeDataAvailableEventNotification",
    "V1ReserveHoldReleaseScheduleChangedEventNotification",
    "V1ReservePlanPercentChangedEventNotification",
    "V1ReviewApprovedEventNotification",
    "V1ReviewClosedEventNotification",
    "V1ReviewOpenedEventNotification",
    "V1SetupIntentCanceledEventNotification",
    "V1SetupIntentCreatedEventNotification",
    "V1SetupIntentProcessingEventNotification",
    "V1SetupIntentRequiresActionEventNotification",
    "V1SetupIntentRequiresConfirmationEventNotification",
    "V1SetupIntentRequiresPaymentMethodEventNotification",
    "V1SetupIntentSetupFailedEventNotification",
    "V1SetupIntentSucceededEventNotification",
    "V1SigmaScheduledQueryRunCreatedEventNotification",
    "V1SourceCanceledEventNotification",
    "V1SourceChargeableEventNotification",
    "V1SourceConsumedEventNotification",
    "V1SourceFailedEventNotification",
    "V1SourceMandateNotificationPendingEventNotification",
    "V1SourceMandateNotificationSubmittedEventNotification",
    "V1SourceMandateRevokedEventNotification",
    "V1SourcePendingEventNotification",
    "V1SourceRefundAttributesRequiredEventNotification",
    "V1SourceTransactionFailedEventNotification",
    "V1SourceTransactionPendingEventNotification",
    "V1SourceTransactionSucceededEventNotification",
    "V1SubscriptionScheduleAbortedEventNotification",
    "V1SubscriptionScheduleCanceledEventNotification",
    "V1SubscriptionScheduleCompletedEventNotification",
    "V1SubscriptionScheduleCreatedEventNotification",
    "V1SubscriptionScheduleExpiringEventNotification",
    "V1SubscriptionSchedulePhaseAddedEventNotification",
    "V1SubscriptionSchedulePhaseDefaultTaxRatesChangedEventNotification",
    "V1SubscriptionSchedulePhaseEndDateChangedEventNotification",
    "V1SubscriptionSchedulePhaseRemovedEventNotification",
    "V1SubscriptionSchedulePhaseStartedEventNotification",
    "V1SubscriptionSchedulePhaseTrialEndChangedEventNotification",
    "V1SubscriptionScheduleReleasedEventNotification",
    "V1SubscriptionScheduleUpdatedEventNotification",
    "V1TaxRateActivatedEventNotification",
    "V1TaxRateCreatedEventNotification",
    "V1TaxRateDeactivatedEventNotification",
    "V1TaxRateUpdatedEventNotification",
    "V1TaxSettingsActiveEventNotification",
    "V1TaxSettingsPendingEventNotification",
    "V1TaxSettingsUpdatedEventNotification",
    "V1TerminalReaderActionFailedEventNotification",
    "V1TerminalReaderActionSucceededEventNotification",
    "V1TerminalReaderActionUpdatedEventNotification",
    "V1TestHelpersTestClockAdvancingEventNotification",
    "V1TestHelpersTestClockCreatedEventNotification",
    "V1TestHelpersTestClockDeletedEventNotification",
    "V1TestHelpersTestClockInternalFailureEventNotification",
    "V1TestHelpersTestClockReadyEventNotification",
    "V1TopupCanceledEventNotification",
    "V1TopupCreatedEventNotification",
    "V1TopupFailedEventNotification",
    "V1TopupReversedEventNotification",
    "V1TopupSucceededEventNotification",
    "V1TransferCreatedEventNotification",
    "V1TransferReversedEventNotification",
    "V1TransferUpdatedEventNotification",
    "V1TreasuryReceivedDebitFailedEventNotification",
    "V1TreasuryReceivedDebitSucceededEventNotification",
    "V2BillingContractActivatedEventNotification",
    "V2BillingContractCanceledEventNotification",
    "V2BillingContractCollectionBlockedEventNotification",
    "V2BillingContractCollectionCurrentEventNotification",
    "V2BillingContractCollectionPastDueEventNotification",
    "V2BillingContractCollectionUnpaidEventNotification",
    "V2BillingContractCreatedEventNotification",
    "V2BillingContractEndedEventNotification",
    "V2BillingContractTermCreatedEventNotification",
    "V2BillingContractTermDeletedEventNotification",
    "V2BillingContractTermPricingOverrideEndedEventNotification",
    "V2BillingContractTermPricingOverrideStartedEventNotification",
    "V2BillingContractTermRecurringPriceEndedEventNotification",
    "V2BillingContractTermRecurringPriceStartedEventNotification",
    "V2BillingContractTermScheduledFeeServicePeriodEndedEventNotification",
    "V2BillingContractTermScheduledFeeServicePeriodStartedEventNotification",
    "V2BillingContractTermUpdatedEventNotification",
    "V2BillingContractUpdatedEventNotification",
    "V2BillingLicensedItemCreatedEventNotification",
    "V2BillingLicensedItemUpdatedEventNotification",
    "V2BillingLicenseFeeCreatedEventNotification",
    "V2BillingLicenseFeeUpdatedEventNotification",
    "V2BillingLicenseFeeVersionCreatedEventNotification",
    "V2BillingMeteredItemCreatedEventNotification",
    "V2BillingMeteredItemUpdatedEventNotification",
    "V2BillingPricingPlanComponentCreatedEventNotification",
    "V2BillingPricingPlanComponentUpdatedEventNotification",
    "V2BillingPricingPlanCreatedEventNotification",
    "V2BillingPricingPlanSubscriptionCollectionAwaitingCustomerActionEventNotification",
    "V2BillingPricingPlanSubscriptionCollectionCurrentEventNotification",
    "V2BillingPricingPlanSubscriptionCollectionPastDueEventNotification",
    "V2BillingPricingPlanSubscriptionCollectionPausedEventNotification",
    "V2BillingPricingPlanSubscriptionCollectionUnpaidEventNotification",
    "V2BillingPricingPlanSubscriptionServicingActivatedEventNotification",
    "V2BillingPricingPlanSubscriptionServicingCanceledEventNotification",
    "V2BillingPricingPlanSubscriptionServicingPausedEventNotification",
    "V2BillingPricingPlanUpdatedEventNotification",
    "V2BillingPricingPlanVersionCreatedEventNotification",
    "V2BillingRateCardCreatedEventNotification",
    "V2BillingRateCardCustomPricingUnitOverageRateCreatedEventNotification",
    "V2BillingRateCardRateCreatedEventNotification",
    "V2BillingRateCardSubscriptionActivatedEventNotification",
    "V2BillingRateCardSubscriptionCanceledEventNotification",
    "V2BillingRateCardSubscriptionCollectionAwaitingCustomerActionEventNotification",
    "V2BillingRateCardSubscriptionCollectionCurrentEventNotification",
    "V2BillingRateCardSubscriptionCollectionPastDueEventNotification",
    "V2BillingRateCardSubscriptionCollectionPausedEventNotification",
    "V2BillingRateCardSubscriptionCollectionUnpaidEventNotification",
    "V2BillingRateCardSubscriptionServicingActivatedEventNotification",
    "V2BillingRateCardSubscriptionServicingCanceledEventNotification",
    "V2BillingRateCardSubscriptionServicingPausedEventNotification",
    "V2BillingRateCardUpdatedEventNotification",
    "V2BillingRateCardVersionCreatedEventNotification",
    "V2CommerceProductCatalogImportsFailedEventNotification",
    "V2CommerceProductCatalogImportsProcessingEventNotification",
    "V2CommerceProductCatalogImportsSucceededEventNotification",
    "V2CommerceProductCatalogImportsSucceededWithErrorsEventNotification",
    "V2CoreAccountClosedEventNotification",
    "V2CoreAccountConnectedEventNotification",
    "V2CoreAccountCreatedEventNotification",
    "V2CoreAccountDisconnectedEventNotification",
    "V2CoreAccountIncludingConfigurationCardCreatorCapabilityStatusUpdatedEventNotification",
    "V2CoreAccountIncludingConfigurationCardCreatorUpdatedEventNotification",
    "V2CoreAccountIncludingConfigurationCustomerCapabilityStatusUpdatedEventNotification",
    "V2CoreAccountIncludingConfigurationCustomerUpdatedEventNotification",
    "V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEventNotification",
    "V2CoreAccountIncludingConfigurationMerchantUpdatedEventNotification",
    "V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEventNotification",
    "V2CoreAccountIncludingConfigurationMoneyManagerUpdatedEventNotification",
    "V2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEventNotification",
    "V2CoreAccountIncludingConfigurationRecipientUpdatedEventNotification",
    "V2CoreAccountIncludingDefaultsUpdatedEventNotification",
    "V2CoreAccountIncludingFutureRequirementsUpdatedEventNotification",
    "V2CoreAccountIncludingIdentityUpdatedEventNotification",
    "V2CoreAccountIncludingRequirementsUpdatedEventNotification",
    "V2CoreAccountLinkReturnedEventNotification",
    "V2CoreAccountMergeCreatedEventNotification",
    "V2CoreAccountMergeFailedEventNotification",
    "V2CoreAccountMergePendingEventNotification",
    "V2CoreAccountMergeRevertedEventNotification",
    "V2CoreAccountMergeSucceededEventNotification",
    "V2CoreAccountMergeUpdatedEventNotification",
    "V2CoreAccountPersonCreatedEventNotification",
    "V2CoreAccountPersonDeletedEventNotification",
    "V2CoreAccountPersonUpdatedEventNotification",
    "V2CoreAccountSignalsFraudulentWebsiteReadyEventNotification",
    "V2CoreAccountUpdatedEventNotification",
    "V2CoreApprovalRequestApprovedEventNotification",
    "V2CoreApprovalRequestCanceledEventNotification",
    "V2CoreApprovalRequestCreatedEventNotification",
    "V2CoreApprovalRequestExpiredEventNotification",
    "V2CoreApprovalRequestFailedEventNotification",
    "V2CoreApprovalRequestRejectedEventNotification",
    "V2CoreApprovalRequestSucceededEventNotification",
    "V2CoreBatchJobBatchFailedEventNotification",
    "V2CoreBatchJobCanceledEventNotification",
    "V2CoreBatchJobCompletedEventNotification",
    "V2CoreBatchJobCreatedEventNotification",
    "V2CoreBatchJobReadyForUploadEventNotification",
    "V2CoreBatchJobTimeoutEventNotification",
    "V2CoreBatchJobUpdatedEventNotification",
    "V2CoreBatchJobUploadTimeoutEventNotification",
    "V2CoreBatchJobValidatingEventNotification",
    "V2CoreBatchJobValidationFailedEventNotification",
    "V2CoreClaimableSandboxClaimedEventNotification",
    "V2CoreClaimableSandboxCreatedEventNotification",
    "V2CoreClaimableSandboxExpiredEventNotification",
    "V2CoreClaimableSandboxExpiringEventNotification",
    "V2CoreClaimableSandboxUpdatedEventNotification",
    "V2CoreEventDestinationPingEventNotification",
    "V2CoreHealthApiErrorFiringEventNotification",
    "V2CoreHealthApiErrorResolvedEventNotification",
    "V2CoreHealthApiLatencyFiringEventNotification",
    "V2CoreHealthApiLatencyResolvedEventNotification",
    "V2CoreHealthAuthorizationRateDropFiringEventNotification",
    "V2CoreHealthAuthorizationRateDropResolvedEventNotification",
    "V2CoreHealthCustomPaymentMethodAdapterDegradedFiringEventNotification",
    "V2CoreHealthCustomPaymentMethodAdapterDegradedResolvedEventNotification",
    "V2CoreHealthElementsErrorFiringEventNotification",
    "V2CoreHealthElementsErrorResolvedEventNotification",
    "V2CoreHealthEventGenerationFailureResolvedEventNotification",
    "V2CoreHealthFraudRateIncreasedEventNotification",
    "V2CoreHealthInvoiceCountDroppedFiringEventNotification",
    "V2CoreHealthInvoiceCountDroppedResolvedEventNotification",
    "V2CoreHealthIssuingAuthorizationRequestErrorsFiringEventNotification",
    "V2CoreHealthIssuingAuthorizationRequestErrorsResolvedEventNotification",
    "V2CoreHealthIssuingAuthorizationRequestTimeoutFiringEventNotification",
    "V2CoreHealthIssuingAuthorizationRequestTimeoutResolvedEventNotification",
    "V2CoreHealthMeterEventSummariesDelayedFiringEventNotification",
    "V2CoreHealthMeterEventSummariesDelayedResolvedEventNotification",
    "V2CoreHealthMetronomeNotificationLatencyFiringEventNotification",
    "V2CoreHealthMetronomeNotificationLatencyResolvedEventNotification",
    "V2CoreHealthPaymentMethodErrorFiringEventNotification",
    "V2CoreHealthPaymentMethodErrorResolvedEventNotification",
    "V2CoreHealthPaymentMethodMaintenanceWindowRescheduledEventNotification",
    "V2CoreHealthPaymentMethodMaintenanceWindowScheduledEventNotification",
    "V2CoreHealthSepaDebitDelayedFiringEventNotification",
    "V2CoreHealthSepaDebitDelayedResolvedEventNotification",
    "V2CoreHealthTrafficVolumeDropFiringEventNotification",
    "V2CoreHealthTrafficVolumeDropResolvedEventNotification",
    "V2CoreHealthWebhookLatencyFiringEventNotification",
    "V2CoreHealthWebhookLatencyResolvedEventNotification",
    "V2CoreVaultNetworkTokenActivatedEventNotification",
    "V2CoreVaultNetworkTokenAuthorizationRequirementsChangedEventNotification",
    "V2CoreVaultNetworkTokenDeactivatedEventNotification",
    "V2CoreVaultNetworkTokenDetailsUpdatedEventNotification",
    "V2CoreVaultNetworkTokenSuspendedEventNotification",
    "V2CoreVaultNetworkTokenUnderlyingCardUpdatedEventNotification",
    "V2CoreVaultOutboundRouteCreatedEventNotification",
    "V2CoreVaultOutboundRouteDeletedEventNotification",
    "V2CoreVaultOutboundRouteUpdatedEventNotification",
    "V2DataQueryRunCreatedEventNotification",
    "V2DataQueryRunFailedEventNotification",
    "V2DataQueryRunSucceededEventNotification",
    "V2DataQueryRunUpdatedEventNotification",
    "V2DataReportingQueryRunCreatedEventNotification",
    "V2DataReportingQueryRunFailedEventNotification",
    "V2DataReportingQueryRunSucceededEventNotification",
    "V2DataReportingQueryRunUpdatedEventNotification",
    "V2DataReportRunCreatedEventNotification",
    "V2DataReportRunFailedEventNotification",
    "V2DataReportRunSucceededEventNotification",
    "V2DataReportRunUpdatedEventNotification",
    "V2ExtendExtensionRunFailedEventNotification",
    "V2ExtendObjectDefinitionCreatedEventNotification",
    "V2ExtendObjectDefinitionVersionCreatedEventNotification",
    "V2ExtendWorkflowRunFailedEventNotification",
    "V2ExtendWorkflowRunStartedEventNotification",
    "V2ExtendWorkflowRunSucceededEventNotification",
    "V2IamApiKeyCreatedEventNotification",
    "V2IamApiKeyDefaultSecretRevealedEventNotification",
    "V2IamApiKeyExpiredEventNotification",
    "V2IamApiKeyPermissionsUpdatedEventNotification",
    "V2IamApiKeyRotatedEventNotification",
    "V2IamApiKeyUpdatedEventNotification",
    "V2IamStripeAccessGrantApprovedEventNotification",
    "V2IamStripeAccessGrantCanceledEventNotification",
    "V2IamStripeAccessGrantDeniedEventNotification",
    "V2IamStripeAccessGrantRemovedEventNotification",
    "V2IamStripeAccessGrantRequestedEventNotification",
    "V2IamStripeAccessGrantUpdatedEventNotification",
    "V2MoneyManagementAdjustmentCreatedEventNotification",
    "V2MoneyManagementDebitDisputeFailedEventNotification",
    "V2MoneyManagementDebitDisputeSubmittedEventNotification",
    "V2MoneyManagementDebitDisputeSucceededEventNotification",
    "V2MoneyManagementDisputeAdjustmentCreatedEventNotification",
    "V2MoneyManagementDisputeCreatedEventNotification",
    "V2MoneyManagementDisputeLostEventNotification",
    "V2MoneyManagementDisputeUpdatedEventNotification",
    "V2MoneyManagementDisputeWonEventNotification",
    "V2MoneyManagementEarnedCreditSucceededEventNotification",
    "V2MoneyManagementFinancialAccountCreatedEventNotification",
    "V2MoneyManagementFinancialAccountStatementCreatedEventNotification",
    "V2MoneyManagementFinancialAccountStatementRestatedEventNotification",
    "V2MoneyManagementFinancialAccountUpdatedEventNotification",
    "V2MoneyManagementFinancialAccountWalletExportCompletedEventNotification",
    "V2MoneyManagementFinancialAccountWalletExportPendingEventNotification",
    "V2MoneyManagementFinancialAccountWalletExportReadyEventNotification",
    "V2MoneyManagementFinancialAddressActivatedEventNotification",
    "V2MoneyManagementFinancialAddressFailedEventNotification",
    "V2MoneyManagementFundingIntentCanceledEventNotification",
    "V2MoneyManagementFundingIntentCreatedEventNotification",
    "V2MoneyManagementFundingIntentProcessingEventNotification",
    "V2MoneyManagementFundingIntentRequiresActionEventNotification",
    "V2MoneyManagementFundingIntentRequiresConfirmationEventNotification",
    "V2MoneyManagementFundingIntentSucceededEventNotification",
    "V2MoneyManagementFundingIntentUpdatedEventNotification",
    "V2MoneyManagementFundingIntentValidatingEventNotification",
    "V2MoneyManagementInboundFundingAvailableEventNotification",
    "V2MoneyManagementInboundFundingCheckFailedEventNotification",
    "V2MoneyManagementInboundFundingCheckProcessingEventNotification",
    "V2MoneyManagementInboundFundingCheckQueuedEventNotification",
    "V2MoneyManagementInboundFundingCheckReturnedEventNotification",
    "V2MoneyManagementInboundFundingCheckSucceededEventNotification",
    "V2MoneyManagementInboundFundingCreatedEventNotification",
    "V2MoneyManagementInboundFundingUpdatedEventNotification",
    "V2MoneyManagementInboundTransferAvailableEventNotification",
    "V2MoneyManagementInboundTransferBankDebitFailedEventNotification",
    "V2MoneyManagementInboundTransferBankDebitProcessingEventNotification",
    "V2MoneyManagementInboundTransferBankDebitQueuedEventNotification",
    "V2MoneyManagementInboundTransferBankDebitReturnedEventNotification",
    "V2MoneyManagementInboundTransferBankDebitSucceededEventNotification",
    "V2MoneyManagementInboundTransferMandateActivatedEventNotification",
    "V2MoneyManagementInboundTransferMandateCreatedEventNotification",
    "V2MoneyManagementInboundTransferMandateExpiredEventNotification",
    "V2MoneyManagementInboundTransferMandateRefusedEventNotification",
    "V2MoneyManagementInboundTransferMandateRevokedEventNotification",
    "V2MoneyManagementOutboundPaymentCanceledEventNotification",
    "V2MoneyManagementOutboundPaymentCreatedEventNotification",
    "V2MoneyManagementOutboundPaymentFailedEventNotification",
    "V2MoneyManagementOutboundPaymentPostedEventNotification",
    "V2MoneyManagementOutboundPaymentReturnedEventNotification",
    "V2MoneyManagementOutboundPaymentUnderReviewEventNotification",
    "V2MoneyManagementOutboundPaymentUpdatedEventNotification",
    "V2MoneyManagementOutboundTransferCanceledEventNotification",
    "V2MoneyManagementOutboundTransferCreatedEventNotification",
    "V2MoneyManagementOutboundTransferFailedEventNotification",
    "V2MoneyManagementOutboundTransferPostedEventNotification",
    "V2MoneyManagementOutboundTransferReturnedEventNotification",
    "V2MoneyManagementOutboundTransferUnderReviewEventNotification",
    "V2MoneyManagementOutboundTransferUpdatedEventNotification",
    "V2MoneyManagementPayoutIntentCanceledEventNotification",
    "V2MoneyManagementPayoutIntentCreatedEventNotification",
    "V2MoneyManagementPayoutIntentPendingEventNotification",
    "V2MoneyManagementPayoutIntentPostedEventNotification",
    "V2MoneyManagementPayoutIntentProcessingEventNotification",
    "V2MoneyManagementPayoutIntentRequiresActionEventNotification",
    "V2MoneyManagementPayoutIntentUpdatedEventNotification",
    "V2MoneyManagementPayoutMethodCreatedEventNotification",
    "V2MoneyManagementPayoutMethodUpdatedEventNotification",
    "V2MoneyManagementReceivedCreditAvailableEventNotification",
    "V2MoneyManagementReceivedCreditFailedEventNotification",
    "V2MoneyManagementReceivedCreditReturnedEventNotification",
    "V2MoneyManagementReceivedCreditSucceededEventNotification",
    "V2MoneyManagementReceivedDebitCanceledEventNotification",
    "V2MoneyManagementReceivedDebitCreatedEventNotification",
    "V2MoneyManagementReceivedDebitFailedEventNotification",
    "V2MoneyManagementReceivedDebitMandateCanceledEventNotification",
    "V2MoneyManagementReceivedDebitMandateCreatedEventNotification",
    "V2MoneyManagementReceivedDebitMandateExpiredEventNotification",
    "V2MoneyManagementReceivedDebitMandatePendingCancellationEventNotification",
    "V2MoneyManagementReceivedDebitMandateUpdatedEventNotification",
    "V2MoneyManagementReceivedDebitPendingEventNotification",
    "V2MoneyManagementReceivedDebitScheduledEventNotification",
    "V2MoneyManagementReceivedDebitSucceededEventNotification",
    "V2MoneyManagementReceivedDebitUpdatedEventNotification",
    "V2MoneyManagementRecipientVerificationCreatedEventNotification",
    "V2MoneyManagementRecipientVerificationUpdatedEventNotification",
    "V2MoneyManagementRewardProgramRewardEarnedEventNotification",
    "V2MoneyManagementRewardProgramRewardReversedEventNotification",
    "V2MoneyManagementSpendingMandateCanceledEventNotification",
    "V2MoneyManagementSpendingMandateCreatedEventNotification",
    "V2MoneyManagementSpendingMandateExpiredEventNotification",
    "V2MoneyManagementSpendingMandatePendingCancellationEventNotification",
    "V2MoneyManagementSpendingMandateUpdatedEventNotification",
    "V2MoneyManagementTransactionCreatedEventNotification",
    "V2MoneyManagementTransactionUpdatedEventNotification",
    "V2OrchestratedCommerceAgreementConfirmedEventNotification",
    "V2OrchestratedCommerceAgreementCreatedEventNotification",
    "V2OrchestratedCommerceAgreementPartiallyConfirmedEventNotification",
    "V2OrchestratedCommerceAgreementTerminatedEventNotification",
    "V2PaymentsOffSessionPaymentAttemptFailedEventNotification",
    "V2PaymentsOffSessionPaymentAttemptStartedEventNotification",
    "V2PaymentsOffSessionPaymentCanceledEventNotification",
    "V2PaymentsOffSessionPaymentCreatedEventNotification",
    "V2PaymentsOffSessionPaymentFailedEventNotification",
    "V2PaymentsOffSessionPaymentPausedEventNotification",
    "V2PaymentsOffSessionPaymentResumedEventNotification",
    "V2PaymentsOffSessionPaymentSucceededEventNotification",
    "V2PaymentsSettlementAllocationIntentCanceledEventNotification",
    "V2PaymentsSettlementAllocationIntentCreatedEventNotification",
    "V2PaymentsSettlementAllocationIntentErroredEventNotification",
    "V2PaymentsSettlementAllocationIntentFundsNotReceivedEventNotification",
    "V2PaymentsSettlementAllocationIntentMatchedEventNotification",
    "V2PaymentsSettlementAllocationIntentNotFoundEventNotification",
    "V2PaymentsSettlementAllocationIntentSettledEventNotification",
    "V2PaymentsSettlementAllocationIntentSplitCanceledEventNotification",
    "V2PaymentsSettlementAllocationIntentSplitCreatedEventNotification",
    "V2PaymentsSettlementAllocationIntentSplitSettledEventNotification",
    "V2PaymentsSettlementAllocationIntentSubmittedEventNotification",
    "V2ReportingReportRunCreatedEventNotification",
    "V2ReportingReportRunFailedEventNotification",
    "V2ReportingReportRunSucceededEventNotification",
    "V2ReportingReportRunUpdatedEventNotification",
    "V2RiskEvaluationOutcomeDelinquencyReadyEventNotification",
    "V2SignalsAccountEvaluationCompleteEventNotification",
    "V2SignalsAccountSignalCustomerRiskReadyEventNotification",
    "V2SignalsAccountSignalFraudulentMerchantReadyEventNotification",
    "V2SignalsAccountSignalFraudulentWebsiteReadyEventNotification",
    "V2SignalsAccountSignalMerchantDelinquencyReadyEventNotification",
    "V2SignalsAccountSignalPaymentDelinquencyExposureReadyEventNotification",
    "V2SignalsPaymentRetryEvaluationCanceledEventNotification",
    "V2SignalsPaymentRetryEvaluationCompletedEventNotification",
    "V2SignalsPaymentRetryEvaluationCreatedEventNotification",
    "V2SignalsPaymentRetryEvaluationExpiredEventNotification",
    "V2SignalsPaymentRetryEvaluationsRetryRecommendedEventNotification",
    "V2SignalsPaymentRetryEvaluationUpdatedEventNotification",
]

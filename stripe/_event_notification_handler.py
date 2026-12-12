"""
We use a combination of generics and inheritance to construct 4 handler classes with perfect type information while reusing as much code as we can.
Each handler has the methods/signatures that will actually work:

|       | verified                            | unverified                                             |
| ----- | ----------------------------------- | ------------------------------------------------------ |
| sync  | StripeEventNotificationHandler      | StripeEventNotificationHandlerWithoutVerification      |
| async | AsyncStripeEventNotificationHandler | AsyncStripeEventNotificationHandlerWithoutVerification |

A pair of generic variables gives us the following class hierarchy (names edited for brevity):

- _BaseHandler(Generic[CallbackReturn, PreHandleReturn])
    - _SyncHandler(_BaseHandler[None, bool])
        - StripeHandler(_SyncHandler)
        - StripeHandlerWithoutVerification(_SyncHandler)
    - _AsyncHandler(_BaseHandler[None, bool])
        - AsyncStripeHandler(_AsyncHandler)
        - AsyncStripeHandlerWithoutVerification(_AsyncHandler)

Each defines `handle` and `register` methods corresponding to the types it expects
"""

from dataclasses import dataclass
from typing_extensions import TYPE_CHECKING, Awaitable

from typing import (
    Callable,
    Generic,
    List,
    Optional,
    TypeVar,
)

# Import at runtime for isinstance check and type annotations
from stripe.v2.core._event import EventNotification, UnknownEventNotification
from stripe._webhook import WebhookPayload

if TYPE_CHECKING:
    from stripe._stripe_client import StripeClient

    # event-notification-types: The beginning of the section generated from our OpenAPI spec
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
    # event-notification-types: The end of the section generated from our OpenAPI spec

# internal type to represent any EventNotification subclass
EventNotificationChild = TypeVar(
    "EventNotificationChild", bound="EventNotification"
)


@dataclass
class UnhandledNotificationDetails:
    """
    Information about an unhandled event notification to make it easier to respond (and potentially update your integration).
    """

    is_known_event_type: bool
    """
    If true, the unhandled event's type is known to the SDK (i.e., it was successfully deserialized into a specific `EventNotification` subclass).
    """


# The handler base class is generic over what its callbacks return, which lets us reuse base classes for both the sync and async handlers.
CallbackReturn = TypeVar("CallbackReturn")
PreHandleReturn = TypeVar("PreHandleReturn")

_FallbackCallback = Callable[
    [EventNotification, "StripeClient", UnhandledNotificationDetails],
    CallbackReturn,
]

_PreHandleCallback = Callable[
    [EventNotification, "StripeClient"], PreHandleReturn
]

FallbackCallback = _FallbackCallback[None]
"""
Called when no other callback is registered for a given event notification type.
"""

AsyncFallbackCallback = _FallbackCallback[Awaitable[None]]
"""
This async function is called when no other callback is registered for a given event notification type.
"""

PreHandleCallback = _PreHandleCallback[bool]
"""
Called before any of your callbacks are run. Useful for filtering.
"""

AsyncPreHandleCallback = _PreHandleCallback[Awaitable[bool]]
"""
This async function is called before any of your callbacks are run. Useful for filtering.
"""


class _BaseEventNotificationHandler(Generic[CallbackReturn, PreHandleReturn]):
    """
    Shared internal registration machinery for the user-facing event handlers.

    Holds everything that doesn't depend on whether callbacks are awaited; the
    sync and async subclasses below add only the dispatch loop itself.
    """

    def __init__(
        self,
        client: "StripeClient",
        fallback_callback: _FallbackCallback[CallbackReturn],
    ) -> None:
        self._registered_handlers = {}
        self._client = client
        self.fallback_callback = fallback_callback
        # once this is true, adding additional handlers results in an error
        self._has_handled_events = False
        self._pre_handle_callback: Optional[
            _PreHandleCallback[PreHandleReturn]
        ] = None

    def _assert_hasnt_handled(self) -> None:
        """
        Callbacks are expected to be registered on startup, so registering anything after handling an event indicates a bug.
        """
        if self._has_handled_events:
            raise RuntimeError(
                "Cannot register new callbacks after an event has been handled. This is indicative of a bug."
            )

    def pre_handle(
        self, func: _PreHandleCallback[PreHandleReturn]
    ) -> _PreHandleCallback[PreHandleReturn]:
        """
        Registers a function that will be run before any event-specific callbacks. A useful place to store event-agnostic logic, such as logging or checking for [duplicate event deliveries](https://docs.stripe.com/webhooks#handle-duplicate-events).

        Returning `True` causes handling to continue as normal; returning `False` returns from `.handle()` immediately, so neither the registered callback nor the fallback callback are called.
        """
        self._assert_hasnt_handled()
        if self._pre_handle_callback:
            raise ValueError("A pre_handle callback is already registered")

        self._pre_handle_callback = func
        return func

    def _callback_for(self, event_notif: "EventNotification"):
        """
        Returns the callback registered for this event's type, if any.
        """
        return self._registered_handlers.get(event_notif.type)

    def _unhandled_details(
        self, event_notif: "EventNotification"
    ) -> UnhandledNotificationDetails:
        return UnhandledNotificationDetails(
            is_known_event_type=not isinstance(
                event_notif, UnknownEventNotification
            )
        )

    def _register(
        self,
        event_type: str,
        func: "Callable[[EventNotificationChild, StripeClient], CallbackReturn]",
    ) -> None:
        self._assert_hasnt_handled()
        if event_type in self._registered_handlers:
            raise ValueError(
                f'Callback for event type "{event_type}" is already registered'
            )

        self._registered_handlers[event_type] = func

    @property
    def registered_event_types(self) -> List[str]:
        """
        Returns an alphabetized list of all event types that have registered handlers.
        """
        return sorted(self._registered_handlers.keys())

    # event-notification-registration-methods: The beginning of the section generated from our OpenAPI spec
    def on_v1_account_application_authorized(
        self,
        func: "Callable[[V1AccountApplicationAuthorizedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1AccountApplicationAuthorizedEvent` (`v1.account.application.authorized`) event notification.
        """
        self._register(
            "v1.account.application.authorized",
            func,
        )
        return func

    def on_v1_account_application_deauthorized(
        self,
        func: "Callable[[V1AccountApplicationDeauthorizedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1AccountApplicationDeauthorizedEvent` (`v1.account.application.deauthorized`) event notification.
        """
        self._register(
            "v1.account.application.deauthorized",
            func,
        )
        return func

    def on_v1_account_business_type_changed(
        self,
        func: "Callable[[V1AccountBusinessTypeChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1AccountBusinessTypeChangedEvent` (`v1.account.business_type_changed`) event notification.
        """
        self._register(
            "v1.account.business_type_changed",
            func,
        )
        return func

    def on_v1_account_details_submitted(
        self,
        func: "Callable[[V1AccountDetailsSubmittedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1AccountDetailsSubmittedEvent` (`v1.account.details_submitted`) event notification.
        """
        self._register(
            "v1.account.details_submitted",
            func,
        )
        return func

    def on_v1_account_external_account_created(
        self,
        func: "Callable[[V1AccountExternalAccountCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1AccountExternalAccountCreatedEvent` (`v1.account.external_account.created`) event notification.
        """
        self._register(
            "v1.account.external_account.created",
            func,
        )
        return func

    def on_v1_account_external_account_default_for_currency_changed(
        self,
        func: "Callable[[V1AccountExternalAccountDefaultForCurrencyChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1AccountExternalAccountDefaultForCurrencyChangedEvent` (`v1.account.external_account.default_for_currency_changed`) event notification.
        """
        self._register(
            "v1.account.external_account.default_for_currency_changed",
            func,
        )
        return func

    def on_v1_account_external_account_deleted(
        self,
        func: "Callable[[V1AccountExternalAccountDeletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1AccountExternalAccountDeletedEvent` (`v1.account.external_account.deleted`) event notification.
        """
        self._register(
            "v1.account.external_account.deleted",
            func,
        )
        return func

    def on_v1_account_external_account_errored(
        self,
        func: "Callable[[V1AccountExternalAccountErroredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1AccountExternalAccountErroredEvent` (`v1.account.external_account.errored`) event notification.
        """
        self._register(
            "v1.account.external_account.errored",
            func,
        )
        return func

    def on_v1_account_external_account_payout_method_added(
        self,
        func: "Callable[[V1AccountExternalAccountPayoutMethodAddedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1AccountExternalAccountPayoutMethodAddedEvent` (`v1.account.external_account.payout_method_added`) event notification.
        """
        self._register(
            "v1.account.external_account.payout_method_added",
            func,
        )
        return func

    def on_v1_account_external_account_payout_method_removed(
        self,
        func: "Callable[[V1AccountExternalAccountPayoutMethodRemovedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1AccountExternalAccountPayoutMethodRemovedEvent` (`v1.account.external_account.payout_method_removed`) event notification.
        """
        self._register(
            "v1.account.external_account.payout_method_removed",
            func,
        )
        return func

    def on_v1_account_external_account_tokenized_account_number_deactivated(
        self,
        func: "Callable[[V1AccountExternalAccountTokenizedAccountNumberDeactivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent` (`v1.account.external_account.tokenized_account_number_deactivated`) event notification.
        """
        self._register(
            "v1.account.external_account.tokenized_account_number_deactivated",
            func,
        )
        return func

    def on_v1_account_external_account_updated(
        self,
        func: "Callable[[V1AccountExternalAccountUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1AccountExternalAccountUpdatedEvent` (`v1.account.external_account.updated`) event notification.
        """
        self._register(
            "v1.account.external_account.updated",
            func,
        )
        return func

    def on_v1_account_external_account_verification_failed(
        self,
        func: "Callable[[V1AccountExternalAccountVerificationFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1AccountExternalAccountVerificationFailedEvent` (`v1.account.external_account.verification_failed`) event notification.
        """
        self._register(
            "v1.account.external_account.verification_failed",
            func,
        )
        return func

    def on_v1_account_requirements_changed(
        self,
        func: "Callable[[V1AccountRequirementsChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1AccountRequirementsChangedEvent` (`v1.account.requirements_changed`) event notification.
        """
        self._register(
            "v1.account.requirements_changed",
            func,
        )
        return func

    def on_v1_account_signals_including_delinquency_created(
        self,
        func: "Callable[[V1AccountSignalsIncludingDelinquencyCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1AccountSignalsIncludingDelinquencyCreatedEvent` (`v1.account_signals[delinquency].created`) event notification.
        """
        self._register(
            "v1.account_signals[delinquency].created",
            func,
        )
        return func

    def on_v1_account_tos_acceptance_changed(
        self,
        func: "Callable[[V1AccountTosAcceptanceChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1AccountTosAcceptanceChangedEvent` (`v1.account.tos_acceptance_changed`) event notification.
        """
        self._register(
            "v1.account.tos_acceptance_changed",
            func,
        )
        return func

    def on_v1_account_updated(
        self,
        func: "Callable[[V1AccountUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1AccountUpdatedEvent` (`v1.account.updated`) event notification.
        """
        self._register(
            "v1.account.updated",
            func,
        )
        return func

    def on_v1_application_fee_created(
        self,
        func: "Callable[[V1ApplicationFeeCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ApplicationFeeCreatedEvent` (`v1.application_fee.created`) event notification.
        """
        self._register(
            "v1.application_fee.created",
            func,
        )
        return func

    def on_v1_application_fee_refunded(
        self,
        func: "Callable[[V1ApplicationFeeRefundedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ApplicationFeeRefundedEvent` (`v1.application_fee.refunded`) event notification.
        """
        self._register(
            "v1.application_fee.refunded",
            func,
        )
        return func

    def on_v1_application_fee_refund_updated(
        self,
        func: "Callable[[V1ApplicationFeeRefundUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ApplicationFeeRefundUpdatedEvent` (`v1.application_fee.refund.updated`) event notification.
        """
        self._register(
            "v1.application_fee.refund.updated",
            func,
        )
        return func

    def on_v1_balance_available(
        self,
        func: "Callable[[V1BalanceAvailableEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BalanceAvailableEvent` (`v1.balance.available`) event notification.
        """
        self._register(
            "v1.balance.available",
            func,
        )
        return func

    def on_v1_balance_settings_updated(
        self,
        func: "Callable[[V1BalanceSettingsUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BalanceSettingsUpdatedEvent` (`v1.balance_settings.updated`) event notification.
        """
        self._register(
            "v1.balance_settings.updated",
            func,
        )
        return func

    def on_v1_billing_alert_triggered(
        self,
        func: "Callable[[V1BillingAlertTriggeredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingAlertTriggeredEvent` (`v1.billing.alert.triggered`) event notification.
        """
        self._register(
            "v1.billing.alert.triggered",
            func,
        )
        return func

    def on_v1_billing_credit_balance_transaction_created(
        self,
        func: "Callable[[V1BillingCreditBalanceTransactionCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingCreditBalanceTransactionCreatedEvent` (`v1.billing.credit_balance_transaction.created`) event notification.
        """
        self._register(
            "v1.billing.credit_balance_transaction.created",
            func,
        )
        return func

    def on_v1_billing_credit_grant_created(
        self,
        func: "Callable[[V1BillingCreditGrantCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingCreditGrantCreatedEvent` (`v1.billing.credit_grant.created`) event notification.
        """
        self._register(
            "v1.billing.credit_grant.created",
            func,
        )
        return func

    def on_v1_billing_credit_grant_expires_at_changed(
        self,
        func: "Callable[[V1BillingCreditGrantExpiresAtChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingCreditGrantExpiresAtChangedEvent` (`v1.billing.credit_grant.expires_at_changed`) event notification.
        """
        self._register(
            "v1.billing.credit_grant.expires_at_changed",
            func,
        )
        return func

    def on_v1_billing_credit_grant_updated(
        self,
        func: "Callable[[V1BillingCreditGrantUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingCreditGrantUpdatedEvent` (`v1.billing.credit_grant.updated`) event notification.
        """
        self._register(
            "v1.billing.credit_grant.updated",
            func,
        )
        return func

    def on_v1_billing_credit_grant_voided(
        self,
        func: "Callable[[V1BillingCreditGrantVoidedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingCreditGrantVoidedEvent` (`v1.billing.credit_grant.voided`) event notification.
        """
        self._register(
            "v1.billing.credit_grant.voided",
            func,
        )
        return func

    def on_v1_billing_meter_created(
        self,
        func: "Callable[[V1BillingMeterCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingMeterCreatedEvent` (`v1.billing.meter.created`) event notification.
        """
        self._register(
            "v1.billing.meter.created",
            func,
        )
        return func

    def on_v1_billing_meter_deactivated(
        self,
        func: "Callable[[V1BillingMeterDeactivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingMeterDeactivatedEvent` (`v1.billing.meter.deactivated`) event notification.
        """
        self._register(
            "v1.billing.meter.deactivated",
            func,
        )
        return func

    def on_v1_billing_meter_error_report_triggered(
        self,
        func: "Callable[[V1BillingMeterErrorReportTriggeredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingMeterErrorReportTriggeredEvent` (`v1.billing.meter.error_report_triggered`) event notification.
        """
        self._register(
            "v1.billing.meter.error_report_triggered",
            func,
        )
        return func

    def on_v1_billing_meter_no_meter_found(
        self,
        func: "Callable[[V1BillingMeterNoMeterFoundEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingMeterNoMeterFoundEvent` (`v1.billing.meter.no_meter_found`) event notification.
        """
        self._register(
            "v1.billing.meter.no_meter_found",
            func,
        )
        return func

    def on_v1_billing_meter_reactivated(
        self,
        func: "Callable[[V1BillingMeterReactivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingMeterReactivatedEvent` (`v1.billing.meter.reactivated`) event notification.
        """
        self._register(
            "v1.billing.meter.reactivated",
            func,
        )
        return func

    def on_v1_billing_meter_updated(
        self,
        func: "Callable[[V1BillingMeterUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingMeterUpdatedEvent` (`v1.billing.meter.updated`) event notification.
        """
        self._register(
            "v1.billing.meter.updated",
            func,
        )
        return func

    def on_v1_billing_portal_configuration_created(
        self,
        func: "Callable[[V1BillingPortalConfigurationCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingPortalConfigurationCreatedEvent` (`v1.billing_portal.configuration.created`) event notification.
        """
        self._register(
            "v1.billing_portal.configuration.created",
            func,
        )
        return func

    def on_v1_billing_portal_configuration_deactivated(
        self,
        func: "Callable[[V1BillingPortalConfigurationDeactivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingPortalConfigurationDeactivatedEvent` (`v1.billing_portal.configuration.deactivated`) event notification.
        """
        self._register(
            "v1.billing_portal.configuration.deactivated",
            func,
        )
        return func

    def on_v1_billing_portal_configuration_features_changed(
        self,
        func: "Callable[[V1BillingPortalConfigurationFeaturesChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingPortalConfigurationFeaturesChangedEvent` (`v1.billing_portal.configuration.features_changed`) event notification.
        """
        self._register(
            "v1.billing_portal.configuration.features_changed",
            func,
        )
        return func

    def on_v1_billing_portal_configuration_reactivated(
        self,
        func: "Callable[[V1BillingPortalConfigurationReactivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingPortalConfigurationReactivatedEvent` (`v1.billing_portal.configuration.reactivated`) event notification.
        """
        self._register(
            "v1.billing_portal.configuration.reactivated",
            func,
        )
        return func

    def on_v1_billing_portal_configuration_updated(
        self,
        func: "Callable[[V1BillingPortalConfigurationUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingPortalConfigurationUpdatedEvent` (`v1.billing_portal.configuration.updated`) event notification.
        """
        self._register(
            "v1.billing_portal.configuration.updated",
            func,
        )
        return func

    def on_v1_billing_portal_session_created(
        self,
        func: "Callable[[V1BillingPortalSessionCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1BillingPortalSessionCreatedEvent` (`v1.billing_portal.session.created`) event notification.
        """
        self._register(
            "v1.billing_portal.session.created",
            func,
        )
        return func

    def on_v1_capability_active(
        self,
        func: "Callable[[V1CapabilityActiveEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CapabilityActiveEvent` (`v1.capability.active`) event notification.
        """
        self._register(
            "v1.capability.active",
            func,
        )
        return func

    def on_v1_capability_inactive(
        self,
        func: "Callable[[V1CapabilityInactiveEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CapabilityInactiveEvent` (`v1.capability.inactive`) event notification.
        """
        self._register(
            "v1.capability.inactive",
            func,
        )
        return func

    def on_v1_capability_requirements_changed(
        self,
        func: "Callable[[V1CapabilityRequirementsChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CapabilityRequirementsChangedEvent` (`v1.capability.requirements_changed`) event notification.
        """
        self._register(
            "v1.capability.requirements_changed",
            func,
        )
        return func

    def on_v1_capability_unrequested(
        self,
        func: "Callable[[V1CapabilityUnrequestedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CapabilityUnrequestedEvent` (`v1.capability.unrequested`) event notification.
        """
        self._register(
            "v1.capability.unrequested",
            func,
        )
        return func

    def on_v1_capability_updated(
        self,
        func: "Callable[[V1CapabilityUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CapabilityUpdatedEvent` (`v1.capability.updated`) event notification.
        """
        self._register(
            "v1.capability.updated",
            func,
        )
        return func

    def on_v1_cash_balance_funds_available(
        self,
        func: "Callable[[V1CashBalanceFundsAvailableEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CashBalanceFundsAvailableEvent` (`v1.cash_balance.funds_available`) event notification.
        """
        self._register(
            "v1.cash_balance.funds_available",
            func,
        )
        return func

    def on_v1_charge_balance_transaction_created(
        self,
        func: "Callable[[V1ChargeBalanceTransactionCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeBalanceTransactionCreatedEvent` (`v1.charge.balance_transaction_created`) event notification.
        """
        self._register(
            "v1.charge.balance_transaction_created",
            func,
        )
        return func

    def on_v1_charge_captured(
        self,
        func: "Callable[[V1ChargeCapturedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeCapturedEvent` (`v1.charge.captured`) event notification.
        """
        self._register(
            "v1.charge.captured",
            func,
        )
        return func

    def on_v1_charge_dispute_appeal_needs_response(
        self,
        func: "Callable[[V1ChargeDisputeAppealNeedsResponseEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeAppealNeedsResponseEvent` (`v1.charge.dispute.appeal_needs_response`) event notification.
        """
        self._register(
            "v1.charge.dispute.appeal_needs_response",
            func,
        )
        return func

    def on_v1_charge_dispute_appeal_under_review(
        self,
        func: "Callable[[V1ChargeDisputeAppealUnderReviewEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeAppealUnderReviewEvent` (`v1.charge.dispute.appeal_under_review`) event notification.
        """
        self._register(
            "v1.charge.dispute.appeal_under_review",
            func,
        )
        return func

    def on_v1_charge_dispute_closed(
        self,
        func: "Callable[[V1ChargeDisputeClosedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeClosedEvent` (`v1.charge.dispute.closed`) event notification.
        """
        self._register(
            "v1.charge.dispute.closed",
            func,
        )
        return func

    def on_v1_charge_dispute_created(
        self,
        func: "Callable[[V1ChargeDisputeCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeCreatedEvent` (`v1.charge.dispute.created`) event notification.
        """
        self._register(
            "v1.charge.dispute.created",
            func,
        )
        return func

    def on_v1_charge_disputed(
        self,
        func: "Callable[[V1ChargeDisputedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputedEvent` (`v1.charge.disputed`) event notification.
        """
        self._register(
            "v1.charge.disputed",
            func,
        )
        return func

    def on_v1_charge_dispute_enhanced_eligibility_changed(
        self,
        func: "Callable[[V1ChargeDisputeEnhancedEligibilityChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeEnhancedEligibilityChangedEvent` (`v1.charge.dispute.enhanced_eligibility_changed`) event notification.
        """
        self._register(
            "v1.charge.dispute.enhanced_eligibility_changed",
            func,
        )
        return func

    def on_v1_charge_dispute_evidence_due_by_changed(
        self,
        func: "Callable[[V1ChargeDisputeEvidenceDueByChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeEvidenceDueByChangedEvent` (`v1.charge.dispute.evidence_due_by_changed`) event notification.
        """
        self._register(
            "v1.charge.dispute.evidence_due_by_changed",
            func,
        )
        return func

    def on_v1_charge_dispute_funds_reinstated(
        self,
        func: "Callable[[V1ChargeDisputeFundsReinstatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeFundsReinstatedEvent` (`v1.charge.dispute.funds_reinstated`) event notification.
        """
        self._register(
            "v1.charge.dispute.funds_reinstated",
            func,
        )
        return func

    def on_v1_charge_dispute_funds_withdrawn(
        self,
        func: "Callable[[V1ChargeDisputeFundsWithdrawnEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeFundsWithdrawnEvent` (`v1.charge.dispute.funds_withdrawn`) event notification.
        """
        self._register(
            "v1.charge.dispute.funds_withdrawn",
            func,
        )
        return func

    def on_v1_charge_dispute_lost(
        self,
        func: "Callable[[V1ChargeDisputeLostEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeLostEvent` (`v1.charge.dispute.lost`) event notification.
        """
        self._register(
            "v1.charge.dispute.lost",
            func,
        )
        return func

    def on_v1_charge_dispute_needs_response(
        self,
        func: "Callable[[V1ChargeDisputeNeedsResponseEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeNeedsResponseEvent` (`v1.charge.dispute.needs_response`) event notification.
        """
        self._register(
            "v1.charge.dispute.needs_response",
            func,
        )
        return func

    def on_v1_charge_dispute_prevented(
        self,
        func: "Callable[[V1ChargeDisputePreventedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputePreventedEvent` (`v1.charge.dispute.prevented`) event notification.
        """
        self._register(
            "v1.charge.dispute.prevented",
            func,
        )
        return func

    def on_v1_charge_dispute_smart_disputes_available(
        self,
        func: "Callable[[V1ChargeDisputeSmartDisputesAvailableEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeSmartDisputesAvailableEvent` (`v1.charge.dispute.smart_disputes_available`) event notification.
        """
        self._register(
            "v1.charge.dispute.smart_disputes_available",
            func,
        )
        return func

    def on_v1_charge_dispute_smart_disputes_requires_evidence(
        self,
        func: "Callable[[V1ChargeDisputeSmartDisputesRequiresEvidenceEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeSmartDisputesRequiresEvidenceEvent` (`v1.charge.dispute.smart_disputes_requires_evidence`) event notification.
        """
        self._register(
            "v1.charge.dispute.smart_disputes_requires_evidence",
            func,
        )
        return func

    def on_v1_charge_dispute_smart_disputes_unavailable(
        self,
        func: "Callable[[V1ChargeDisputeSmartDisputesUnavailableEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeSmartDisputesUnavailableEvent` (`v1.charge.dispute.smart_disputes_unavailable`) event notification.
        """
        self._register(
            "v1.charge.dispute.smart_disputes_unavailable",
            func,
        )
        return func

    def on_v1_charge_dispute_under_review(
        self,
        func: "Callable[[V1ChargeDisputeUnderReviewEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeUnderReviewEvent` (`v1.charge.dispute.under_review`) event notification.
        """
        self._register(
            "v1.charge.dispute.under_review",
            func,
        )
        return func

    def on_v1_charge_dispute_updated(
        self,
        func: "Callable[[V1ChargeDisputeUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeUpdatedEvent` (`v1.charge.dispute.updated`) event notification.
        """
        self._register(
            "v1.charge.dispute.updated",
            func,
        )
        return func

    def on_v1_charge_dispute_warning_closed(
        self,
        func: "Callable[[V1ChargeDisputeWarningClosedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeWarningClosedEvent` (`v1.charge.dispute.warning_closed`) event notification.
        """
        self._register(
            "v1.charge.dispute.warning_closed",
            func,
        )
        return func

    def on_v1_charge_dispute_warning_needs_response(
        self,
        func: "Callable[[V1ChargeDisputeWarningNeedsResponseEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeWarningNeedsResponseEvent` (`v1.charge.dispute.warning_needs_response`) event notification.
        """
        self._register(
            "v1.charge.dispute.warning_needs_response",
            func,
        )
        return func

    def on_v1_charge_dispute_warning_under_review(
        self,
        func: "Callable[[V1ChargeDisputeWarningUnderReviewEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeWarningUnderReviewEvent` (`v1.charge.dispute.warning_under_review`) event notification.
        """
        self._register(
            "v1.charge.dispute.warning_under_review",
            func,
        )
        return func

    def on_v1_charge_dispute_won(
        self,
        func: "Callable[[V1ChargeDisputeWonEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeDisputeWonEvent` (`v1.charge.dispute.won`) event notification.
        """
        self._register(
            "v1.charge.dispute.won",
            func,
        )
        return func

    def on_v1_charge_expired(
        self,
        func: "Callable[[V1ChargeExpiredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeExpiredEvent` (`v1.charge.expired`) event notification.
        """
        self._register(
            "v1.charge.expired",
            func,
        )
        return func

    def on_v1_charge_failed(
        self,
        func: "Callable[[V1ChargeFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeFailedEvent` (`v1.charge.failed`) event notification.
        """
        self._register(
            "v1.charge.failed",
            func,
        )
        return func

    def on_v1_charge_fraud_details_updated(
        self,
        func: "Callable[[V1ChargeFraudDetailsUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeFraudDetailsUpdatedEvent` (`v1.charge.fraud_details_updated`) event notification.
        """
        self._register(
            "v1.charge.fraud_details_updated",
            func,
        )
        return func

    def on_v1_charge_pending(
        self,
        func: "Callable[[V1ChargePendingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargePendingEvent` (`v1.charge.pending`) event notification.
        """
        self._register(
            "v1.charge.pending",
            func,
        )
        return func

    def on_v1_charge_reauthorization_failed(
        self,
        func: "Callable[[V1ChargeReauthorizationFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeReauthorizationFailedEvent` (`v1.charge.reauthorization_failed`) event notification.
        """
        self._register(
            "v1.charge.reauthorization_failed",
            func,
        )
        return func

    def on_v1_charge_reauthorization_succeeded(
        self,
        func: "Callable[[V1ChargeReauthorizationSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeReauthorizationSucceededEvent` (`v1.charge.reauthorization_succeeded`) event notification.
        """
        self._register(
            "v1.charge.reauthorization_succeeded",
            func,
        )
        return func

    def on_v1_charge_refunded(
        self,
        func: "Callable[[V1ChargeRefundedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeRefundedEvent` (`v1.charge.refunded`) event notification.
        """
        self._register(
            "v1.charge.refunded",
            func,
        )
        return func

    def on_v1_charge_refund_updated(
        self,
        func: "Callable[[V1ChargeRefundUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeRefundUpdatedEvent` (`v1.charge.refund.updated`) event notification.
        """
        self._register(
            "v1.charge.refund.updated",
            func,
        )
        return func

    def on_v1_charge_succeeded(
        self,
        func: "Callable[[V1ChargeSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeSucceededEvent` (`v1.charge.succeeded`) event notification.
        """
        self._register(
            "v1.charge.succeeded",
            func,
        )
        return func

    def on_v1_charge_updated(
        self,
        func: "Callable[[V1ChargeUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ChargeUpdatedEvent` (`v1.charge.updated`) event notification.
        """
        self._register(
            "v1.charge.updated",
            func,
        )
        return func

    def on_v1_checkout_session_async_payment_failed(
        self,
        func: "Callable[[V1CheckoutSessionAsyncPaymentFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CheckoutSessionAsyncPaymentFailedEvent` (`v1.checkout.session.async_payment_failed`) event notification.
        """
        self._register(
            "v1.checkout.session.async_payment_failed",
            func,
        )
        return func

    def on_v1_checkout_session_async_payment_succeeded(
        self,
        func: "Callable[[V1CheckoutSessionAsyncPaymentSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CheckoutSessionAsyncPaymentSucceededEvent` (`v1.checkout.session.async_payment_succeeded`) event notification.
        """
        self._register(
            "v1.checkout.session.async_payment_succeeded",
            func,
        )
        return func

    def on_v1_checkout_session_completed(
        self,
        func: "Callable[[V1CheckoutSessionCompletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CheckoutSessionCompletedEvent` (`v1.checkout.session.completed`) event notification.
        """
        self._register(
            "v1.checkout.session.completed",
            func,
        )
        return func

    def on_v1_checkout_session_created(
        self,
        func: "Callable[[V1CheckoutSessionCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CheckoutSessionCreatedEvent` (`v1.checkout.session.created`) event notification.
        """
        self._register(
            "v1.checkout.session.created",
            func,
        )
        return func

    def on_v1_checkout_session_expired(
        self,
        func: "Callable[[V1CheckoutSessionExpiredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CheckoutSessionExpiredEvent` (`v1.checkout.session.expired`) event notification.
        """
        self._register(
            "v1.checkout.session.expired",
            func,
        )
        return func

    def on_v1_climate_order_canceled(
        self,
        func: "Callable[[V1ClimateOrderCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ClimateOrderCanceledEvent` (`v1.climate.order.canceled`) event notification.
        """
        self._register(
            "v1.climate.order.canceled",
            func,
        )
        return func

    def on_v1_climate_order_created(
        self,
        func: "Callable[[V1ClimateOrderCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ClimateOrderCreatedEvent` (`v1.climate.order.created`) event notification.
        """
        self._register(
            "v1.climate.order.created",
            func,
        )
        return func

    def on_v1_climate_order_delayed(
        self,
        func: "Callable[[V1ClimateOrderDelayedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ClimateOrderDelayedEvent` (`v1.climate.order.delayed`) event notification.
        """
        self._register(
            "v1.climate.order.delayed",
            func,
        )
        return func

    def on_v1_climate_order_delivered(
        self,
        func: "Callable[[V1ClimateOrderDeliveredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ClimateOrderDeliveredEvent` (`v1.climate.order.delivered`) event notification.
        """
        self._register(
            "v1.climate.order.delivered",
            func,
        )
        return func

    def on_v1_climate_order_product_substituted(
        self,
        func: "Callable[[V1ClimateOrderProductSubstitutedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ClimateOrderProductSubstitutedEvent` (`v1.climate.order.product_substituted`) event notification.
        """
        self._register(
            "v1.climate.order.product_substituted",
            func,
        )
        return func

    def on_v1_climate_product_created(
        self,
        func: "Callable[[V1ClimateProductCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ClimateProductCreatedEvent` (`v1.climate.product.created`) event notification.
        """
        self._register(
            "v1.climate.product.created",
            func,
        )
        return func

    def on_v1_climate_product_pricing_updated(
        self,
        func: "Callable[[V1ClimateProductPricingUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ClimateProductPricingUpdatedEvent` (`v1.climate.product.pricing_updated`) event notification.
        """
        self._register(
            "v1.climate.product.pricing_updated",
            func,
        )
        return func

    def on_v1_coupon_created(
        self,
        func: "Callable[[V1CouponCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CouponCreatedEvent` (`v1.coupon.created`) event notification.
        """
        self._register(
            "v1.coupon.created",
            func,
        )
        return func

    def on_v1_coupon_deleted(
        self,
        func: "Callable[[V1CouponDeletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CouponDeletedEvent` (`v1.coupon.deleted`) event notification.
        """
        self._register(
            "v1.coupon.deleted",
            func,
        )
        return func

    def on_v1_coupon_updated(
        self,
        func: "Callable[[V1CouponUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CouponUpdatedEvent` (`v1.coupon.updated`) event notification.
        """
        self._register(
            "v1.coupon.updated",
            func,
        )
        return func

    def on_v1_credit_note_created(
        self,
        func: "Callable[[V1CreditNoteCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CreditNoteCreatedEvent` (`v1.credit_note.created`) event notification.
        """
        self._register(
            "v1.credit_note.created",
            func,
        )
        return func

    def on_v1_credit_note_updated(
        self,
        func: "Callable[[V1CreditNoteUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CreditNoteUpdatedEvent` (`v1.credit_note.updated`) event notification.
        """
        self._register(
            "v1.credit_note.updated",
            func,
        )
        return func

    def on_v1_credit_note_voided(
        self,
        func: "Callable[[V1CreditNoteVoidedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CreditNoteVoidedEvent` (`v1.credit_note.voided`) event notification.
        """
        self._register(
            "v1.credit_note.voided",
            func,
        )
        return func

    def on_v1_customer_address_changed(
        self,
        func: "Callable[[V1CustomerAddressChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerAddressChangedEvent` (`v1.customer.address_changed`) event notification.
        """
        self._register(
            "v1.customer.address_changed",
            func,
        )
        return func

    def on_v1_customer_cash_balance_transaction_created(
        self,
        func: "Callable[[V1CustomerCashBalanceTransactionCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerCashBalanceTransactionCreatedEvent` (`v1.customer_cash_balance_transaction.created`) event notification.
        """
        self._register(
            "v1.customer_cash_balance_transaction.created",
            func,
        )
        return func

    def on_v1_customer_created(
        self,
        func: "Callable[[V1CustomerCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerCreatedEvent` (`v1.customer.created`) event notification.
        """
        self._register(
            "v1.customer.created",
            func,
        )
        return func

    def on_v1_customer_default_source_changed(
        self,
        func: "Callable[[V1CustomerDefaultSourceChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerDefaultSourceChangedEvent` (`v1.customer.default_source_changed`) event notification.
        """
        self._register(
            "v1.customer.default_source_changed",
            func,
        )
        return func

    def on_v1_customer_deleted(
        self,
        func: "Callable[[V1CustomerDeletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerDeletedEvent` (`v1.customer.deleted`) event notification.
        """
        self._register(
            "v1.customer.deleted",
            func,
        )
        return func

    def on_v1_customer_delinquent(
        self,
        func: "Callable[[V1CustomerDelinquentEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerDelinquentEvent` (`v1.customer.delinquent`) event notification.
        """
        self._register(
            "v1.customer.delinquent",
            func,
        )
        return func

    def on_v1_customer_discount_source_changed(
        self,
        func: "Callable[[V1CustomerDiscountSourceChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerDiscountSourceChangedEvent` (`v1.customer.discount.source_changed`) event notification.
        """
        self._register(
            "v1.customer.discount.source_changed",
            func,
        )
        return func

    def on_v1_customer_invoice_settings_changed(
        self,
        func: "Callable[[V1CustomerInvoiceSettingsChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerInvoiceSettingsChangedEvent` (`v1.customer.invoice_settings_changed`) event notification.
        """
        self._register(
            "v1.customer.invoice_settings_changed",
            func,
        )
        return func

    def on_v1_customer_no_longer_delinquent(
        self,
        func: "Callable[[V1CustomerNoLongerDelinquentEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerNoLongerDelinquentEvent` (`v1.customer.no_longer_delinquent`) event notification.
        """
        self._register(
            "v1.customer.no_longer_delinquent",
            func,
        )
        return func

    def on_v1_customer_no_longer_tax_exempt(
        self,
        func: "Callable[[V1CustomerNoLongerTaxExemptEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerNoLongerTaxExemptEvent` (`v1.customer.no_longer_tax_exempt`) event notification.
        """
        self._register(
            "v1.customer.no_longer_tax_exempt",
            func,
        )
        return func

    def on_v1_customer_source_errored(
        self,
        func: "Callable[[V1CustomerSourceErroredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSourceErroredEvent` (`v1.customer.source.errored`) event notification.
        """
        self._register(
            "v1.customer.source.errored",
            func,
        )
        return func

    def on_v1_customer_source_expiration_changed(
        self,
        func: "Callable[[V1CustomerSourceExpirationChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSourceExpirationChangedEvent` (`v1.customer.source.expiration_changed`) event notification.
        """
        self._register(
            "v1.customer.source.expiration_changed",
            func,
        )
        return func

    def on_v1_customer_source_tokenized_account_number_deactivated(
        self,
        func: "Callable[[V1CustomerSourceTokenizedAccountNumberDeactivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSourceTokenizedAccountNumberDeactivatedEvent` (`v1.customer.source.tokenized_account_number_deactivated`) event notification.
        """
        self._register(
            "v1.customer.source.tokenized_account_number_deactivated",
            func,
        )
        return func

    def on_v1_customer_source_validated(
        self,
        func: "Callable[[V1CustomerSourceValidatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSourceValidatedEvent` (`v1.customer.source.validated`) event notification.
        """
        self._register(
            "v1.customer.source.validated",
            func,
        )
        return func

    def on_v1_customer_source_verification_failed(
        self,
        func: "Callable[[V1CustomerSourceVerificationFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSourceVerificationFailedEvent` (`v1.customer.source.verification_failed`) event notification.
        """
        self._register(
            "v1.customer.source.verification_failed",
            func,
        )
        return func

    def on_v1_customer_source_verified(
        self,
        func: "Callable[[V1CustomerSourceVerifiedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSourceVerifiedEvent` (`v1.customer.source.verified`) event notification.
        """
        self._register(
            "v1.customer.source.verified",
            func,
        )
        return func

    def on_v1_customer_subscription_active(
        self,
        func: "Callable[[V1CustomerSubscriptionActiveEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionActiveEvent` (`v1.customer.subscription.active`) event notification.
        """
        self._register(
            "v1.customer.subscription.active",
            func,
        )
        return func

    def on_v1_customer_subscription_cancel_at_changed(
        self,
        func: "Callable[[V1CustomerSubscriptionCancelAtChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionCancelAtChangedEvent` (`v1.customer.subscription.cancel_at_changed`) event notification.
        """
        self._register(
            "v1.customer.subscription.cancel_at_changed",
            func,
        )
        return func

    def on_v1_customer_subscription_created(
        self,
        func: "Callable[[V1CustomerSubscriptionCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionCreatedEvent` (`v1.customer.subscription.created`) event notification.
        """
        self._register(
            "v1.customer.subscription.created",
            func,
        )
        return func

    def on_v1_customer_subscription_default_payment_method_changed(
        self,
        func: "Callable[[V1CustomerSubscriptionDefaultPaymentMethodChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionDefaultPaymentMethodChangedEvent` (`v1.customer.subscription.default_payment_method_changed`) event notification.
        """
        self._register(
            "v1.customer.subscription.default_payment_method_changed",
            func,
        )
        return func

    def on_v1_customer_subscription_deleted(
        self,
        func: "Callable[[V1CustomerSubscriptionDeletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionDeletedEvent` (`v1.customer.subscription.deleted`) event notification.
        """
        self._register(
            "v1.customer.subscription.deleted",
            func,
        )
        return func

    def on_v1_customer_subscription_incomplete(
        self,
        func: "Callable[[V1CustomerSubscriptionIncompleteEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionIncompleteEvent` (`v1.customer.subscription.incomplete`) event notification.
        """
        self._register(
            "v1.customer.subscription.incomplete",
            func,
        )
        return func

    def on_v1_customer_subscription_incomplete_expired(
        self,
        func: "Callable[[V1CustomerSubscriptionIncompleteExpiredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionIncompleteExpiredEvent` (`v1.customer.subscription.incomplete_expired`) event notification.
        """
        self._register(
            "v1.customer.subscription.incomplete_expired",
            func,
        )
        return func

    def on_v1_customer_subscription_item_added(
        self,
        func: "Callable[[V1CustomerSubscriptionItemAddedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionItemAddedEvent` (`v1.customer.subscription.item_added`) event notification.
        """
        self._register(
            "v1.customer.subscription.item_added",
            func,
        )
        return func

    def on_v1_customer_subscription_item_price_changed(
        self,
        func: "Callable[[V1CustomerSubscriptionItemPriceChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionItemPriceChangedEvent` (`v1.customer.subscription.item_price_changed`) event notification.
        """
        self._register(
            "v1.customer.subscription.item_price_changed",
            func,
        )
        return func

    def on_v1_customer_subscription_item_quantity_changed(
        self,
        func: "Callable[[V1CustomerSubscriptionItemQuantityChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionItemQuantityChangedEvent` (`v1.customer.subscription.item_quantity_changed`) event notification.
        """
        self._register(
            "v1.customer.subscription.item_quantity_changed",
            func,
        )
        return func

    def on_v1_customer_subscription_item_removed(
        self,
        func: "Callable[[V1CustomerSubscriptionItemRemovedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionItemRemovedEvent` (`v1.customer.subscription.item_removed`) event notification.
        """
        self._register(
            "v1.customer.subscription.item_removed",
            func,
        )
        return func

    def on_v1_customer_subscription_item_tax_rates_changed(
        self,
        func: "Callable[[V1CustomerSubscriptionItemTaxRatesChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionItemTaxRatesChangedEvent` (`v1.customer.subscription.item_tax_rates_changed`) event notification.
        """
        self._register(
            "v1.customer.subscription.item_tax_rates_changed",
            func,
        )
        return func

    def on_v1_customer_subscription_past_due(
        self,
        func: "Callable[[V1CustomerSubscriptionPastDueEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionPastDueEvent` (`v1.customer.subscription.past_due`) event notification.
        """
        self._register(
            "v1.customer.subscription.past_due",
            func,
        )
        return func

    def on_v1_customer_subscription_paused(
        self,
        func: "Callable[[V1CustomerSubscriptionPausedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionPausedEvent` (`v1.customer.subscription.paused`) event notification.
        """
        self._register(
            "v1.customer.subscription.paused",
            func,
        )
        return func

    def on_v1_customer_subscription_pending_update_applied(
        self,
        func: "Callable[[V1CustomerSubscriptionPendingUpdateAppliedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionPendingUpdateAppliedEvent` (`v1.customer.subscription.pending_update_applied`) event notification.
        """
        self._register(
            "v1.customer.subscription.pending_update_applied",
            func,
        )
        return func

    def on_v1_customer_subscription_pending_update_expired(
        self,
        func: "Callable[[V1CustomerSubscriptionPendingUpdateExpiredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionPendingUpdateExpiredEvent` (`v1.customer.subscription.pending_update_expired`) event notification.
        """
        self._register(
            "v1.customer.subscription.pending_update_expired",
            func,
        )
        return func

    def on_v1_customer_subscription_resumed(
        self,
        func: "Callable[[V1CustomerSubscriptionResumedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionResumedEvent` (`v1.customer.subscription.resumed`) event notification.
        """
        self._register(
            "v1.customer.subscription.resumed",
            func,
        )
        return func

    def on_v1_customer_subscription_trial_end_changed(
        self,
        func: "Callable[[V1CustomerSubscriptionTrialEndChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionTrialEndChangedEvent` (`v1.customer.subscription.trial_end_changed`) event notification.
        """
        self._register(
            "v1.customer.subscription.trial_end_changed",
            func,
        )
        return func

    def on_v1_customer_subscription_trialing(
        self,
        func: "Callable[[V1CustomerSubscriptionTrialingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionTrialingEvent` (`v1.customer.subscription.trialing`) event notification.
        """
        self._register(
            "v1.customer.subscription.trialing",
            func,
        )
        return func

    def on_v1_customer_subscription_trial_will_end(
        self,
        func: "Callable[[V1CustomerSubscriptionTrialWillEndEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionTrialWillEndEvent` (`v1.customer.subscription.trial_will_end`) event notification.
        """
        self._register(
            "v1.customer.subscription.trial_will_end",
            func,
        )
        return func

    def on_v1_customer_subscription_unpaid(
        self,
        func: "Callable[[V1CustomerSubscriptionUnpaidEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionUnpaidEvent` (`v1.customer.subscription.unpaid`) event notification.
        """
        self._register(
            "v1.customer.subscription.unpaid",
            func,
        )
        return func

    def on_v1_customer_subscription_updated(
        self,
        func: "Callable[[V1CustomerSubscriptionUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerSubscriptionUpdatedEvent` (`v1.customer.subscription.updated`) event notification.
        """
        self._register(
            "v1.customer.subscription.updated",
            func,
        )
        return func

    def on_v1_customer_tax_exempt(
        self,
        func: "Callable[[V1CustomerTaxExemptEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerTaxExemptEvent` (`v1.customer.tax_exempt`) event notification.
        """
        self._register(
            "v1.customer.tax_exempt",
            func,
        )
        return func

    def on_v1_customer_tax_exempt_reverse(
        self,
        func: "Callable[[V1CustomerTaxExemptReverseEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerTaxExemptReverseEvent` (`v1.customer.tax_exempt_reverse`) event notification.
        """
        self._register(
            "v1.customer.tax_exempt_reverse",
            func,
        )
        return func

    def on_v1_customer_tax_id_created(
        self,
        func: "Callable[[V1CustomerTaxIdCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerTaxIdCreatedEvent` (`v1.customer.tax_id.created`) event notification.
        """
        self._register(
            "v1.customer.tax_id.created",
            func,
        )
        return func

    def on_v1_customer_tax_id_deleted(
        self,
        func: "Callable[[V1CustomerTaxIdDeletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerTaxIdDeletedEvent` (`v1.customer.tax_id.deleted`) event notification.
        """
        self._register(
            "v1.customer.tax_id.deleted",
            func,
        )
        return func

    def on_v1_customer_tax_id_unavailable(
        self,
        func: "Callable[[V1CustomerTaxIdUnavailableEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerTaxIdUnavailableEvent` (`v1.customer.tax_id.unavailable`) event notification.
        """
        self._register(
            "v1.customer.tax_id.unavailable",
            func,
        )
        return func

    def on_v1_customer_tax_id_unverified(
        self,
        func: "Callable[[V1CustomerTaxIdUnverifiedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerTaxIdUnverifiedEvent` (`v1.customer.tax_id.unverified`) event notification.
        """
        self._register(
            "v1.customer.tax_id.unverified",
            func,
        )
        return func

    def on_v1_customer_tax_id_updated(
        self,
        func: "Callable[[V1CustomerTaxIdUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerTaxIdUpdatedEvent` (`v1.customer.tax_id.updated`) event notification.
        """
        self._register(
            "v1.customer.tax_id.updated",
            func,
        )
        return func

    def on_v1_customer_tax_id_verified(
        self,
        func: "Callable[[V1CustomerTaxIdVerifiedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerTaxIdVerifiedEvent` (`v1.customer.tax_id.verified`) event notification.
        """
        self._register(
            "v1.customer.tax_id.verified",
            func,
        )
        return func

    def on_v1_customer_updated(
        self,
        func: "Callable[[V1CustomerUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1CustomerUpdatedEvent` (`v1.customer.updated`) event notification.
        """
        self._register(
            "v1.customer.updated",
            func,
        )
        return func

    def on_v1_entitlements_active_entitlement_summary_entitlement_added(
        self,
        func: "Callable[[V1EntitlementsActiveEntitlementSummaryEntitlementAddedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1EntitlementsActiveEntitlementSummaryEntitlementAddedEvent` (`v1.entitlements.active_entitlement_summary.entitlement_added`) event notification.
        """
        self._register(
            "v1.entitlements.active_entitlement_summary.entitlement_added",
            func,
        )
        return func

    def on_v1_entitlements_active_entitlement_summary_entitlement_removed(
        self,
        func: "Callable[[V1EntitlementsActiveEntitlementSummaryEntitlementRemovedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1EntitlementsActiveEntitlementSummaryEntitlementRemovedEvent` (`v1.entitlements.active_entitlement_summary.entitlement_removed`) event notification.
        """
        self._register(
            "v1.entitlements.active_entitlement_summary.entitlement_removed",
            func,
        )
        return func

    def on_v1_entitlements_active_entitlement_summary_updated(
        self,
        func: "Callable[[V1EntitlementsActiveEntitlementSummaryUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1EntitlementsActiveEntitlementSummaryUpdatedEvent` (`v1.entitlements.active_entitlement_summary.updated`) event notification.
        """
        self._register(
            "v1.entitlements.active_entitlement_summary.updated",
            func,
        )
        return func

    def on_v1_file_created(
        self,
        func: "Callable[[V1FileCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FileCreatedEvent` (`v1.file.created`) event notification.
        """
        self._register(
            "v1.file.created",
            func,
        )
        return func

    def on_v1_financial_connections_account_account_numbers_updated(
        self,
        func: "Callable[[V1FinancialConnectionsAccountAccountNumbersUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountAccountNumbersUpdatedEvent` (`v1.financial_connections.account.account_numbers_updated`) event notification.
        """
        self._register(
            "v1.financial_connections.account.account_numbers_updated",
            func,
        )
        return func

    def on_v1_financial_connections_account_balance_refresh_failed(
        self,
        func: "Callable[[V1FinancialConnectionsAccountBalanceRefreshFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountBalanceRefreshFailedEvent` (`v1.financial_connections.account.balance_refresh_failed`) event notification.
        """
        self._register(
            "v1.financial_connections.account.balance_refresh_failed",
            func,
        )
        return func

    def on_v1_financial_connections_account_balance_refresh_succeeded(
        self,
        func: "Callable[[V1FinancialConnectionsAccountBalanceRefreshSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountBalanceRefreshSucceededEvent` (`v1.financial_connections.account.balance_refresh_succeeded`) event notification.
        """
        self._register(
            "v1.financial_connections.account.balance_refresh_succeeded",
            func,
        )
        return func

    def on_v1_financial_connections_account_created(
        self,
        func: "Callable[[V1FinancialConnectionsAccountCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountCreatedEvent` (`v1.financial_connections.account.created`) event notification.
        """
        self._register(
            "v1.financial_connections.account.created",
            func,
        )
        return func

    def on_v1_financial_connections_account_deactivated(
        self,
        func: "Callable[[V1FinancialConnectionsAccountDeactivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountDeactivatedEvent` (`v1.financial_connections.account.deactivated`) event notification.
        """
        self._register(
            "v1.financial_connections.account.deactivated",
            func,
        )
        return func

    def on_v1_financial_connections_account_disconnected(
        self,
        func: "Callable[[V1FinancialConnectionsAccountDisconnectedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountDisconnectedEvent` (`v1.financial_connections.account.disconnected`) event notification.
        """
        self._register(
            "v1.financial_connections.account.disconnected",
            func,
        )
        return func

    def on_v1_financial_connections_account_expected_deactivation_date_updated(
        self,
        func: "Callable[[V1FinancialConnectionsAccountExpectedDeactivationDateUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountExpectedDeactivationDateUpdatedEvent` (`v1.financial_connections.account.expected_deactivation_date_updated`) event notification.
        """
        self._register(
            "v1.financial_connections.account.expected_deactivation_date_updated",
            func,
        )
        return func

    def on_v1_financial_connections_account_inferred_balances_refresh_failed(
        self,
        func: "Callable[[V1FinancialConnectionsAccountInferredBalancesRefreshFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountInferredBalancesRefreshFailedEvent` (`v1.financial_connections.account.inferred_balances_refresh_failed`) event notification.
        """
        self._register(
            "v1.financial_connections.account.inferred_balances_refresh_failed",
            func,
        )
        return func

    def on_v1_financial_connections_account_inferred_balances_refresh_succeeded(
        self,
        func: "Callable[[V1FinancialConnectionsAccountInferredBalancesRefreshSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountInferredBalancesRefreshSucceededEvent` (`v1.financial_connections.account.inferred_balances_refresh_succeeded`) event notification.
        """
        self._register(
            "v1.financial_connections.account.inferred_balances_refresh_succeeded",
            func,
        )
        return func

    def on_v1_financial_connections_account_ownership_refresh_failed(
        self,
        func: "Callable[[V1FinancialConnectionsAccountOwnershipRefreshFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountOwnershipRefreshFailedEvent` (`v1.financial_connections.account.ownership_refresh_failed`) event notification.
        """
        self._register(
            "v1.financial_connections.account.ownership_refresh_failed",
            func,
        )
        return func

    def on_v1_financial_connections_account_ownership_refresh_succeeded(
        self,
        func: "Callable[[V1FinancialConnectionsAccountOwnershipRefreshSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountOwnershipRefreshSucceededEvent` (`v1.financial_connections.account.ownership_refresh_succeeded`) event notification.
        """
        self._register(
            "v1.financial_connections.account.ownership_refresh_succeeded",
            func,
        )
        return func

    def on_v1_financial_connections_account_reactivated(
        self,
        func: "Callable[[V1FinancialConnectionsAccountReactivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountReactivatedEvent` (`v1.financial_connections.account.reactivated`) event notification.
        """
        self._register(
            "v1.financial_connections.account.reactivated",
            func,
        )
        return func

    def on_v1_financial_connections_account_refreshed_balance(
        self,
        func: "Callable[[V1FinancialConnectionsAccountRefreshedBalanceEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountRefreshedBalanceEvent` (`v1.financial_connections.account.refreshed_balance`) event notification.
        """
        self._register(
            "v1.financial_connections.account.refreshed_balance",
            func,
        )
        return func

    def on_v1_financial_connections_account_refreshed_ownership(
        self,
        func: "Callable[[V1FinancialConnectionsAccountRefreshedOwnershipEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountRefreshedOwnershipEvent` (`v1.financial_connections.account.refreshed_ownership`) event notification.
        """
        self._register(
            "v1.financial_connections.account.refreshed_ownership",
            func,
        )
        return func

    def on_v1_financial_connections_account_refreshed_transactions(
        self,
        func: "Callable[[V1FinancialConnectionsAccountRefreshedTransactionsEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountRefreshedTransactionsEvent` (`v1.financial_connections.account.refreshed_transactions`) event notification.
        """
        self._register(
            "v1.financial_connections.account.refreshed_transactions",
            func,
        )
        return func

    def on_v1_financial_connections_account_risk_intelligence_refresh_failed(
        self,
        func: "Callable[[V1FinancialConnectionsAccountRiskIntelligenceRefreshFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountRiskIntelligenceRefreshFailedEvent` (`v1.financial_connections.account.risk_intelligence_refresh_failed`) event notification.
        """
        self._register(
            "v1.financial_connections.account.risk_intelligence_refresh_failed",
            func,
        )
        return func

    def on_v1_financial_connections_account_risk_intelligence_refresh_succeeded(
        self,
        func: "Callable[[V1FinancialConnectionsAccountRiskIntelligenceRefreshSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountRiskIntelligenceRefreshSucceededEvent` (`v1.financial_connections.account.risk_intelligence_refresh_succeeded`) event notification.
        """
        self._register(
            "v1.financial_connections.account.risk_intelligence_refresh_succeeded",
            func,
        )
        return func

    def on_v1_financial_connections_account_supported_payment_method_types_updated(
        self,
        func: "Callable[[V1FinancialConnectionsAccountSupportedPaymentMethodTypesUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountSupportedPaymentMethodTypesUpdatedEvent` (`v1.financial_connections.account.supported_payment_method_types_updated`) event notification.
        """
        self._register(
            "v1.financial_connections.account.supported_payment_method_types_updated",
            func,
        )
        return func

    def on_v1_financial_connections_account_transactions_refresh_failed(
        self,
        func: "Callable[[V1FinancialConnectionsAccountTransactionsRefreshFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountTransactionsRefreshFailedEvent` (`v1.financial_connections.account.transactions_refresh_failed`) event notification.
        """
        self._register(
            "v1.financial_connections.account.transactions_refresh_failed",
            func,
        )
        return func

    def on_v1_financial_connections_account_transactions_refresh_succeeded(
        self,
        func: "Callable[[V1FinancialConnectionsAccountTransactionsRefreshSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountTransactionsRefreshSucceededEvent` (`v1.financial_connections.account.transactions_refresh_succeeded`) event notification.
        """
        self._register(
            "v1.financial_connections.account.transactions_refresh_succeeded",
            func,
        )
        return func

    def on_v1_financial_connections_account_upcoming_account_number_expiry(
        self,
        func: "Callable[[V1FinancialConnectionsAccountUpcomingAccountNumberExpiryEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountUpcomingAccountNumberExpiryEvent` (`v1.financial_connections.account.upcoming_account_number_expiry`) event notification.
        """
        self._register(
            "v1.financial_connections.account.upcoming_account_number_expiry",
            func,
        )
        return func

    def on_v1_financial_connections_account_upcoming_deactivation(
        self,
        func: "Callable[[V1FinancialConnectionsAccountUpcomingDeactivationEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1FinancialConnectionsAccountUpcomingDeactivationEvent` (`v1.financial_connections.account.upcoming_deactivation`) event notification.
        """
        self._register(
            "v1.financial_connections.account.upcoming_deactivation",
            func,
        )
        return func

    def on_v1_identity_verification_session_canceled(
        self,
        func: "Callable[[V1IdentityVerificationSessionCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IdentityVerificationSessionCanceledEvent` (`v1.identity.verification_session.canceled`) event notification.
        """
        self._register(
            "v1.identity.verification_session.canceled",
            func,
        )
        return func

    def on_v1_identity_verification_session_created(
        self,
        func: "Callable[[V1IdentityVerificationSessionCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IdentityVerificationSessionCreatedEvent` (`v1.identity.verification_session.created`) event notification.
        """
        self._register(
            "v1.identity.verification_session.created",
            func,
        )
        return func

    def on_v1_identity_verification_session_processing(
        self,
        func: "Callable[[V1IdentityVerificationSessionProcessingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IdentityVerificationSessionProcessingEvent` (`v1.identity.verification_session.processing`) event notification.
        """
        self._register(
            "v1.identity.verification_session.processing",
            func,
        )
        return func

    def on_v1_identity_verification_session_redacted(
        self,
        func: "Callable[[V1IdentityVerificationSessionRedactedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IdentityVerificationSessionRedactedEvent` (`v1.identity.verification_session.redacted`) event notification.
        """
        self._register(
            "v1.identity.verification_session.redacted",
            func,
        )
        return func

    def on_v1_identity_verification_session_requires_input(
        self,
        func: "Callable[[V1IdentityVerificationSessionRequiresInputEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IdentityVerificationSessionRequiresInputEvent` (`v1.identity.verification_session.requires_input`) event notification.
        """
        self._register(
            "v1.identity.verification_session.requires_input",
            func,
        )
        return func

    def on_v1_identity_verification_session_verified(
        self,
        func: "Callable[[V1IdentityVerificationSessionVerifiedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IdentityVerificationSessionVerifiedEvent` (`v1.identity.verification_session.verified`) event notification.
        """
        self._register(
            "v1.identity.verification_session.verified",
            func,
        )
        return func

    def on_v1_invoice_created(
        self,
        func: "Callable[[V1InvoiceCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceCreatedEvent` (`v1.invoice.created`) event notification.
        """
        self._register(
            "v1.invoice.created",
            func,
        )
        return func

    def on_v1_invoice_deleted(
        self,
        func: "Callable[[V1InvoiceDeletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceDeletedEvent` (`v1.invoice.deleted`) event notification.
        """
        self._register(
            "v1.invoice.deleted",
            func,
        )
        return func

    def on_v1_invoice_discount_added(
        self,
        func: "Callable[[V1InvoiceDiscountAddedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceDiscountAddedEvent` (`v1.invoice.discount_added`) event notification.
        """
        self._register(
            "v1.invoice.discount_added",
            func,
        )
        return func

    def on_v1_invoice_discount_removed(
        self,
        func: "Callable[[V1InvoiceDiscountRemovedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceDiscountRemovedEvent` (`v1.invoice.discount_removed`) event notification.
        """
        self._register(
            "v1.invoice.discount_removed",
            func,
        )
        return func

    def on_v1_invoice_finalization_failed(
        self,
        func: "Callable[[V1InvoiceFinalizationFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceFinalizationFailedEvent` (`v1.invoice.finalization_failed`) event notification.
        """
        self._register(
            "v1.invoice.finalization_failed",
            func,
        )
        return func

    def on_v1_invoice_finalized(
        self,
        func: "Callable[[V1InvoiceFinalizedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceFinalizedEvent` (`v1.invoice.finalized`) event notification.
        """
        self._register(
            "v1.invoice.finalized",
            func,
        )
        return func

    def on_v1_invoiceitem_amount_changed(
        self,
        func: "Callable[[V1InvoiceitemAmountChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceitemAmountChangedEvent` (`v1.invoiceitem.amount_changed`) event notification.
        """
        self._register(
            "v1.invoiceitem.amount_changed",
            func,
        )
        return func

    def on_v1_invoiceitem_created(
        self,
        func: "Callable[[V1InvoiceitemCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceitemCreatedEvent` (`v1.invoiceitem.created`) event notification.
        """
        self._register(
            "v1.invoiceitem.created",
            func,
        )
        return func

    def on_v1_invoiceitem_deleted(
        self,
        func: "Callable[[V1InvoiceitemDeletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceitemDeletedEvent` (`v1.invoiceitem.deleted`) event notification.
        """
        self._register(
            "v1.invoiceitem.deleted",
            func,
        )
        return func

    def on_v1_invoiceitem_discount_added(
        self,
        func: "Callable[[V1InvoiceitemDiscountAddedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceitemDiscountAddedEvent` (`v1.invoiceitem.discount_added`) event notification.
        """
        self._register(
            "v1.invoiceitem.discount_added",
            func,
        )
        return func

    def on_v1_invoiceitem_discount_removed(
        self,
        func: "Callable[[V1InvoiceitemDiscountRemovedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceitemDiscountRemovedEvent` (`v1.invoiceitem.discount_removed`) event notification.
        """
        self._register(
            "v1.invoiceitem.discount_removed",
            func,
        )
        return func

    def on_v1_invoice_line_item_added(
        self,
        func: "Callable[[V1InvoiceLineItemAddedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceLineItemAddedEvent` (`v1.invoice.line_item_added`) event notification.
        """
        self._register(
            "v1.invoice.line_item_added",
            func,
        )
        return func

    def on_v1_invoice_line_item_pricing_changed(
        self,
        func: "Callable[[V1InvoiceLineItemPricingChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceLineItemPricingChangedEvent` (`v1.invoice.line_item_pricing_changed`) event notification.
        """
        self._register(
            "v1.invoice.line_item_pricing_changed",
            func,
        )
        return func

    def on_v1_invoice_line_item_quantity_changed(
        self,
        func: "Callable[[V1InvoiceLineItemQuantityChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceLineItemQuantityChangedEvent` (`v1.invoice.line_item_quantity_changed`) event notification.
        """
        self._register(
            "v1.invoice.line_item_quantity_changed",
            func,
        )
        return func

    def on_v1_invoice_line_item_removed(
        self,
        func: "Callable[[V1InvoiceLineItemRemovedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceLineItemRemovedEvent` (`v1.invoice.line_item_removed`) event notification.
        """
        self._register(
            "v1.invoice.line_item_removed",
            func,
        )
        return func

    def on_v1_invoice_marked_uncollectible(
        self,
        func: "Callable[[V1InvoiceMarkedUncollectibleEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceMarkedUncollectibleEvent` (`v1.invoice.marked_uncollectible`) event notification.
        """
        self._register(
            "v1.invoice.marked_uncollectible",
            func,
        )
        return func

    def on_v1_invoice_overdue(
        self,
        func: "Callable[[V1InvoiceOverdueEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceOverdueEvent` (`v1.invoice.overdue`) event notification.
        """
        self._register(
            "v1.invoice.overdue",
            func,
        )
        return func

    def on_v1_invoice_overpaid(
        self,
        func: "Callable[[V1InvoiceOverpaidEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceOverpaidEvent` (`v1.invoice.overpaid`) event notification.
        """
        self._register(
            "v1.invoice.overpaid",
            func,
        )
        return func

    def on_v1_invoice_paid(
        self,
        func: "Callable[[V1InvoicePaidEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoicePaidEvent` (`v1.invoice.paid`) event notification.
        """
        self._register(
            "v1.invoice.paid",
            func,
        )
        return func

    def on_v1_invoice_payment_action_required(
        self,
        func: "Callable[[V1InvoicePaymentActionRequiredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoicePaymentActionRequiredEvent` (`v1.invoice.payment_action_required`) event notification.
        """
        self._register(
            "v1.invoice.payment_action_required",
            func,
        )
        return func

    def on_v1_invoice_payment_attempt_required(
        self,
        func: "Callable[[V1InvoicePaymentAttemptRequiredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoicePaymentAttemptRequiredEvent` (`v1.invoice.payment_attempt_required`) event notification.
        """
        self._register(
            "v1.invoice.payment_attempt_required",
            func,
        )
        return func

    def on_v1_invoice_payment_canceled(
        self,
        func: "Callable[[V1InvoicePaymentCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoicePaymentCanceledEvent` (`v1.invoice_payment.canceled`) event notification.
        """
        self._register(
            "v1.invoice_payment.canceled",
            func,
        )
        return func

    def on_v1_invoice_payment_failed(
        self,
        func: "Callable[[V1InvoicePaymentFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoicePaymentFailedEvent` (`v1.invoice.payment_failed`) event notification.
        """
        self._register(
            "v1.invoice.payment_failed",
            func,
        )
        return func

    def on_v1_invoice_payment_open(
        self,
        func: "Callable[[V1InvoicePaymentOpenEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoicePaymentOpenEvent` (`v1.invoice_payment.open`) event notification.
        """
        self._register(
            "v1.invoice_payment.open",
            func,
        )
        return func

    def on_v1_invoice_payment_paid(
        self,
        func: "Callable[[V1InvoicePaymentPaidEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoicePaymentPaidEvent` (`v1.invoice_payment.paid`) event notification.
        """
        self._register(
            "v1.invoice_payment.paid",
            func,
        )
        return func

    def on_v1_invoice_payment_succeeded(
        self,
        func: "Callable[[V1InvoicePaymentSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoicePaymentSucceededEvent` (`v1.invoice.payment_succeeded`) event notification.
        """
        self._register(
            "v1.invoice.payment_succeeded",
            func,
        )
        return func

    def on_v1_invoice_sent(
        self,
        func: "Callable[[V1InvoiceSentEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceSentEvent` (`v1.invoice.sent`) event notification.
        """
        self._register(
            "v1.invoice.sent",
            func,
        )
        return func

    def on_v1_invoice_upcoming(
        self,
        func: "Callable[[V1InvoiceUpcomingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceUpcomingEvent` (`v1.invoice.upcoming`) event notification.
        """
        self._register(
            "v1.invoice.upcoming",
            func,
        )
        return func

    def on_v1_invoice_updated(
        self,
        func: "Callable[[V1InvoiceUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceUpdatedEvent` (`v1.invoice.updated`) event notification.
        """
        self._register(
            "v1.invoice.updated",
            func,
        )
        return func

    def on_v1_invoice_voided(
        self,
        func: "Callable[[V1InvoiceVoidedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceVoidedEvent` (`v1.invoice.voided`) event notification.
        """
        self._register(
            "v1.invoice.voided",
            func,
        )
        return func

    def on_v1_invoice_will_be_due(
        self,
        func: "Callable[[V1InvoiceWillBeDueEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1InvoiceWillBeDueEvent` (`v1.invoice.will_be_due`) event notification.
        """
        self._register(
            "v1.invoice.will_be_due",
            func,
        )
        return func

    def on_v1_issuing_authorization_closed(
        self,
        func: "Callable[[V1IssuingAuthorizationClosedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingAuthorizationClosedEvent` (`v1.issuing_authorization.closed`) event notification.
        """
        self._register(
            "v1.issuing_authorization.closed",
            func,
        )
        return func

    def on_v1_issuing_authorization_created(
        self,
        func: "Callable[[V1IssuingAuthorizationCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingAuthorizationCreatedEvent` (`v1.issuing_authorization.created`) event notification.
        """
        self._register(
            "v1.issuing_authorization.created",
            func,
        )
        return func

    def on_v1_issuing_authorization_expired(
        self,
        func: "Callable[[V1IssuingAuthorizationExpiredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingAuthorizationExpiredEvent` (`v1.issuing_authorization.expired`) event notification.
        """
        self._register(
            "v1.issuing_authorization.expired",
            func,
        )
        return func

    def on_v1_issuing_authorization_request(
        self,
        func: "Callable[[V1IssuingAuthorizationRequestEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingAuthorizationRequestEvent` (`v1.issuing_authorization.request`) event notification.
        """
        self._register(
            "v1.issuing_authorization.request",
            func,
        )
        return func

    def on_v1_issuing_authorization_reversed(
        self,
        func: "Callable[[V1IssuingAuthorizationReversedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingAuthorizationReversedEvent` (`v1.issuing_authorization.reversed`) event notification.
        """
        self._register(
            "v1.issuing_authorization.reversed",
            func,
        )
        return func

    def on_v1_issuing_authorization_updated(
        self,
        func: "Callable[[V1IssuingAuthorizationUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingAuthorizationUpdatedEvent` (`v1.issuing_authorization.updated`) event notification.
        """
        self._register(
            "v1.issuing_authorization.updated",
            func,
        )
        return func

    def on_v1_issuing_card_activated(
        self,
        func: "Callable[[V1IssuingCardActivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardActivatedEvent` (`v1.issuing_card.activated`) event notification.
        """
        self._register(
            "v1.issuing_card.activated",
            func,
        )
        return func

    def on_v1_issuing_card_canceled(
        self,
        func: "Callable[[V1IssuingCardCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardCanceledEvent` (`v1.issuing_card.canceled`) event notification.
        """
        self._register(
            "v1.issuing_card.canceled",
            func,
        )
        return func

    def on_v1_issuing_card_card_delivered(
        self,
        func: "Callable[[V1IssuingCardCardDeliveredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardCardDeliveredEvent` (`v1.issuing_card.card_delivered`) event notification.
        """
        self._register(
            "v1.issuing_card.card_delivered",
            func,
        )
        return func

    def on_v1_issuing_card_card_delivery_failed(
        self,
        func: "Callable[[V1IssuingCardCardDeliveryFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardCardDeliveryFailedEvent` (`v1.issuing_card.card_delivery_failed`) event notification.
        """
        self._register(
            "v1.issuing_card.card_delivery_failed",
            func,
        )
        return func

    def on_v1_issuing_card_card_returned(
        self,
        func: "Callable[[V1IssuingCardCardReturnedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardCardReturnedEvent` (`v1.issuing_card.card_returned`) event notification.
        """
        self._register(
            "v1.issuing_card.card_returned",
            func,
        )
        return func

    def on_v1_issuing_card_card_shipped(
        self,
        func: "Callable[[V1IssuingCardCardShippedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardCardShippedEvent` (`v1.issuing_card.card_shipped`) event notification.
        """
        self._register(
            "v1.issuing_card.card_shipped",
            func,
        )
        return func

    def on_v1_issuing_card_created(
        self,
        func: "Callable[[V1IssuingCardCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardCreatedEvent` (`v1.issuing_card.created`) event notification.
        """
        self._register(
            "v1.issuing_card.created",
            func,
        )
        return func

    def on_v1_issuing_card_deactivated(
        self,
        func: "Callable[[V1IssuingCardDeactivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardDeactivatedEvent` (`v1.issuing_card.deactivated`) event notification.
        """
        self._register(
            "v1.issuing_card.deactivated",
            func,
        )
        return func

    def on_v1_issuing_cardholder_activated(
        self,
        func: "Callable[[V1IssuingCardholderActivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardholderActivatedEvent` (`v1.issuing_cardholder.activated`) event notification.
        """
        self._register(
            "v1.issuing_cardholder.activated",
            func,
        )
        return func

    def on_v1_issuing_cardholder_billing_address_changed(
        self,
        func: "Callable[[V1IssuingCardholderBillingAddressChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardholderBillingAddressChangedEvent` (`v1.issuing_cardholder.billing_address_changed`) event notification.
        """
        self._register(
            "v1.issuing_cardholder.billing_address_changed",
            func,
        )
        return func

    def on_v1_issuing_cardholder_blocked(
        self,
        func: "Callable[[V1IssuingCardholderBlockedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardholderBlockedEvent` (`v1.issuing_cardholder.blocked`) event notification.
        """
        self._register(
            "v1.issuing_cardholder.blocked",
            func,
        )
        return func

    def on_v1_issuing_cardholder_created(
        self,
        func: "Callable[[V1IssuingCardholderCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardholderCreatedEvent` (`v1.issuing_cardholder.created`) event notification.
        """
        self._register(
            "v1.issuing_cardholder.created",
            func,
        )
        return func

    def on_v1_issuing_cardholder_deactivated(
        self,
        func: "Callable[[V1IssuingCardholderDeactivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardholderDeactivatedEvent` (`v1.issuing_cardholder.deactivated`) event notification.
        """
        self._register(
            "v1.issuing_cardholder.deactivated",
            func,
        )
        return func

    def on_v1_issuing_cardholder_requirements_changed(
        self,
        func: "Callable[[V1IssuingCardholderRequirementsChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardholderRequirementsChangedEvent` (`v1.issuing_cardholder.requirements_changed`) event notification.
        """
        self._register(
            "v1.issuing_cardholder.requirements_changed",
            func,
        )
        return func

    def on_v1_issuing_cardholder_spending_controls_changed(
        self,
        func: "Callable[[V1IssuingCardholderSpendingControlsChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardholderSpendingControlsChangedEvent` (`v1.issuing_cardholder.spending_controls_changed`) event notification.
        """
        self._register(
            "v1.issuing_cardholder.spending_controls_changed",
            func,
        )
        return func

    def on_v1_issuing_cardholder_updated(
        self,
        func: "Callable[[V1IssuingCardholderUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardholderUpdatedEvent` (`v1.issuing_cardholder.updated`) event notification.
        """
        self._register(
            "v1.issuing_cardholder.updated",
            func,
        )
        return func

    def on_v1_issuing_card_offline_pin_active(
        self,
        func: "Callable[[V1IssuingCardOfflinePinActiveEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardOfflinePinActiveEvent` (`v1.issuing_card.offline_pin_active`) event notification.
        """
        self._register(
            "v1.issuing_card.offline_pin_active",
            func,
        )
        return func

    def on_v1_issuing_card_offline_pin_blocked(
        self,
        func: "Callable[[V1IssuingCardOfflinePinBlockedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardOfflinePinBlockedEvent` (`v1.issuing_card.offline_pin_blocked`) event notification.
        """
        self._register(
            "v1.issuing_card.offline_pin_blocked",
            func,
        )
        return func

    def on_v1_issuing_card_offline_pin_updating(
        self,
        func: "Callable[[V1IssuingCardOfflinePinUpdatingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardOfflinePinUpdatingEvent` (`v1.issuing_card.offline_pin_updating`) event notification.
        """
        self._register(
            "v1.issuing_card.offline_pin_updating",
            func,
        )
        return func

    def on_v1_issuing_card_online_pin_active(
        self,
        func: "Callable[[V1IssuingCardOnlinePinActiveEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardOnlinePinActiveEvent` (`v1.issuing_card.online_pin_active`) event notification.
        """
        self._register(
            "v1.issuing_card.online_pin_active",
            func,
        )
        return func

    def on_v1_issuing_card_online_pin_blocked(
        self,
        func: "Callable[[V1IssuingCardOnlinePinBlockedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardOnlinePinBlockedEvent` (`v1.issuing_card.online_pin_blocked`) event notification.
        """
        self._register(
            "v1.issuing_card.online_pin_blocked",
            func,
        )
        return func

    def on_v1_issuing_card_replaced(
        self,
        func: "Callable[[V1IssuingCardReplacedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardReplacedEvent` (`v1.issuing_card.replaced`) event notification.
        """
        self._register(
            "v1.issuing_card.replaced",
            func,
        )
        return func

    def on_v1_issuing_card_updated(
        self,
        func: "Callable[[V1IssuingCardUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingCardUpdatedEvent` (`v1.issuing_card.updated`) event notification.
        """
        self._register(
            "v1.issuing_card.updated",
            func,
        )
        return func

    def on_v1_issuing_dispute_closed(
        self,
        func: "Callable[[V1IssuingDisputeClosedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingDisputeClosedEvent` (`v1.issuing_dispute.closed`) event notification.
        """
        self._register(
            "v1.issuing_dispute.closed",
            func,
        )
        return func

    def on_v1_issuing_dispute_created(
        self,
        func: "Callable[[V1IssuingDisputeCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingDisputeCreatedEvent` (`v1.issuing_dispute.created`) event notification.
        """
        self._register(
            "v1.issuing_dispute.created",
            func,
        )
        return func

    def on_v1_issuing_dispute_expired(
        self,
        func: "Callable[[V1IssuingDisputeExpiredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingDisputeExpiredEvent` (`v1.issuing_dispute.expired`) event notification.
        """
        self._register(
            "v1.issuing_dispute.expired",
            func,
        )
        return func

    def on_v1_issuing_dispute_funds_reinstated(
        self,
        func: "Callable[[V1IssuingDisputeFundsReinstatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingDisputeFundsReinstatedEvent` (`v1.issuing_dispute.funds_reinstated`) event notification.
        """
        self._register(
            "v1.issuing_dispute.funds_reinstated",
            func,
        )
        return func

    def on_v1_issuing_dispute_funds_rescinded(
        self,
        func: "Callable[[V1IssuingDisputeFundsRescindedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingDisputeFundsRescindedEvent` (`v1.issuing_dispute.funds_rescinded`) event notification.
        """
        self._register(
            "v1.issuing_dispute.funds_rescinded",
            func,
        )
        return func

    def on_v1_issuing_dispute_lost(
        self,
        func: "Callable[[V1IssuingDisputeLostEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingDisputeLostEvent` (`v1.issuing_dispute.lost`) event notification.
        """
        self._register(
            "v1.issuing_dispute.lost",
            func,
        )
        return func

    def on_v1_issuing_dispute_submitted(
        self,
        func: "Callable[[V1IssuingDisputeSubmittedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingDisputeSubmittedEvent` (`v1.issuing_dispute.submitted`) event notification.
        """
        self._register(
            "v1.issuing_dispute.submitted",
            func,
        )
        return func

    def on_v1_issuing_dispute_updated(
        self,
        func: "Callable[[V1IssuingDisputeUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingDisputeUpdatedEvent` (`v1.issuing_dispute.updated`) event notification.
        """
        self._register(
            "v1.issuing_dispute.updated",
            func,
        )
        return func

    def on_v1_issuing_dispute_won(
        self,
        func: "Callable[[V1IssuingDisputeWonEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingDisputeWonEvent` (`v1.issuing_dispute.won`) event notification.
        """
        self._register(
            "v1.issuing_dispute.won",
            func,
        )
        return func

    def on_v1_issuing_personalization_design_activated(
        self,
        func: "Callable[[V1IssuingPersonalizationDesignActivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingPersonalizationDesignActivatedEvent` (`v1.issuing_personalization_design.activated`) event notification.
        """
        self._register(
            "v1.issuing_personalization_design.activated",
            func,
        )
        return func

    def on_v1_issuing_personalization_design_created(
        self,
        func: "Callable[[V1IssuingPersonalizationDesignCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingPersonalizationDesignCreatedEvent` (`v1.issuing_personalization_design.created`) event notification.
        """
        self._register(
            "v1.issuing_personalization_design.created",
            func,
        )
        return func

    def on_v1_issuing_personalization_design_deactivated(
        self,
        func: "Callable[[V1IssuingPersonalizationDesignDeactivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingPersonalizationDesignDeactivatedEvent` (`v1.issuing_personalization_design.deactivated`) event notification.
        """
        self._register(
            "v1.issuing_personalization_design.deactivated",
            func,
        )
        return func

    def on_v1_issuing_personalization_design_rejected(
        self,
        func: "Callable[[V1IssuingPersonalizationDesignRejectedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingPersonalizationDesignRejectedEvent` (`v1.issuing_personalization_design.rejected`) event notification.
        """
        self._register(
            "v1.issuing_personalization_design.rejected",
            func,
        )
        return func

    def on_v1_issuing_personalization_design_updated(
        self,
        func: "Callable[[V1IssuingPersonalizationDesignUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingPersonalizationDesignUpdatedEvent` (`v1.issuing_personalization_design.updated`) event notification.
        """
        self._register(
            "v1.issuing_personalization_design.updated",
            func,
        )
        return func

    def on_v1_issuing_token_activated(
        self,
        func: "Callable[[V1IssuingTokenActivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingTokenActivatedEvent` (`v1.issuing_token.activated`) event notification.
        """
        self._register(
            "v1.issuing_token.activated",
            func,
        )
        return func

    def on_v1_issuing_token_created(
        self,
        func: "Callable[[V1IssuingTokenCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingTokenCreatedEvent` (`v1.issuing_token.created`) event notification.
        """
        self._register(
            "v1.issuing_token.created",
            func,
        )
        return func

    def on_v1_issuing_token_deleted(
        self,
        func: "Callable[[V1IssuingTokenDeletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingTokenDeletedEvent` (`v1.issuing_token.deleted`) event notification.
        """
        self._register(
            "v1.issuing_token.deleted",
            func,
        )
        return func

    def on_v1_issuing_token_migrated(
        self,
        func: "Callable[[V1IssuingTokenMigratedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingTokenMigratedEvent` (`v1.issuing_token.migrated`) event notification.
        """
        self._register(
            "v1.issuing_token.migrated",
            func,
        )
        return func

    def on_v1_issuing_token_suspended(
        self,
        func: "Callable[[V1IssuingTokenSuspendedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingTokenSuspendedEvent` (`v1.issuing_token.suspended`) event notification.
        """
        self._register(
            "v1.issuing_token.suspended",
            func,
        )
        return func

    def on_v1_issuing_token_updated(
        self,
        func: "Callable[[V1IssuingTokenUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingTokenUpdatedEvent` (`v1.issuing_token.updated`) event notification.
        """
        self._register(
            "v1.issuing_token.updated",
            func,
        )
        return func

    def on_v1_issuing_transaction_created(
        self,
        func: "Callable[[V1IssuingTransactionCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingTransactionCreatedEvent` (`v1.issuing_transaction.created`) event notification.
        """
        self._register(
            "v1.issuing_transaction.created",
            func,
        )
        return func

    def on_v1_issuing_transaction_dispute_linked(
        self,
        func: "Callable[[V1IssuingTransactionDisputeLinkedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingTransactionDisputeLinkedEvent` (`v1.issuing_transaction.dispute_linked`) event notification.
        """
        self._register(
            "v1.issuing_transaction.dispute_linked",
            func,
        )
        return func

    def on_v1_issuing_transaction_purchase_details_receipt_updated(
        self,
        func: "Callable[[V1IssuingTransactionPurchaseDetailsReceiptUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingTransactionPurchaseDetailsReceiptUpdatedEvent` (`v1.issuing_transaction.purchase_details_receipt_updated`) event notification.
        """
        self._register(
            "v1.issuing_transaction.purchase_details_receipt_updated",
            func,
        )
        return func

    def on_v1_issuing_transaction_updated(
        self,
        func: "Callable[[V1IssuingTransactionUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1IssuingTransactionUpdatedEvent` (`v1.issuing_transaction.updated`) event notification.
        """
        self._register(
            "v1.issuing_transaction.updated",
            func,
        )
        return func

    def on_v1_mandate_active(
        self,
        func: "Callable[[V1MandateActiveEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1MandateActiveEvent` (`v1.mandate.active`) event notification.
        """
        self._register(
            "v1.mandate.active",
            func,
        )
        return func

    def on_v1_mandate_inactive(
        self,
        func: "Callable[[V1MandateInactiveEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1MandateInactiveEvent` (`v1.mandate.inactive`) event notification.
        """
        self._register(
            "v1.mandate.inactive",
            func,
        )
        return func

    def on_v1_mandate_pending(
        self,
        func: "Callable[[V1MandatePendingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1MandatePendingEvent` (`v1.mandate.pending`) event notification.
        """
        self._register(
            "v1.mandate.pending",
            func,
        )
        return func

    def on_v1_mandate_updated(
        self,
        func: "Callable[[V1MandateUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1MandateUpdatedEvent` (`v1.mandate.updated`) event notification.
        """
        self._register(
            "v1.mandate.updated",
            func,
        )
        return func

    def on_v1_payment_attempt_record_entry_anomalous_guaranteed(
        self,
        func: "Callable[[V1PaymentAttemptRecordEntryAnomalousGuaranteedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent` (`v1.payment_attempt_record_entry.anomalous_guaranteed`) event notification.
        """
        self._register(
            "v1.payment_attempt_record_entry.anomalous_guaranteed",
            func,
        )
        return func

    def on_v1_payment_attempt_record_entry_authenticated(
        self,
        func: "Callable[[V1PaymentAttemptRecordEntryAuthenticatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentAttemptRecordEntryAuthenticatedEvent` (`v1.payment_attempt_record_entry.authenticated`) event notification.
        """
        self._register(
            "v1.payment_attempt_record_entry.authenticated",
            func,
        )
        return func

    def on_v1_payment_attempt_record_entry_authorized(
        self,
        func: "Callable[[V1PaymentAttemptRecordEntryAuthorizedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentAttemptRecordEntryAuthorizedEvent` (`v1.payment_attempt_record_entry.authorized`) event notification.
        """
        self._register(
            "v1.payment_attempt_record_entry.authorized",
            func,
        )
        return func

    def on_v1_payment_attempt_record_entry_canceled(
        self,
        func: "Callable[[V1PaymentAttemptRecordEntryCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentAttemptRecordEntryCanceledEvent` (`v1.payment_attempt_record_entry.canceled`) event notification.
        """
        self._register(
            "v1.payment_attempt_record_entry.canceled",
            func,
        )
        return func

    def on_v1_payment_attempt_record_entry_capture_initiated(
        self,
        func: "Callable[[V1PaymentAttemptRecordEntryCaptureInitiatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentAttemptRecordEntryCaptureInitiatedEvent` (`v1.payment_attempt_record_entry.capture_initiated`) event notification.
        """
        self._register(
            "v1.payment_attempt_record_entry.capture_initiated",
            func,
        )
        return func

    def on_v1_payment_attempt_record_entry_capture_settled(
        self,
        func: "Callable[[V1PaymentAttemptRecordEntryCaptureSettledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentAttemptRecordEntryCaptureSettledEvent` (`v1.payment_attempt_record_entry.capture_settled`) event notification.
        """
        self._register(
            "v1.payment_attempt_record_entry.capture_settled",
            func,
        )
        return func

    def on_v1_payment_attempt_record_entry_failed(
        self,
        func: "Callable[[V1PaymentAttemptRecordEntryFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentAttemptRecordEntryFailedEvent` (`v1.payment_attempt_record_entry.failed`) event notification.
        """
        self._register(
            "v1.payment_attempt_record_entry.failed",
            func,
        )
        return func

    def on_v1_payment_attempt_record_entry_guaranteed(
        self,
        func: "Callable[[V1PaymentAttemptRecordEntryGuaranteedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentAttemptRecordEntryGuaranteedEvent` (`v1.payment_attempt_record_entry.guaranteed`) event notification.
        """
        self._register(
            "v1.payment_attempt_record_entry.guaranteed",
            func,
        )
        return func

    def on_v1_payment_attempt_record_entry_initiated(
        self,
        func: "Callable[[V1PaymentAttemptRecordEntryInitiatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentAttemptRecordEntryInitiatedEvent` (`v1.payment_attempt_record_entry.initiated`) event notification.
        """
        self._register(
            "v1.payment_attempt_record_entry.initiated",
            func,
        )
        return func

    def on_v1_payment_attempt_record_entry_refunded(
        self,
        func: "Callable[[V1PaymentAttemptRecordEntryRefundedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentAttemptRecordEntryRefundedEvent` (`v1.payment_attempt_record_entry.refunded`) event notification.
        """
        self._register(
            "v1.payment_attempt_record_entry.refunded",
            func,
        )
        return func

    def on_v1_payment_attempt_record_entry_refund_failed(
        self,
        func: "Callable[[V1PaymentAttemptRecordEntryRefundFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentAttemptRecordEntryRefundFailedEvent` (`v1.payment_attempt_record_entry.refund_failed`) event notification.
        """
        self._register(
            "v1.payment_attempt_record_entry.refund_failed",
            func,
        )
        return func

    def on_v1_payment_attempt_record_entry_refund_initiated(
        self,
        func: "Callable[[V1PaymentAttemptRecordEntryRefundInitiatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentAttemptRecordEntryRefundInitiatedEvent` (`v1.payment_attempt_record_entry.refund_initiated`) event notification.
        """
        self._register(
            "v1.payment_attempt_record_entry.refund_initiated",
            func,
        )
        return func

    def on_v1_payment_intent_amount_capturable_updated(
        self,
        func: "Callable[[V1PaymentIntentAmountCapturableUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentIntentAmountCapturableUpdatedEvent` (`v1.payment_intent.amount_capturable_updated`) event notification.
        """
        self._register(
            "v1.payment_intent.amount_capturable_updated",
            func,
        )
        return func

    def on_v1_payment_intent_canceled(
        self,
        func: "Callable[[V1PaymentIntentCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentIntentCanceledEvent` (`v1.payment_intent.canceled`) event notification.
        """
        self._register(
            "v1.payment_intent.canceled",
            func,
        )
        return func

    def on_v1_payment_intent_created(
        self,
        func: "Callable[[V1PaymentIntentCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentIntentCreatedEvent` (`v1.payment_intent.created`) event notification.
        """
        self._register(
            "v1.payment_intent.created",
            func,
        )
        return func

    def on_v1_payment_intent_partially_funded(
        self,
        func: "Callable[[V1PaymentIntentPartiallyFundedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentIntentPartiallyFundedEvent` (`v1.payment_intent.partially_funded`) event notification.
        """
        self._register(
            "v1.payment_intent.partially_funded",
            func,
        )
        return func

    def on_v1_payment_intent_payment_failed(
        self,
        func: "Callable[[V1PaymentIntentPaymentFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentIntentPaymentFailedEvent` (`v1.payment_intent.payment_failed`) event notification.
        """
        self._register(
            "v1.payment_intent.payment_failed",
            func,
        )
        return func

    def on_v1_payment_intent_processing(
        self,
        func: "Callable[[V1PaymentIntentProcessingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentIntentProcessingEvent` (`v1.payment_intent.processing`) event notification.
        """
        self._register(
            "v1.payment_intent.processing",
            func,
        )
        return func

    def on_v1_payment_intent_requires_action(
        self,
        func: "Callable[[V1PaymentIntentRequiresActionEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentIntentRequiresActionEvent` (`v1.payment_intent.requires_action`) event notification.
        """
        self._register(
            "v1.payment_intent.requires_action",
            func,
        )
        return func

    def on_v1_payment_intent_requires_capture(
        self,
        func: "Callable[[V1PaymentIntentRequiresCaptureEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentIntentRequiresCaptureEvent` (`v1.payment_intent.requires_capture`) event notification.
        """
        self._register(
            "v1.payment_intent.requires_capture",
            func,
        )
        return func

    def on_v1_payment_intent_requires_reauthorization(
        self,
        func: "Callable[[V1PaymentIntentRequiresReauthorizationEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentIntentRequiresReauthorizationEvent` (`v1.payment_intent.requires_reauthorization`) event notification.
        """
        self._register(
            "v1.payment_intent.requires_reauthorization",
            func,
        )
        return func

    def on_v1_payment_intent_succeeded(
        self,
        func: "Callable[[V1PaymentIntentSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentIntentSucceededEvent` (`v1.payment_intent.succeeded`) event notification.
        """
        self._register(
            "v1.payment_intent.succeeded",
            func,
        )
        return func

    def on_v1_payment_link_activated(
        self,
        func: "Callable[[V1PaymentLinkActivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentLinkActivatedEvent` (`v1.payment_link.activated`) event notification.
        """
        self._register(
            "v1.payment_link.activated",
            func,
        )
        return func

    def on_v1_payment_link_created(
        self,
        func: "Callable[[V1PaymentLinkCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentLinkCreatedEvent` (`v1.payment_link.created`) event notification.
        """
        self._register(
            "v1.payment_link.created",
            func,
        )
        return func

    def on_v1_payment_link_deactivated(
        self,
        func: "Callable[[V1PaymentLinkDeactivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentLinkDeactivatedEvent` (`v1.payment_link.deactivated`) event notification.
        """
        self._register(
            "v1.payment_link.deactivated",
            func,
        )
        return func

    def on_v1_payment_link_updated(
        self,
        func: "Callable[[V1PaymentLinkUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentLinkUpdatedEvent` (`v1.payment_link.updated`) event notification.
        """
        self._register(
            "v1.payment_link.updated",
            func,
        )
        return func

    def on_v1_payment_method_allow_redisplay_changed(
        self,
        func: "Callable[[V1PaymentMethodAllowRedisplayChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentMethodAllowRedisplayChangedEvent` (`v1.payment_method.allow_redisplay_changed`) event notification.
        """
        self._register(
            "v1.payment_method.allow_redisplay_changed",
            func,
        )
        return func

    def on_v1_payment_method_attached(
        self,
        func: "Callable[[V1PaymentMethodAttachedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentMethodAttachedEvent` (`v1.payment_method.attached`) event notification.
        """
        self._register(
            "v1.payment_method.attached",
            func,
        )
        return func

    def on_v1_payment_method_automatically_updated(
        self,
        func: "Callable[[V1PaymentMethodAutomaticallyUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentMethodAutomaticallyUpdatedEvent` (`v1.payment_method.automatically_updated`) event notification.
        """
        self._register(
            "v1.payment_method.automatically_updated",
            func,
        )
        return func

    def on_v1_payment_method_created(
        self,
        func: "Callable[[V1PaymentMethodCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentMethodCreatedEvent` (`v1.payment_method.created`) event notification.
        """
        self._register(
            "v1.payment_method.created",
            func,
        )
        return func

    def on_v1_payment_method_detached(
        self,
        func: "Callable[[V1PaymentMethodDetachedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentMethodDetachedEvent` (`v1.payment_method.detached`) event notification.
        """
        self._register(
            "v1.payment_method.detached",
            func,
        )
        return func

    def on_v1_payment_method_updated(
        self,
        func: "Callable[[V1PaymentMethodUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PaymentMethodUpdatedEvent` (`v1.payment_method.updated`) event notification.
        """
        self._register(
            "v1.payment_method.updated",
            func,
        )
        return func

    def on_v1_payout_canceled(
        self,
        func: "Callable[[V1PayoutCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PayoutCanceledEvent` (`v1.payout.canceled`) event notification.
        """
        self._register(
            "v1.payout.canceled",
            func,
        )
        return func

    def on_v1_payout_created(
        self,
        func: "Callable[[V1PayoutCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PayoutCreatedEvent` (`v1.payout.created`) event notification.
        """
        self._register(
            "v1.payout.created",
            func,
        )
        return func

    def on_v1_payout_failed(
        self,
        func: "Callable[[V1PayoutFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PayoutFailedEvent` (`v1.payout.failed`) event notification.
        """
        self._register(
            "v1.payout.failed",
            func,
        )
        return func

    def on_v1_payout_in_transit(
        self,
        func: "Callable[[V1PayoutInTransitEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PayoutInTransitEvent` (`v1.payout.in_transit`) event notification.
        """
        self._register(
            "v1.payout.in_transit",
            func,
        )
        return func

    def on_v1_payout_paid(
        self,
        func: "Callable[[V1PayoutPaidEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PayoutPaidEvent` (`v1.payout.paid`) event notification.
        """
        self._register(
            "v1.payout.paid",
            func,
        )
        return func

    def on_v1_payout_reconciliation_completed(
        self,
        func: "Callable[[V1PayoutReconciliationCompletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PayoutReconciliationCompletedEvent` (`v1.payout.reconciliation_completed`) event notification.
        """
        self._register(
            "v1.payout.reconciliation_completed",
            func,
        )
        return func

    def on_v1_payout_updated(
        self,
        func: "Callable[[V1PayoutUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PayoutUpdatedEvent` (`v1.payout.updated`) event notification.
        """
        self._register(
            "v1.payout.updated",
            func,
        )
        return func

    def on_v1_person_address_changed(
        self,
        func: "Callable[[V1PersonAddressChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PersonAddressChangedEvent` (`v1.person.address_changed`) event notification.
        """
        self._register(
            "v1.person.address_changed",
            func,
        )
        return func

    def on_v1_person_created(
        self,
        func: "Callable[[V1PersonCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PersonCreatedEvent` (`v1.person.created`) event notification.
        """
        self._register(
            "v1.person.created",
            func,
        )
        return func

    def on_v1_person_deleted(
        self,
        func: "Callable[[V1PersonDeletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PersonDeletedEvent` (`v1.person.deleted`) event notification.
        """
        self._register(
            "v1.person.deleted",
            func,
        )
        return func

    def on_v1_person_id_number_changed(
        self,
        func: "Callable[[V1PersonIdNumberChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PersonIdNumberChangedEvent` (`v1.person.id_number_changed`) event notification.
        """
        self._register(
            "v1.person.id_number_changed",
            func,
        )
        return func

    def on_v1_person_relationship_changed(
        self,
        func: "Callable[[V1PersonRelationshipChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PersonRelationshipChangedEvent` (`v1.person.relationship_changed`) event notification.
        """
        self._register(
            "v1.person.relationship_changed",
            func,
        )
        return func

    def on_v1_person_requirements_changed(
        self,
        func: "Callable[[V1PersonRequirementsChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PersonRequirementsChangedEvent` (`v1.person.requirements_changed`) event notification.
        """
        self._register(
            "v1.person.requirements_changed",
            func,
        )
        return func

    def on_v1_person_updated(
        self,
        func: "Callable[[V1PersonUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PersonUpdatedEvent` (`v1.person.updated`) event notification.
        """
        self._register(
            "v1.person.updated",
            func,
        )
        return func

    def on_v1_plan_created(
        self,
        func: "Callable[[V1PlanCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PlanCreatedEvent` (`v1.plan.created`) event notification.
        """
        self._register(
            "v1.plan.created",
            func,
        )
        return func

    def on_v1_plan_deleted(
        self,
        func: "Callable[[V1PlanDeletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PlanDeletedEvent` (`v1.plan.deleted`) event notification.
        """
        self._register(
            "v1.plan.deleted",
            func,
        )
        return func

    def on_v1_plan_updated(
        self,
        func: "Callable[[V1PlanUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PlanUpdatedEvent` (`v1.plan.updated`) event notification.
        """
        self._register(
            "v1.plan.updated",
            func,
        )
        return func

    def on_v1_price_activated(
        self,
        func: "Callable[[V1PriceActivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PriceActivatedEvent` (`v1.price.activated`) event notification.
        """
        self._register(
            "v1.price.activated",
            func,
        )
        return func

    def on_v1_price_created(
        self,
        func: "Callable[[V1PriceCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PriceCreatedEvent` (`v1.price.created`) event notification.
        """
        self._register(
            "v1.price.created",
            func,
        )
        return func

    def on_v1_price_deactivated(
        self,
        func: "Callable[[V1PriceDeactivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PriceDeactivatedEvent` (`v1.price.deactivated`) event notification.
        """
        self._register(
            "v1.price.deactivated",
            func,
        )
        return func

    def on_v1_price_deleted(
        self,
        func: "Callable[[V1PriceDeletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PriceDeletedEvent` (`v1.price.deleted`) event notification.
        """
        self._register(
            "v1.price.deleted",
            func,
        )
        return func

    def on_v1_price_lookup_key_changed(
        self,
        func: "Callable[[V1PriceLookupKeyChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PriceLookupKeyChangedEvent` (`v1.price.lookup_key_changed`) event notification.
        """
        self._register(
            "v1.price.lookup_key_changed",
            func,
        )
        return func

    def on_v1_price_tax_behavior_changed(
        self,
        func: "Callable[[V1PriceTaxBehaviorChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PriceTaxBehaviorChangedEvent` (`v1.price.tax_behavior_changed`) event notification.
        """
        self._register(
            "v1.price.tax_behavior_changed",
            func,
        )
        return func

    def on_v1_price_updated(
        self,
        func: "Callable[[V1PriceUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PriceUpdatedEvent` (`v1.price.updated`) event notification.
        """
        self._register(
            "v1.price.updated",
            func,
        )
        return func

    def on_v1_product_activated(
        self,
        func: "Callable[[V1ProductActivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ProductActivatedEvent` (`v1.product.activated`) event notification.
        """
        self._register(
            "v1.product.activated",
            func,
        )
        return func

    def on_v1_product_created(
        self,
        func: "Callable[[V1ProductCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ProductCreatedEvent` (`v1.product.created`) event notification.
        """
        self._register(
            "v1.product.created",
            func,
        )
        return func

    def on_v1_product_deactivated(
        self,
        func: "Callable[[V1ProductDeactivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ProductDeactivatedEvent` (`v1.product.deactivated`) event notification.
        """
        self._register(
            "v1.product.deactivated",
            func,
        )
        return func

    def on_v1_product_default_price_changed(
        self,
        func: "Callable[[V1ProductDefaultPriceChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ProductDefaultPriceChangedEvent` (`v1.product.default_price_changed`) event notification.
        """
        self._register(
            "v1.product.default_price_changed",
            func,
        )
        return func

    def on_v1_product_deleted(
        self,
        func: "Callable[[V1ProductDeletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ProductDeletedEvent` (`v1.product.deleted`) event notification.
        """
        self._register(
            "v1.product.deleted",
            func,
        )
        return func

    def on_v1_product_tax_code_changed(
        self,
        func: "Callable[[V1ProductTaxCodeChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ProductTaxCodeChangedEvent` (`v1.product.tax_code_changed`) event notification.
        """
        self._register(
            "v1.product.tax_code_changed",
            func,
        )
        return func

    def on_v1_product_updated(
        self,
        func: "Callable[[V1ProductUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ProductUpdatedEvent` (`v1.product.updated`) event notification.
        """
        self._register(
            "v1.product.updated",
            func,
        )
        return func

    def on_v1_promotion_code_created(
        self,
        func: "Callable[[V1PromotionCodeCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PromotionCodeCreatedEvent` (`v1.promotion_code.created`) event notification.
        """
        self._register(
            "v1.promotion_code.created",
            func,
        )
        return func

    def on_v1_promotion_code_fully_redeemed(
        self,
        func: "Callable[[V1PromotionCodeFullyRedeemedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PromotionCodeFullyRedeemedEvent` (`v1.promotion_code.fully_redeemed`) event notification.
        """
        self._register(
            "v1.promotion_code.fully_redeemed",
            func,
        )
        return func

    def on_v1_promotion_code_updated(
        self,
        func: "Callable[[V1PromotionCodeUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1PromotionCodeUpdatedEvent` (`v1.promotion_code.updated`) event notification.
        """
        self._register(
            "v1.promotion_code.updated",
            func,
        )
        return func

    def on_v1_quote_accepted(
        self,
        func: "Callable[[V1QuoteAcceptedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1QuoteAcceptedEvent` (`v1.quote.accepted`) event notification.
        """
        self._register(
            "v1.quote.accepted",
            func,
        )
        return func

    def on_v1_quote_canceled(
        self,
        func: "Callable[[V1QuoteCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1QuoteCanceledEvent` (`v1.quote.canceled`) event notification.
        """
        self._register(
            "v1.quote.canceled",
            func,
        )
        return func

    def on_v1_quote_created(
        self,
        func: "Callable[[V1QuoteCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1QuoteCreatedEvent` (`v1.quote.created`) event notification.
        """
        self._register(
            "v1.quote.created",
            func,
        )
        return func

    def on_v1_quote_finalized(
        self,
        func: "Callable[[V1QuoteFinalizedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1QuoteFinalizedEvent` (`v1.quote.finalized`) event notification.
        """
        self._register(
            "v1.quote.finalized",
            func,
        )
        return func

    def on_v1_radar_early_fraud_warning_actionable_changed(
        self,
        func: "Callable[[V1RadarEarlyFraudWarningActionableChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1RadarEarlyFraudWarningActionableChangedEvent` (`v1.radar.early_fraud_warning.actionable_changed`) event notification.
        """
        self._register(
            "v1.radar.early_fraud_warning.actionable_changed",
            func,
        )
        return func

    def on_v1_radar_early_fraud_warning_created(
        self,
        func: "Callable[[V1RadarEarlyFraudWarningCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1RadarEarlyFraudWarningCreatedEvent` (`v1.radar.early_fraud_warning.created`) event notification.
        """
        self._register(
            "v1.radar.early_fraud_warning.created",
            func,
        )
        return func

    def on_v1_radar_early_fraud_warning_updated(
        self,
        func: "Callable[[V1RadarEarlyFraudWarningUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1RadarEarlyFraudWarningUpdatedEvent` (`v1.radar.early_fraud_warning.updated`) event notification.
        """
        self._register(
            "v1.radar.early_fraud_warning.updated",
            func,
        )
        return func

    def on_v1_refund_canceled(
        self,
        func: "Callable[[V1RefundCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1RefundCanceledEvent` (`v1.refund.canceled`) event notification.
        """
        self._register(
            "v1.refund.canceled",
            func,
        )
        return func

    def on_v1_refund_created(
        self,
        func: "Callable[[V1RefundCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1RefundCreatedEvent` (`v1.refund.created`) event notification.
        """
        self._register(
            "v1.refund.created",
            func,
        )
        return func

    def on_v1_refund_failed(
        self,
        func: "Callable[[V1RefundFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1RefundFailedEvent` (`v1.refund.failed`) event notification.
        """
        self._register(
            "v1.refund.failed",
            func,
        )
        return func

    def on_v1_refund_pending(
        self,
        func: "Callable[[V1RefundPendingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1RefundPendingEvent` (`v1.refund.pending`) event notification.
        """
        self._register(
            "v1.refund.pending",
            func,
        )
        return func

    def on_v1_refund_requires_action(
        self,
        func: "Callable[[V1RefundRequiresActionEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1RefundRequiresActionEvent` (`v1.refund.requires_action`) event notification.
        """
        self._register(
            "v1.refund.requires_action",
            func,
        )
        return func

    def on_v1_refund_succeeded(
        self,
        func: "Callable[[V1RefundSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1RefundSucceededEvent` (`v1.refund.succeeded`) event notification.
        """
        self._register(
            "v1.refund.succeeded",
            func,
        )
        return func

    def on_v1_refund_updated(
        self,
        func: "Callable[[V1RefundUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1RefundUpdatedEvent` (`v1.refund.updated`) event notification.
        """
        self._register(
            "v1.refund.updated",
            func,
        )
        return func

    def on_v1_reporting_report_type_data_available(
        self,
        func: "Callable[[V1ReportingReportTypeDataAvailableEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ReportingReportTypeDataAvailableEvent` (`v1.reporting.report_type.data_available`) event notification.
        """
        self._register(
            "v1.reporting.report_type.data_available",
            func,
        )
        return func

    def on_v1_reserve_hold_release_schedule_changed(
        self,
        func: "Callable[[V1ReserveHoldReleaseScheduleChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ReserveHoldReleaseScheduleChangedEvent` (`v1.reserve.hold.release_schedule_changed`) event notification.
        """
        self._register(
            "v1.reserve.hold.release_schedule_changed",
            func,
        )
        return func

    def on_v1_reserve_plan_percent_changed(
        self,
        func: "Callable[[V1ReservePlanPercentChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ReservePlanPercentChangedEvent` (`v1.reserve.plan.percent_changed`) event notification.
        """
        self._register(
            "v1.reserve.plan.percent_changed",
            func,
        )
        return func

    def on_v1_review_approved(
        self,
        func: "Callable[[V1ReviewApprovedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ReviewApprovedEvent` (`v1.review.approved`) event notification.
        """
        self._register(
            "v1.review.approved",
            func,
        )
        return func

    def on_v1_review_closed(
        self,
        func: "Callable[[V1ReviewClosedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ReviewClosedEvent` (`v1.review.closed`) event notification.
        """
        self._register(
            "v1.review.closed",
            func,
        )
        return func

    def on_v1_review_opened(
        self,
        func: "Callable[[V1ReviewOpenedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1ReviewOpenedEvent` (`v1.review.opened`) event notification.
        """
        self._register(
            "v1.review.opened",
            func,
        )
        return func

    def on_v1_setup_intent_canceled(
        self,
        func: "Callable[[V1SetupIntentCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SetupIntentCanceledEvent` (`v1.setup_intent.canceled`) event notification.
        """
        self._register(
            "v1.setup_intent.canceled",
            func,
        )
        return func

    def on_v1_setup_intent_created(
        self,
        func: "Callable[[V1SetupIntentCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SetupIntentCreatedEvent` (`v1.setup_intent.created`) event notification.
        """
        self._register(
            "v1.setup_intent.created",
            func,
        )
        return func

    def on_v1_setup_intent_processing(
        self,
        func: "Callable[[V1SetupIntentProcessingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SetupIntentProcessingEvent` (`v1.setup_intent.processing`) event notification.
        """
        self._register(
            "v1.setup_intent.processing",
            func,
        )
        return func

    def on_v1_setup_intent_requires_action(
        self,
        func: "Callable[[V1SetupIntentRequiresActionEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SetupIntentRequiresActionEvent` (`v1.setup_intent.requires_action`) event notification.
        """
        self._register(
            "v1.setup_intent.requires_action",
            func,
        )
        return func

    def on_v1_setup_intent_requires_confirmation(
        self,
        func: "Callable[[V1SetupIntentRequiresConfirmationEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SetupIntentRequiresConfirmationEvent` (`v1.setup_intent.requires_confirmation`) event notification.
        """
        self._register(
            "v1.setup_intent.requires_confirmation",
            func,
        )
        return func

    def on_v1_setup_intent_requires_payment_method(
        self,
        func: "Callable[[V1SetupIntentRequiresPaymentMethodEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SetupIntentRequiresPaymentMethodEvent` (`v1.setup_intent.requires_payment_method`) event notification.
        """
        self._register(
            "v1.setup_intent.requires_payment_method",
            func,
        )
        return func

    def on_v1_setup_intent_setup_failed(
        self,
        func: "Callable[[V1SetupIntentSetupFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SetupIntentSetupFailedEvent` (`v1.setup_intent.setup_failed`) event notification.
        """
        self._register(
            "v1.setup_intent.setup_failed",
            func,
        )
        return func

    def on_v1_setup_intent_succeeded(
        self,
        func: "Callable[[V1SetupIntentSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SetupIntentSucceededEvent` (`v1.setup_intent.succeeded`) event notification.
        """
        self._register(
            "v1.setup_intent.succeeded",
            func,
        )
        return func

    def on_v1_sigma_scheduled_query_run_created(
        self,
        func: "Callable[[V1SigmaScheduledQueryRunCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SigmaScheduledQueryRunCreatedEvent` (`v1.sigma.scheduled_query_run.created`) event notification.
        """
        self._register(
            "v1.sigma.scheduled_query_run.created",
            func,
        )
        return func

    def on_v1_source_canceled(
        self,
        func: "Callable[[V1SourceCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SourceCanceledEvent` (`v1.source.canceled`) event notification.
        """
        self._register(
            "v1.source.canceled",
            func,
        )
        return func

    def on_v1_source_chargeable(
        self,
        func: "Callable[[V1SourceChargeableEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SourceChargeableEvent` (`v1.source.chargeable`) event notification.
        """
        self._register(
            "v1.source.chargeable",
            func,
        )
        return func

    def on_v1_source_consumed(
        self,
        func: "Callable[[V1SourceConsumedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SourceConsumedEvent` (`v1.source.consumed`) event notification.
        """
        self._register(
            "v1.source.consumed",
            func,
        )
        return func

    def on_v1_source_failed(
        self,
        func: "Callable[[V1SourceFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SourceFailedEvent` (`v1.source.failed`) event notification.
        """
        self._register(
            "v1.source.failed",
            func,
        )
        return func

    def on_v1_source_mandate_notification_pending(
        self,
        func: "Callable[[V1SourceMandateNotificationPendingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SourceMandateNotificationPendingEvent` (`v1.source.mandate_notification.pending`) event notification.
        """
        self._register(
            "v1.source.mandate_notification.pending",
            func,
        )
        return func

    def on_v1_source_mandate_notification_submitted(
        self,
        func: "Callable[[V1SourceMandateNotificationSubmittedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SourceMandateNotificationSubmittedEvent` (`v1.source.mandate_notification.submitted`) event notification.
        """
        self._register(
            "v1.source.mandate_notification.submitted",
            func,
        )
        return func

    def on_v1_source_mandate_revoked(
        self,
        func: "Callable[[V1SourceMandateRevokedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SourceMandateRevokedEvent` (`v1.source.mandate_revoked`) event notification.
        """
        self._register(
            "v1.source.mandate_revoked",
            func,
        )
        return func

    def on_v1_source_pending(
        self,
        func: "Callable[[V1SourcePendingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SourcePendingEvent` (`v1.source.pending`) event notification.
        """
        self._register(
            "v1.source.pending",
            func,
        )
        return func

    def on_v1_source_refund_attributes_required(
        self,
        func: "Callable[[V1SourceRefundAttributesRequiredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SourceRefundAttributesRequiredEvent` (`v1.source.refund_attributes_required`) event notification.
        """
        self._register(
            "v1.source.refund_attributes_required",
            func,
        )
        return func

    def on_v1_source_transaction_failed(
        self,
        func: "Callable[[V1SourceTransactionFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SourceTransactionFailedEvent` (`v1.source.transaction.failed`) event notification.
        """
        self._register(
            "v1.source.transaction.failed",
            func,
        )
        return func

    def on_v1_source_transaction_pending(
        self,
        func: "Callable[[V1SourceTransactionPendingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SourceTransactionPendingEvent` (`v1.source.transaction.pending`) event notification.
        """
        self._register(
            "v1.source.transaction.pending",
            func,
        )
        return func

    def on_v1_source_transaction_succeeded(
        self,
        func: "Callable[[V1SourceTransactionSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SourceTransactionSucceededEvent` (`v1.source.transaction.succeeded`) event notification.
        """
        self._register(
            "v1.source.transaction.succeeded",
            func,
        )
        return func

    def on_v1_subscription_schedule_aborted(
        self,
        func: "Callable[[V1SubscriptionScheduleAbortedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SubscriptionScheduleAbortedEvent` (`v1.subscription_schedule.aborted`) event notification.
        """
        self._register(
            "v1.subscription_schedule.aborted",
            func,
        )
        return func

    def on_v1_subscription_schedule_canceled(
        self,
        func: "Callable[[V1SubscriptionScheduleCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SubscriptionScheduleCanceledEvent` (`v1.subscription_schedule.canceled`) event notification.
        """
        self._register(
            "v1.subscription_schedule.canceled",
            func,
        )
        return func

    def on_v1_subscription_schedule_completed(
        self,
        func: "Callable[[V1SubscriptionScheduleCompletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SubscriptionScheduleCompletedEvent` (`v1.subscription_schedule.completed`) event notification.
        """
        self._register(
            "v1.subscription_schedule.completed",
            func,
        )
        return func

    def on_v1_subscription_schedule_created(
        self,
        func: "Callable[[V1SubscriptionScheduleCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SubscriptionScheduleCreatedEvent` (`v1.subscription_schedule.created`) event notification.
        """
        self._register(
            "v1.subscription_schedule.created",
            func,
        )
        return func

    def on_v1_subscription_schedule_expiring(
        self,
        func: "Callable[[V1SubscriptionScheduleExpiringEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SubscriptionScheduleExpiringEvent` (`v1.subscription_schedule.expiring`) event notification.
        """
        self._register(
            "v1.subscription_schedule.expiring",
            func,
        )
        return func

    def on_v1_subscription_schedule_phase_added(
        self,
        func: "Callable[[V1SubscriptionSchedulePhaseAddedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SubscriptionSchedulePhaseAddedEvent` (`v1.subscription_schedule.phase_added`) event notification.
        """
        self._register(
            "v1.subscription_schedule.phase_added",
            func,
        )
        return func

    def on_v1_subscription_schedule_phase_default_tax_rates_changed(
        self,
        func: "Callable[[V1SubscriptionSchedulePhaseDefaultTaxRatesChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SubscriptionSchedulePhaseDefaultTaxRatesChangedEvent` (`v1.subscription_schedule.phase_default_tax_rates_changed`) event notification.
        """
        self._register(
            "v1.subscription_schedule.phase_default_tax_rates_changed",
            func,
        )
        return func

    def on_v1_subscription_schedule_phase_end_date_changed(
        self,
        func: "Callable[[V1SubscriptionSchedulePhaseEndDateChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SubscriptionSchedulePhaseEndDateChangedEvent` (`v1.subscription_schedule.phase_end_date_changed`) event notification.
        """
        self._register(
            "v1.subscription_schedule.phase_end_date_changed",
            func,
        )
        return func

    def on_v1_subscription_schedule_phase_removed(
        self,
        func: "Callable[[V1SubscriptionSchedulePhaseRemovedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SubscriptionSchedulePhaseRemovedEvent` (`v1.subscription_schedule.phase_removed`) event notification.
        """
        self._register(
            "v1.subscription_schedule.phase_removed",
            func,
        )
        return func

    def on_v1_subscription_schedule_phase_started(
        self,
        func: "Callable[[V1SubscriptionSchedulePhaseStartedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SubscriptionSchedulePhaseStartedEvent` (`v1.subscription_schedule.phase_started`) event notification.
        """
        self._register(
            "v1.subscription_schedule.phase_started",
            func,
        )
        return func

    def on_v1_subscription_schedule_phase_trial_end_changed(
        self,
        func: "Callable[[V1SubscriptionSchedulePhaseTrialEndChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SubscriptionSchedulePhaseTrialEndChangedEvent` (`v1.subscription_schedule.phase_trial_end_changed`) event notification.
        """
        self._register(
            "v1.subscription_schedule.phase_trial_end_changed",
            func,
        )
        return func

    def on_v1_subscription_schedule_released(
        self,
        func: "Callable[[V1SubscriptionScheduleReleasedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SubscriptionScheduleReleasedEvent` (`v1.subscription_schedule.released`) event notification.
        """
        self._register(
            "v1.subscription_schedule.released",
            func,
        )
        return func

    def on_v1_subscription_schedule_updated(
        self,
        func: "Callable[[V1SubscriptionScheduleUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1SubscriptionScheduleUpdatedEvent` (`v1.subscription_schedule.updated`) event notification.
        """
        self._register(
            "v1.subscription_schedule.updated",
            func,
        )
        return func

    def on_v1_tax_rate_activated(
        self,
        func: "Callable[[V1TaxRateActivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TaxRateActivatedEvent` (`v1.tax_rate.activated`) event notification.
        """
        self._register(
            "v1.tax_rate.activated",
            func,
        )
        return func

    def on_v1_tax_rate_created(
        self,
        func: "Callable[[V1TaxRateCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TaxRateCreatedEvent` (`v1.tax_rate.created`) event notification.
        """
        self._register(
            "v1.tax_rate.created",
            func,
        )
        return func

    def on_v1_tax_rate_deactivated(
        self,
        func: "Callable[[V1TaxRateDeactivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TaxRateDeactivatedEvent` (`v1.tax_rate.deactivated`) event notification.
        """
        self._register(
            "v1.tax_rate.deactivated",
            func,
        )
        return func

    def on_v1_tax_rate_updated(
        self,
        func: "Callable[[V1TaxRateUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TaxRateUpdatedEvent` (`v1.tax_rate.updated`) event notification.
        """
        self._register(
            "v1.tax_rate.updated",
            func,
        )
        return func

    def on_v1_tax_settings_active(
        self,
        func: "Callable[[V1TaxSettingsActiveEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TaxSettingsActiveEvent` (`v1.tax.settings.active`) event notification.
        """
        self._register(
            "v1.tax.settings.active",
            func,
        )
        return func

    def on_v1_tax_settings_pending(
        self,
        func: "Callable[[V1TaxSettingsPendingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TaxSettingsPendingEvent` (`v1.tax.settings.pending`) event notification.
        """
        self._register(
            "v1.tax.settings.pending",
            func,
        )
        return func

    def on_v1_tax_settings_updated(
        self,
        func: "Callable[[V1TaxSettingsUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TaxSettingsUpdatedEvent` (`v1.tax.settings.updated`) event notification.
        """
        self._register(
            "v1.tax.settings.updated",
            func,
        )
        return func

    def on_v1_terminal_reader_action_failed(
        self,
        func: "Callable[[V1TerminalReaderActionFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TerminalReaderActionFailedEvent` (`v1.terminal.reader.action_failed`) event notification.
        """
        self._register(
            "v1.terminal.reader.action_failed",
            func,
        )
        return func

    def on_v1_terminal_reader_action_succeeded(
        self,
        func: "Callable[[V1TerminalReaderActionSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TerminalReaderActionSucceededEvent` (`v1.terminal.reader.action_succeeded`) event notification.
        """
        self._register(
            "v1.terminal.reader.action_succeeded",
            func,
        )
        return func

    def on_v1_terminal_reader_action_updated(
        self,
        func: "Callable[[V1TerminalReaderActionUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TerminalReaderActionUpdatedEvent` (`v1.terminal.reader.action_updated`) event notification.
        """
        self._register(
            "v1.terminal.reader.action_updated",
            func,
        )
        return func

    def on_v1_test_helpers_test_clock_advancing(
        self,
        func: "Callable[[V1TestHelpersTestClockAdvancingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TestHelpersTestClockAdvancingEvent` (`v1.test_helpers.test_clock.advancing`) event notification.
        """
        self._register(
            "v1.test_helpers.test_clock.advancing",
            func,
        )
        return func

    def on_v1_test_helpers_test_clock_created(
        self,
        func: "Callable[[V1TestHelpersTestClockCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TestHelpersTestClockCreatedEvent` (`v1.test_helpers.test_clock.created`) event notification.
        """
        self._register(
            "v1.test_helpers.test_clock.created",
            func,
        )
        return func

    def on_v1_test_helpers_test_clock_deleted(
        self,
        func: "Callable[[V1TestHelpersTestClockDeletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TestHelpersTestClockDeletedEvent` (`v1.test_helpers.test_clock.deleted`) event notification.
        """
        self._register(
            "v1.test_helpers.test_clock.deleted",
            func,
        )
        return func

    def on_v1_test_helpers_test_clock_internal_failure(
        self,
        func: "Callable[[V1TestHelpersTestClockInternalFailureEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TestHelpersTestClockInternalFailureEvent` (`v1.test_helpers.test_clock.internal_failure`) event notification.
        """
        self._register(
            "v1.test_helpers.test_clock.internal_failure",
            func,
        )
        return func

    def on_v1_test_helpers_test_clock_ready(
        self,
        func: "Callable[[V1TestHelpersTestClockReadyEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TestHelpersTestClockReadyEvent` (`v1.test_helpers.test_clock.ready`) event notification.
        """
        self._register(
            "v1.test_helpers.test_clock.ready",
            func,
        )
        return func

    def on_v1_topup_canceled(
        self,
        func: "Callable[[V1TopupCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TopupCanceledEvent` (`v1.topup.canceled`) event notification.
        """
        self._register(
            "v1.topup.canceled",
            func,
        )
        return func

    def on_v1_topup_created(
        self,
        func: "Callable[[V1TopupCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TopupCreatedEvent` (`v1.topup.created`) event notification.
        """
        self._register(
            "v1.topup.created",
            func,
        )
        return func

    def on_v1_topup_failed(
        self,
        func: "Callable[[V1TopupFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TopupFailedEvent` (`v1.topup.failed`) event notification.
        """
        self._register(
            "v1.topup.failed",
            func,
        )
        return func

    def on_v1_topup_reversed(
        self,
        func: "Callable[[V1TopupReversedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TopupReversedEvent` (`v1.topup.reversed`) event notification.
        """
        self._register(
            "v1.topup.reversed",
            func,
        )
        return func

    def on_v1_topup_succeeded(
        self,
        func: "Callable[[V1TopupSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TopupSucceededEvent` (`v1.topup.succeeded`) event notification.
        """
        self._register(
            "v1.topup.succeeded",
            func,
        )
        return func

    def on_v1_transfer_created(
        self,
        func: "Callable[[V1TransferCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TransferCreatedEvent` (`v1.transfer.created`) event notification.
        """
        self._register(
            "v1.transfer.created",
            func,
        )
        return func

    def on_v1_transfer_reversed(
        self,
        func: "Callable[[V1TransferReversedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TransferReversedEvent` (`v1.transfer.reversed`) event notification.
        """
        self._register(
            "v1.transfer.reversed",
            func,
        )
        return func

    def on_v1_transfer_updated(
        self,
        func: "Callable[[V1TransferUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TransferUpdatedEvent` (`v1.transfer.updated`) event notification.
        """
        self._register(
            "v1.transfer.updated",
            func,
        )
        return func

    def on_v1_treasury_received_debit_failed(
        self,
        func: "Callable[[V1TreasuryReceivedDebitFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TreasuryReceivedDebitFailedEvent` (`v1.treasury.received_debit.failed`) event notification.
        """
        self._register(
            "v1.treasury.received_debit.failed",
            func,
        )
        return func

    def on_v1_treasury_received_debit_succeeded(
        self,
        func: "Callable[[V1TreasuryReceivedDebitSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V1TreasuryReceivedDebitSucceededEvent` (`v1.treasury.received_debit.succeeded`) event notification.
        """
        self._register(
            "v1.treasury.received_debit.succeeded",
            func,
        )
        return func

    def on_v2_billing_contract_activated(
        self,
        func: "Callable[[V2BillingContractActivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractActivatedEvent` (`v2.billing.contract.activated`) event notification.
        """
        self._register(
            "v2.billing.contract.activated",
            func,
        )
        return func

    def on_v2_billing_contract_canceled(
        self,
        func: "Callable[[V2BillingContractCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractCanceledEvent` (`v2.billing.contract.canceled`) event notification.
        """
        self._register(
            "v2.billing.contract.canceled",
            func,
        )
        return func

    def on_v2_billing_contract_collection_blocked(
        self,
        func: "Callable[[V2BillingContractCollectionBlockedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractCollectionBlockedEvent` (`v2.billing.contract.collection_blocked`) event notification.
        """
        self._register(
            "v2.billing.contract.collection_blocked",
            func,
        )
        return func

    def on_v2_billing_contract_collection_current(
        self,
        func: "Callable[[V2BillingContractCollectionCurrentEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractCollectionCurrentEvent` (`v2.billing.contract.collection_current`) event notification.
        """
        self._register(
            "v2.billing.contract.collection_current",
            func,
        )
        return func

    def on_v2_billing_contract_collection_past_due(
        self,
        func: "Callable[[V2BillingContractCollectionPastDueEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractCollectionPastDueEvent` (`v2.billing.contract.collection_past_due`) event notification.
        """
        self._register(
            "v2.billing.contract.collection_past_due",
            func,
        )
        return func

    def on_v2_billing_contract_collection_unpaid(
        self,
        func: "Callable[[V2BillingContractCollectionUnpaidEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractCollectionUnpaidEvent` (`v2.billing.contract.collection_unpaid`) event notification.
        """
        self._register(
            "v2.billing.contract.collection_unpaid",
            func,
        )
        return func

    def on_v2_billing_contract_created(
        self,
        func: "Callable[[V2BillingContractCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractCreatedEvent` (`v2.billing.contract.created`) event notification.
        """
        self._register(
            "v2.billing.contract.created",
            func,
        )
        return func

    def on_v2_billing_contract_ended(
        self,
        func: "Callable[[V2BillingContractEndedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractEndedEvent` (`v2.billing.contract.ended`) event notification.
        """
        self._register(
            "v2.billing.contract.ended",
            func,
        )
        return func

    def on_v2_billing_contract_term_created(
        self,
        func: "Callable[[V2BillingContractTermCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractTermCreatedEvent` (`v2.billing.contract_term.created`) event notification.
        """
        self._register(
            "v2.billing.contract_term.created",
            func,
        )
        return func

    def on_v2_billing_contract_term_deleted(
        self,
        func: "Callable[[V2BillingContractTermDeletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractTermDeletedEvent` (`v2.billing.contract_term.deleted`) event notification.
        """
        self._register(
            "v2.billing.contract_term.deleted",
            func,
        )
        return func

    def on_v2_billing_contract_term_pricing_override_ended(
        self,
        func: "Callable[[V2BillingContractTermPricingOverrideEndedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractTermPricingOverrideEndedEvent` (`v2.billing.contract_term.pricing_override_ended`) event notification.
        """
        self._register(
            "v2.billing.contract_term.pricing_override_ended",
            func,
        )
        return func

    def on_v2_billing_contract_term_pricing_override_started(
        self,
        func: "Callable[[V2BillingContractTermPricingOverrideStartedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractTermPricingOverrideStartedEvent` (`v2.billing.contract_term.pricing_override_started`) event notification.
        """
        self._register(
            "v2.billing.contract_term.pricing_override_started",
            func,
        )
        return func

    def on_v2_billing_contract_term_recurring_price_ended(
        self,
        func: "Callable[[V2BillingContractTermRecurringPriceEndedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractTermRecurringPriceEndedEvent` (`v2.billing.contract_term.recurring_price_ended`) event notification.
        """
        self._register(
            "v2.billing.contract_term.recurring_price_ended",
            func,
        )
        return func

    def on_v2_billing_contract_term_recurring_price_started(
        self,
        func: "Callable[[V2BillingContractTermRecurringPriceStartedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractTermRecurringPriceStartedEvent` (`v2.billing.contract_term.recurring_price_started`) event notification.
        """
        self._register(
            "v2.billing.contract_term.recurring_price_started",
            func,
        )
        return func

    def on_v2_billing_contract_term_scheduled_fee_service_period_ended(
        self,
        func: "Callable[[V2BillingContractTermScheduledFeeServicePeriodEndedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractTermScheduledFeeServicePeriodEndedEvent` (`v2.billing.contract_term.scheduled_fee_service_period_ended`) event notification.
        """
        self._register(
            "v2.billing.contract_term.scheduled_fee_service_period_ended",
            func,
        )
        return func

    def on_v2_billing_contract_term_scheduled_fee_service_period_started(
        self,
        func: "Callable[[V2BillingContractTermScheduledFeeServicePeriodStartedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractTermScheduledFeeServicePeriodStartedEvent` (`v2.billing.contract_term.scheduled_fee_service_period_started`) event notification.
        """
        self._register(
            "v2.billing.contract_term.scheduled_fee_service_period_started",
            func,
        )
        return func

    def on_v2_billing_contract_term_updated(
        self,
        func: "Callable[[V2BillingContractTermUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractTermUpdatedEvent` (`v2.billing.contract_term.updated`) event notification.
        """
        self._register(
            "v2.billing.contract_term.updated",
            func,
        )
        return func

    def on_v2_billing_contract_updated(
        self,
        func: "Callable[[V2BillingContractUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingContractUpdatedEvent` (`v2.billing.contract.updated`) event notification.
        """
        self._register(
            "v2.billing.contract.updated",
            func,
        )
        return func

    def on_v2_billing_licensed_item_created(
        self,
        func: "Callable[[V2BillingLicensedItemCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingLicensedItemCreatedEvent` (`v2.billing.licensed_item.created`) event notification.
        """
        self._register(
            "v2.billing.licensed_item.created",
            func,
        )
        return func

    def on_v2_billing_licensed_item_updated(
        self,
        func: "Callable[[V2BillingLicensedItemUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingLicensedItemUpdatedEvent` (`v2.billing.licensed_item.updated`) event notification.
        """
        self._register(
            "v2.billing.licensed_item.updated",
            func,
        )
        return func

    def on_v2_billing_license_fee_created(
        self,
        func: "Callable[[V2BillingLicenseFeeCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingLicenseFeeCreatedEvent` (`v2.billing.license_fee.created`) event notification.
        """
        self._register(
            "v2.billing.license_fee.created",
            func,
        )
        return func

    def on_v2_billing_license_fee_updated(
        self,
        func: "Callable[[V2BillingLicenseFeeUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingLicenseFeeUpdatedEvent` (`v2.billing.license_fee.updated`) event notification.
        """
        self._register(
            "v2.billing.license_fee.updated",
            func,
        )
        return func

    def on_v2_billing_license_fee_version_created(
        self,
        func: "Callable[[V2BillingLicenseFeeVersionCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingLicenseFeeVersionCreatedEvent` (`v2.billing.license_fee_version.created`) event notification.
        """
        self._register(
            "v2.billing.license_fee_version.created",
            func,
        )
        return func

    def on_v2_billing_metered_item_created(
        self,
        func: "Callable[[V2BillingMeteredItemCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingMeteredItemCreatedEvent` (`v2.billing.metered_item.created`) event notification.
        """
        self._register(
            "v2.billing.metered_item.created",
            func,
        )
        return func

    def on_v2_billing_metered_item_updated(
        self,
        func: "Callable[[V2BillingMeteredItemUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingMeteredItemUpdatedEvent` (`v2.billing.metered_item.updated`) event notification.
        """
        self._register(
            "v2.billing.metered_item.updated",
            func,
        )
        return func

    def on_v2_billing_pricing_plan_component_created(
        self,
        func: "Callable[[V2BillingPricingPlanComponentCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingPricingPlanComponentCreatedEvent` (`v2.billing.pricing_plan_component.created`) event notification.
        """
        self._register(
            "v2.billing.pricing_plan_component.created",
            func,
        )
        return func

    def on_v2_billing_pricing_plan_component_updated(
        self,
        func: "Callable[[V2BillingPricingPlanComponentUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingPricingPlanComponentUpdatedEvent` (`v2.billing.pricing_plan_component.updated`) event notification.
        """
        self._register(
            "v2.billing.pricing_plan_component.updated",
            func,
        )
        return func

    def on_v2_billing_pricing_plan_created(
        self,
        func: "Callable[[V2BillingPricingPlanCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingPricingPlanCreatedEvent` (`v2.billing.pricing_plan.created`) event notification.
        """
        self._register(
            "v2.billing.pricing_plan.created",
            func,
        )
        return func

    def on_v2_billing_pricing_plan_subscription_collection_awaiting_customer_action(
        self,
        func: "Callable[[V2BillingPricingPlanSubscriptionCollectionAwaitingCustomerActionEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingPricingPlanSubscriptionCollectionAwaitingCustomerActionEvent` (`v2.billing.pricing_plan_subscription.collection_awaiting_customer_action`) event notification.
        """
        self._register(
            "v2.billing.pricing_plan_subscription.collection_awaiting_customer_action",
            func,
        )
        return func

    def on_v2_billing_pricing_plan_subscription_collection_current(
        self,
        func: "Callable[[V2BillingPricingPlanSubscriptionCollectionCurrentEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingPricingPlanSubscriptionCollectionCurrentEvent` (`v2.billing.pricing_plan_subscription.collection_current`) event notification.
        """
        self._register(
            "v2.billing.pricing_plan_subscription.collection_current",
            func,
        )
        return func

    def on_v2_billing_pricing_plan_subscription_collection_past_due(
        self,
        func: "Callable[[V2BillingPricingPlanSubscriptionCollectionPastDueEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingPricingPlanSubscriptionCollectionPastDueEvent` (`v2.billing.pricing_plan_subscription.collection_past_due`) event notification.
        """
        self._register(
            "v2.billing.pricing_plan_subscription.collection_past_due",
            func,
        )
        return func

    def on_v2_billing_pricing_plan_subscription_collection_paused(
        self,
        func: "Callable[[V2BillingPricingPlanSubscriptionCollectionPausedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingPricingPlanSubscriptionCollectionPausedEvent` (`v2.billing.pricing_plan_subscription.collection_paused`) event notification.
        """
        self._register(
            "v2.billing.pricing_plan_subscription.collection_paused",
            func,
        )
        return func

    def on_v2_billing_pricing_plan_subscription_collection_unpaid(
        self,
        func: "Callable[[V2BillingPricingPlanSubscriptionCollectionUnpaidEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingPricingPlanSubscriptionCollectionUnpaidEvent` (`v2.billing.pricing_plan_subscription.collection_unpaid`) event notification.
        """
        self._register(
            "v2.billing.pricing_plan_subscription.collection_unpaid",
            func,
        )
        return func

    def on_v2_billing_pricing_plan_subscription_servicing_activated(
        self,
        func: "Callable[[V2BillingPricingPlanSubscriptionServicingActivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingPricingPlanSubscriptionServicingActivatedEvent` (`v2.billing.pricing_plan_subscription.servicing_activated`) event notification.
        """
        self._register(
            "v2.billing.pricing_plan_subscription.servicing_activated",
            func,
        )
        return func

    def on_v2_billing_pricing_plan_subscription_servicing_canceled(
        self,
        func: "Callable[[V2BillingPricingPlanSubscriptionServicingCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingPricingPlanSubscriptionServicingCanceledEvent` (`v2.billing.pricing_plan_subscription.servicing_canceled`) event notification.
        """
        self._register(
            "v2.billing.pricing_plan_subscription.servicing_canceled",
            func,
        )
        return func

    def on_v2_billing_pricing_plan_subscription_servicing_paused(
        self,
        func: "Callable[[V2BillingPricingPlanSubscriptionServicingPausedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingPricingPlanSubscriptionServicingPausedEvent` (`v2.billing.pricing_plan_subscription.servicing_paused`) event notification.
        """
        self._register(
            "v2.billing.pricing_plan_subscription.servicing_paused",
            func,
        )
        return func

    def on_v2_billing_pricing_plan_updated(
        self,
        func: "Callable[[V2BillingPricingPlanUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingPricingPlanUpdatedEvent` (`v2.billing.pricing_plan.updated`) event notification.
        """
        self._register(
            "v2.billing.pricing_plan.updated",
            func,
        )
        return func

    def on_v2_billing_pricing_plan_version_created(
        self,
        func: "Callable[[V2BillingPricingPlanVersionCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingPricingPlanVersionCreatedEvent` (`v2.billing.pricing_plan_version.created`) event notification.
        """
        self._register(
            "v2.billing.pricing_plan_version.created",
            func,
        )
        return func

    def on_v2_billing_rate_card_created(
        self,
        func: "Callable[[V2BillingRateCardCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingRateCardCreatedEvent` (`v2.billing.rate_card.created`) event notification.
        """
        self._register(
            "v2.billing.rate_card.created",
            func,
        )
        return func

    def on_v2_billing_rate_card_custom_pricing_unit_overage_rate_created(
        self,
        func: "Callable[[V2BillingRateCardCustomPricingUnitOverageRateCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingRateCardCustomPricingUnitOverageRateCreatedEvent` (`v2.billing.rate_card_custom_pricing_unit_overage_rate.created`) event notification.
        """
        self._register(
            "v2.billing.rate_card_custom_pricing_unit_overage_rate.created",
            func,
        )
        return func

    def on_v2_billing_rate_card_rate_created(
        self,
        func: "Callable[[V2BillingRateCardRateCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingRateCardRateCreatedEvent` (`v2.billing.rate_card_rate.created`) event notification.
        """
        self._register(
            "v2.billing.rate_card_rate.created",
            func,
        )
        return func

    def on_v2_billing_rate_card_subscription_activated(
        self,
        func: "Callable[[V2BillingRateCardSubscriptionActivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingRateCardSubscriptionActivatedEvent` (`v2.billing.rate_card_subscription.activated`) event notification.
        """
        self._register(
            "v2.billing.rate_card_subscription.activated",
            func,
        )
        return func

    def on_v2_billing_rate_card_subscription_canceled(
        self,
        func: "Callable[[V2BillingRateCardSubscriptionCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingRateCardSubscriptionCanceledEvent` (`v2.billing.rate_card_subscription.canceled`) event notification.
        """
        self._register(
            "v2.billing.rate_card_subscription.canceled",
            func,
        )
        return func

    def on_v2_billing_rate_card_subscription_collection_awaiting_customer_action(
        self,
        func: "Callable[[V2BillingRateCardSubscriptionCollectionAwaitingCustomerActionEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingRateCardSubscriptionCollectionAwaitingCustomerActionEvent` (`v2.billing.rate_card_subscription.collection_awaiting_customer_action`) event notification.
        """
        self._register(
            "v2.billing.rate_card_subscription.collection_awaiting_customer_action",
            func,
        )
        return func

    def on_v2_billing_rate_card_subscription_collection_current(
        self,
        func: "Callable[[V2BillingRateCardSubscriptionCollectionCurrentEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingRateCardSubscriptionCollectionCurrentEvent` (`v2.billing.rate_card_subscription.collection_current`) event notification.
        """
        self._register(
            "v2.billing.rate_card_subscription.collection_current",
            func,
        )
        return func

    def on_v2_billing_rate_card_subscription_collection_past_due(
        self,
        func: "Callable[[V2BillingRateCardSubscriptionCollectionPastDueEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingRateCardSubscriptionCollectionPastDueEvent` (`v2.billing.rate_card_subscription.collection_past_due`) event notification.
        """
        self._register(
            "v2.billing.rate_card_subscription.collection_past_due",
            func,
        )
        return func

    def on_v2_billing_rate_card_subscription_collection_paused(
        self,
        func: "Callable[[V2BillingRateCardSubscriptionCollectionPausedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingRateCardSubscriptionCollectionPausedEvent` (`v2.billing.rate_card_subscription.collection_paused`) event notification.
        """
        self._register(
            "v2.billing.rate_card_subscription.collection_paused",
            func,
        )
        return func

    def on_v2_billing_rate_card_subscription_collection_unpaid(
        self,
        func: "Callable[[V2BillingRateCardSubscriptionCollectionUnpaidEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingRateCardSubscriptionCollectionUnpaidEvent` (`v2.billing.rate_card_subscription.collection_unpaid`) event notification.
        """
        self._register(
            "v2.billing.rate_card_subscription.collection_unpaid",
            func,
        )
        return func

    def on_v2_billing_rate_card_subscription_servicing_activated(
        self,
        func: "Callable[[V2BillingRateCardSubscriptionServicingActivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingRateCardSubscriptionServicingActivatedEvent` (`v2.billing.rate_card_subscription.servicing_activated`) event notification.
        """
        self._register(
            "v2.billing.rate_card_subscription.servicing_activated",
            func,
        )
        return func

    def on_v2_billing_rate_card_subscription_servicing_canceled(
        self,
        func: "Callable[[V2BillingRateCardSubscriptionServicingCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingRateCardSubscriptionServicingCanceledEvent` (`v2.billing.rate_card_subscription.servicing_canceled`) event notification.
        """
        self._register(
            "v2.billing.rate_card_subscription.servicing_canceled",
            func,
        )
        return func

    def on_v2_billing_rate_card_subscription_servicing_paused(
        self,
        func: "Callable[[V2BillingRateCardSubscriptionServicingPausedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingRateCardSubscriptionServicingPausedEvent` (`v2.billing.rate_card_subscription.servicing_paused`) event notification.
        """
        self._register(
            "v2.billing.rate_card_subscription.servicing_paused",
            func,
        )
        return func

    def on_v2_billing_rate_card_updated(
        self,
        func: "Callable[[V2BillingRateCardUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingRateCardUpdatedEvent` (`v2.billing.rate_card.updated`) event notification.
        """
        self._register(
            "v2.billing.rate_card.updated",
            func,
        )
        return func

    def on_v2_billing_rate_card_version_created(
        self,
        func: "Callable[[V2BillingRateCardVersionCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2BillingRateCardVersionCreatedEvent` (`v2.billing.rate_card_version.created`) event notification.
        """
        self._register(
            "v2.billing.rate_card_version.created",
            func,
        )
        return func

    def on_v2_commerce_product_catalog_imports_failed(
        self,
        func: "Callable[[V2CommerceProductCatalogImportsFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CommerceProductCatalogImportsFailedEvent` (`v2.commerce.product_catalog.imports.failed`) event notification.
        """
        self._register(
            "v2.commerce.product_catalog.imports.failed",
            func,
        )
        return func

    def on_v2_commerce_product_catalog_imports_processing(
        self,
        func: "Callable[[V2CommerceProductCatalogImportsProcessingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CommerceProductCatalogImportsProcessingEvent` (`v2.commerce.product_catalog.imports.processing`) event notification.
        """
        self._register(
            "v2.commerce.product_catalog.imports.processing",
            func,
        )
        return func

    def on_v2_commerce_product_catalog_imports_succeeded(
        self,
        func: "Callable[[V2CommerceProductCatalogImportsSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CommerceProductCatalogImportsSucceededEvent` (`v2.commerce.product_catalog.imports.succeeded`) event notification.
        """
        self._register(
            "v2.commerce.product_catalog.imports.succeeded",
            func,
        )
        return func

    def on_v2_commerce_product_catalog_imports_succeeded_with_errors(
        self,
        func: "Callable[[V2CommerceProductCatalogImportsSucceededWithErrorsEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CommerceProductCatalogImportsSucceededWithErrorsEvent` (`v2.commerce.product_catalog.imports.succeeded_with_errors`) event notification.
        """
        self._register(
            "v2.commerce.product_catalog.imports.succeeded_with_errors",
            func,
        )
        return func

    def on_v2_core_account_closed(
        self,
        func: "Callable[[V2CoreAccountClosedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountClosedEvent` (`v2.core.account.closed`) event notification.
        """
        self._register(
            "v2.core.account.closed",
            func,
        )
        return func

    def on_v2_core_account_connected(
        self,
        func: "Callable[[V2CoreAccountConnectedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountConnectedEvent` (`v2.core.account.connected`) event notification.
        """
        self._register(
            "v2.core.account.connected",
            func,
        )
        return func

    def on_v2_core_account_created(
        self,
        func: "Callable[[V2CoreAccountCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountCreatedEvent` (`v2.core.account.created`) event notification.
        """
        self._register(
            "v2.core.account.created",
            func,
        )
        return func

    def on_v2_core_account_disconnected(
        self,
        func: "Callable[[V2CoreAccountDisconnectedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountDisconnectedEvent` (`v2.core.account.disconnected`) event notification.
        """
        self._register(
            "v2.core.account.disconnected",
            func,
        )
        return func

    def on_v2_core_account_including_configuration_card_creator_capability_status_updated(
        self,
        func: "Callable[[V2CoreAccountIncludingConfigurationCardCreatorCapabilityStatusUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountIncludingConfigurationCardCreatorCapabilityStatusUpdatedEvent` (`v2.core.account[configuration.card_creator].capability_status_updated`) event notification.
        """
        self._register(
            "v2.core.account[configuration.card_creator].capability_status_updated",
            func,
        )
        return func

    def on_v2_core_account_including_configuration_card_creator_updated(
        self,
        func: "Callable[[V2CoreAccountIncludingConfigurationCardCreatorUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountIncludingConfigurationCardCreatorUpdatedEvent` (`v2.core.account[configuration.card_creator].updated`) event notification.
        """
        self._register(
            "v2.core.account[configuration.card_creator].updated",
            func,
        )
        return func

    def on_v2_core_account_including_configuration_customer_capability_status_updated(
        self,
        func: "Callable[[V2CoreAccountIncludingConfigurationCustomerCapabilityStatusUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountIncludingConfigurationCustomerCapabilityStatusUpdatedEvent` (`v2.core.account[configuration.customer].capability_status_updated`) event notification.
        """
        self._register(
            "v2.core.account[configuration.customer].capability_status_updated",
            func,
        )
        return func

    def on_v2_core_account_including_configuration_customer_updated(
        self,
        func: "Callable[[V2CoreAccountIncludingConfigurationCustomerUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountIncludingConfigurationCustomerUpdatedEvent` (`v2.core.account[configuration.customer].updated`) event notification.
        """
        self._register(
            "v2.core.account[configuration.customer].updated",
            func,
        )
        return func

    def on_v2_core_account_including_configuration_merchant_capability_status_updated(
        self,
        func: "Callable[[V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent` (`v2.core.account[configuration.merchant].capability_status_updated`) event notification.
        """
        self._register(
            "v2.core.account[configuration.merchant].capability_status_updated",
            func,
        )
        return func

    def on_v2_core_account_including_configuration_merchant_updated(
        self,
        func: "Callable[[V2CoreAccountIncludingConfigurationMerchantUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountIncludingConfigurationMerchantUpdatedEvent` (`v2.core.account[configuration.merchant].updated`) event notification.
        """
        self._register(
            "v2.core.account[configuration.merchant].updated",
            func,
        )
        return func

    def on_v2_core_account_including_configuration_money_manager_capability_status_updated(
        self,
        func: "Callable[[V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEvent` (`v2.core.account[configuration.money_manager].capability_status_updated`) event notification.
        """
        self._register(
            "v2.core.account[configuration.money_manager].capability_status_updated",
            func,
        )
        return func

    def on_v2_core_account_including_configuration_money_manager_updated(
        self,
        func: "Callable[[V2CoreAccountIncludingConfigurationMoneyManagerUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountIncludingConfigurationMoneyManagerUpdatedEvent` (`v2.core.account[configuration.money_manager].updated`) event notification.
        """
        self._register(
            "v2.core.account[configuration.money_manager].updated",
            func,
        )
        return func

    def on_v2_core_account_including_configuration_recipient_capability_status_updated(
        self,
        func: "Callable[[V2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEvent` (`v2.core.account[configuration.recipient].capability_status_updated`) event notification.
        """
        self._register(
            "v2.core.account[configuration.recipient].capability_status_updated",
            func,
        )
        return func

    def on_v2_core_account_including_configuration_recipient_updated(
        self,
        func: "Callable[[V2CoreAccountIncludingConfigurationRecipientUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountIncludingConfigurationRecipientUpdatedEvent` (`v2.core.account[configuration.recipient].updated`) event notification.
        """
        self._register(
            "v2.core.account[configuration.recipient].updated",
            func,
        )
        return func

    def on_v2_core_account_including_defaults_updated(
        self,
        func: "Callable[[V2CoreAccountIncludingDefaultsUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountIncludingDefaultsUpdatedEvent` (`v2.core.account[defaults].updated`) event notification.
        """
        self._register(
            "v2.core.account[defaults].updated",
            func,
        )
        return func

    def on_v2_core_account_including_future_requirements_updated(
        self,
        func: "Callable[[V2CoreAccountIncludingFutureRequirementsUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountIncludingFutureRequirementsUpdatedEvent` (`v2.core.account[future_requirements].updated`) event notification.
        """
        self._register(
            "v2.core.account[future_requirements].updated",
            func,
        )
        return func

    def on_v2_core_account_including_identity_updated(
        self,
        func: "Callable[[V2CoreAccountIncludingIdentityUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountIncludingIdentityUpdatedEvent` (`v2.core.account[identity].updated`) event notification.
        """
        self._register(
            "v2.core.account[identity].updated",
            func,
        )
        return func

    def on_v2_core_account_including_requirements_updated(
        self,
        func: "Callable[[V2CoreAccountIncludingRequirementsUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountIncludingRequirementsUpdatedEvent` (`v2.core.account[requirements].updated`) event notification.
        """
        self._register(
            "v2.core.account[requirements].updated",
            func,
        )
        return func

    def on_v2_core_account_link_returned(
        self,
        func: "Callable[[V2CoreAccountLinkReturnedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountLinkReturnedEvent` (`v2.core.account_link.returned`) event notification.
        """
        self._register(
            "v2.core.account_link.returned",
            func,
        )
        return func

    def on_v2_core_account_merge_created(
        self,
        func: "Callable[[V2CoreAccountMergeCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountMergeCreatedEvent` (`v2.core.account_merge.created`) event notification.
        """
        self._register(
            "v2.core.account_merge.created",
            func,
        )
        return func

    def on_v2_core_account_merge_failed(
        self,
        func: "Callable[[V2CoreAccountMergeFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountMergeFailedEvent` (`v2.core.account_merge.failed`) event notification.
        """
        self._register(
            "v2.core.account_merge.failed",
            func,
        )
        return func

    def on_v2_core_account_merge_pending(
        self,
        func: "Callable[[V2CoreAccountMergePendingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountMergePendingEvent` (`v2.core.account_merge.pending`) event notification.
        """
        self._register(
            "v2.core.account_merge.pending",
            func,
        )
        return func

    def on_v2_core_account_merge_reverted(
        self,
        func: "Callable[[V2CoreAccountMergeRevertedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountMergeRevertedEvent` (`v2.core.account_merge.reverted`) event notification.
        """
        self._register(
            "v2.core.account_merge.reverted",
            func,
        )
        return func

    def on_v2_core_account_merge_succeeded(
        self,
        func: "Callable[[V2CoreAccountMergeSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountMergeSucceededEvent` (`v2.core.account_merge.succeeded`) event notification.
        """
        self._register(
            "v2.core.account_merge.succeeded",
            func,
        )
        return func

    def on_v2_core_account_merge_updated(
        self,
        func: "Callable[[V2CoreAccountMergeUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountMergeUpdatedEvent` (`v2.core.account_merge.updated`) event notification.
        """
        self._register(
            "v2.core.account_merge.updated",
            func,
        )
        return func

    def on_v2_core_account_person_created(
        self,
        func: "Callable[[V2CoreAccountPersonCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountPersonCreatedEvent` (`v2.core.account_person.created`) event notification.
        """
        self._register(
            "v2.core.account_person.created",
            func,
        )
        return func

    def on_v2_core_account_person_deleted(
        self,
        func: "Callable[[V2CoreAccountPersonDeletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountPersonDeletedEvent` (`v2.core.account_person.deleted`) event notification.
        """
        self._register(
            "v2.core.account_person.deleted",
            func,
        )
        return func

    def on_v2_core_account_person_updated(
        self,
        func: "Callable[[V2CoreAccountPersonUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountPersonUpdatedEvent` (`v2.core.account_person.updated`) event notification.
        """
        self._register(
            "v2.core.account_person.updated",
            func,
        )
        return func

    def on_v2_core_account_signals_fraudulent_website_ready(
        self,
        func: "Callable[[V2CoreAccountSignalsFraudulentWebsiteReadyEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountSignalsFraudulentWebsiteReadyEvent` (`v2.core.account_signals.fraudulent_website_ready`) event notification.
        """
        self._register(
            "v2.core.account_signals.fraudulent_website_ready",
            func,
        )
        return func

    def on_v2_core_account_updated(
        self,
        func: "Callable[[V2CoreAccountUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreAccountUpdatedEvent` (`v2.core.account.updated`) event notification.
        """
        self._register(
            "v2.core.account.updated",
            func,
        )
        return func

    def on_v2_core_approval_request_approved(
        self,
        func: "Callable[[V2CoreApprovalRequestApprovedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreApprovalRequestApprovedEvent` (`v2.core.approval_request.approved`) event notification.
        """
        self._register(
            "v2.core.approval_request.approved",
            func,
        )
        return func

    def on_v2_core_approval_request_canceled(
        self,
        func: "Callable[[V2CoreApprovalRequestCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreApprovalRequestCanceledEvent` (`v2.core.approval_request.canceled`) event notification.
        """
        self._register(
            "v2.core.approval_request.canceled",
            func,
        )
        return func

    def on_v2_core_approval_request_created(
        self,
        func: "Callable[[V2CoreApprovalRequestCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreApprovalRequestCreatedEvent` (`v2.core.approval_request.created`) event notification.
        """
        self._register(
            "v2.core.approval_request.created",
            func,
        )
        return func

    def on_v2_core_approval_request_expired(
        self,
        func: "Callable[[V2CoreApprovalRequestExpiredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreApprovalRequestExpiredEvent` (`v2.core.approval_request.expired`) event notification.
        """
        self._register(
            "v2.core.approval_request.expired",
            func,
        )
        return func

    def on_v2_core_approval_request_failed(
        self,
        func: "Callable[[V2CoreApprovalRequestFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreApprovalRequestFailedEvent` (`v2.core.approval_request.failed`) event notification.
        """
        self._register(
            "v2.core.approval_request.failed",
            func,
        )
        return func

    def on_v2_core_approval_request_rejected(
        self,
        func: "Callable[[V2CoreApprovalRequestRejectedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreApprovalRequestRejectedEvent` (`v2.core.approval_request.rejected`) event notification.
        """
        self._register(
            "v2.core.approval_request.rejected",
            func,
        )
        return func

    def on_v2_core_approval_request_succeeded(
        self,
        func: "Callable[[V2CoreApprovalRequestSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreApprovalRequestSucceededEvent` (`v2.core.approval_request.succeeded`) event notification.
        """
        self._register(
            "v2.core.approval_request.succeeded",
            func,
        )
        return func

    def on_v2_core_batch_job_batch_failed(
        self,
        func: "Callable[[V2CoreBatchJobBatchFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreBatchJobBatchFailedEvent` (`v2.core.batch_job.batch_failed`) event notification.
        """
        self._register(
            "v2.core.batch_job.batch_failed",
            func,
        )
        return func

    def on_v2_core_batch_job_canceled(
        self,
        func: "Callable[[V2CoreBatchJobCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreBatchJobCanceledEvent` (`v2.core.batch_job.canceled`) event notification.
        """
        self._register(
            "v2.core.batch_job.canceled",
            func,
        )
        return func

    def on_v2_core_batch_job_completed(
        self,
        func: "Callable[[V2CoreBatchJobCompletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreBatchJobCompletedEvent` (`v2.core.batch_job.completed`) event notification.
        """
        self._register(
            "v2.core.batch_job.completed",
            func,
        )
        return func

    def on_v2_core_batch_job_created(
        self,
        func: "Callable[[V2CoreBatchJobCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreBatchJobCreatedEvent` (`v2.core.batch_job.created`) event notification.
        """
        self._register(
            "v2.core.batch_job.created",
            func,
        )
        return func

    def on_v2_core_batch_job_ready_for_upload(
        self,
        func: "Callable[[V2CoreBatchJobReadyForUploadEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreBatchJobReadyForUploadEvent` (`v2.core.batch_job.ready_for_upload`) event notification.
        """
        self._register(
            "v2.core.batch_job.ready_for_upload",
            func,
        )
        return func

    def on_v2_core_batch_job_timeout(
        self,
        func: "Callable[[V2CoreBatchJobTimeoutEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreBatchJobTimeoutEvent` (`v2.core.batch_job.timeout`) event notification.
        """
        self._register(
            "v2.core.batch_job.timeout",
            func,
        )
        return func

    def on_v2_core_batch_job_updated(
        self,
        func: "Callable[[V2CoreBatchJobUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreBatchJobUpdatedEvent` (`v2.core.batch_job.updated`) event notification.
        """
        self._register(
            "v2.core.batch_job.updated",
            func,
        )
        return func

    def on_v2_core_batch_job_upload_timeout(
        self,
        func: "Callable[[V2CoreBatchJobUploadTimeoutEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreBatchJobUploadTimeoutEvent` (`v2.core.batch_job.upload_timeout`) event notification.
        """
        self._register(
            "v2.core.batch_job.upload_timeout",
            func,
        )
        return func

    def on_v2_core_batch_job_validating(
        self,
        func: "Callable[[V2CoreBatchJobValidatingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreBatchJobValidatingEvent` (`v2.core.batch_job.validating`) event notification.
        """
        self._register(
            "v2.core.batch_job.validating",
            func,
        )
        return func

    def on_v2_core_batch_job_validation_failed(
        self,
        func: "Callable[[V2CoreBatchJobValidationFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreBatchJobValidationFailedEvent` (`v2.core.batch_job.validation_failed`) event notification.
        """
        self._register(
            "v2.core.batch_job.validation_failed",
            func,
        )
        return func

    def on_v2_core_claimable_sandbox_claimed(
        self,
        func: "Callable[[V2CoreClaimableSandboxClaimedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreClaimableSandboxClaimedEvent` (`v2.core.claimable_sandbox.claimed`) event notification.
        """
        self._register(
            "v2.core.claimable_sandbox.claimed",
            func,
        )
        return func

    def on_v2_core_claimable_sandbox_created(
        self,
        func: "Callable[[V2CoreClaimableSandboxCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreClaimableSandboxCreatedEvent` (`v2.core.claimable_sandbox.created`) event notification.
        """
        self._register(
            "v2.core.claimable_sandbox.created",
            func,
        )
        return func

    def on_v2_core_claimable_sandbox_expired(
        self,
        func: "Callable[[V2CoreClaimableSandboxExpiredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreClaimableSandboxExpiredEvent` (`v2.core.claimable_sandbox.expired`) event notification.
        """
        self._register(
            "v2.core.claimable_sandbox.expired",
            func,
        )
        return func

    def on_v2_core_claimable_sandbox_expiring(
        self,
        func: "Callable[[V2CoreClaimableSandboxExpiringEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreClaimableSandboxExpiringEvent` (`v2.core.claimable_sandbox.expiring`) event notification.
        """
        self._register(
            "v2.core.claimable_sandbox.expiring",
            func,
        )
        return func

    def on_v2_core_claimable_sandbox_updated(
        self,
        func: "Callable[[V2CoreClaimableSandboxUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreClaimableSandboxUpdatedEvent` (`v2.core.claimable_sandbox.updated`) event notification.
        """
        self._register(
            "v2.core.claimable_sandbox.updated",
            func,
        )
        return func

    def on_v2_core_event_destination_ping(
        self,
        func: "Callable[[V2CoreEventDestinationPingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreEventDestinationPingEvent` (`v2.core.event_destination.ping`) event notification.
        """
        self._register(
            "v2.core.event_destination.ping",
            func,
        )
        return func

    def on_v2_core_health_api_error_firing(
        self,
        func: "Callable[[V2CoreHealthApiErrorFiringEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthApiErrorFiringEvent` (`v2.core.health.api_error.firing`) event notification.
        """
        self._register(
            "v2.core.health.api_error.firing",
            func,
        )
        return func

    def on_v2_core_health_api_error_resolved(
        self,
        func: "Callable[[V2CoreHealthApiErrorResolvedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthApiErrorResolvedEvent` (`v2.core.health.api_error.resolved`) event notification.
        """
        self._register(
            "v2.core.health.api_error.resolved",
            func,
        )
        return func

    def on_v2_core_health_api_latency_firing(
        self,
        func: "Callable[[V2CoreHealthApiLatencyFiringEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthApiLatencyFiringEvent` (`v2.core.health.api_latency.firing`) event notification.
        """
        self._register(
            "v2.core.health.api_latency.firing",
            func,
        )
        return func

    def on_v2_core_health_api_latency_resolved(
        self,
        func: "Callable[[V2CoreHealthApiLatencyResolvedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthApiLatencyResolvedEvent` (`v2.core.health.api_latency.resolved`) event notification.
        """
        self._register(
            "v2.core.health.api_latency.resolved",
            func,
        )
        return func

    def on_v2_core_health_authorization_rate_drop_firing(
        self,
        func: "Callable[[V2CoreHealthAuthorizationRateDropFiringEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthAuthorizationRateDropFiringEvent` (`v2.core.health.authorization_rate_drop.firing`) event notification.
        """
        self._register(
            "v2.core.health.authorization_rate_drop.firing",
            func,
        )
        return func

    def on_v2_core_health_authorization_rate_drop_resolved(
        self,
        func: "Callable[[V2CoreHealthAuthorizationRateDropResolvedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthAuthorizationRateDropResolvedEvent` (`v2.core.health.authorization_rate_drop.resolved`) event notification.
        """
        self._register(
            "v2.core.health.authorization_rate_drop.resolved",
            func,
        )
        return func

    def on_v2_core_health_custom_payment_method_adapter_degraded_firing(
        self,
        func: "Callable[[V2CoreHealthCustomPaymentMethodAdapterDegradedFiringEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthCustomPaymentMethodAdapterDegradedFiringEvent` (`v2.core.health.custom_payment_method_adapter_degraded.firing`) event notification.
        """
        self._register(
            "v2.core.health.custom_payment_method_adapter_degraded.firing",
            func,
        )
        return func

    def on_v2_core_health_custom_payment_method_adapter_degraded_resolved(
        self,
        func: "Callable[[V2CoreHealthCustomPaymentMethodAdapterDegradedResolvedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthCustomPaymentMethodAdapterDegradedResolvedEvent` (`v2.core.health.custom_payment_method_adapter_degraded.resolved`) event notification.
        """
        self._register(
            "v2.core.health.custom_payment_method_adapter_degraded.resolved",
            func,
        )
        return func

    def on_v2_core_health_elements_error_firing(
        self,
        func: "Callable[[V2CoreHealthElementsErrorFiringEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthElementsErrorFiringEvent` (`v2.core.health.elements_error.firing`) event notification.
        """
        self._register(
            "v2.core.health.elements_error.firing",
            func,
        )
        return func

    def on_v2_core_health_elements_error_resolved(
        self,
        func: "Callable[[V2CoreHealthElementsErrorResolvedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthElementsErrorResolvedEvent` (`v2.core.health.elements_error.resolved`) event notification.
        """
        self._register(
            "v2.core.health.elements_error.resolved",
            func,
        )
        return func

    def on_v2_core_health_event_generation_failure_resolved(
        self,
        func: "Callable[[V2CoreHealthEventGenerationFailureResolvedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthEventGenerationFailureResolvedEvent` (`v2.core.health.event_generation_failure.resolved`) event notification.
        """
        self._register(
            "v2.core.health.event_generation_failure.resolved",
            func,
        )
        return func

    def on_v2_core_health_fraud_rate_increased(
        self,
        func: "Callable[[V2CoreHealthFraudRateIncreasedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthFraudRateIncreasedEvent` (`v2.core.health.fraud_rate.increased`) event notification.
        """
        self._register(
            "v2.core.health.fraud_rate.increased",
            func,
        )
        return func

    def on_v2_core_health_invoice_count_dropped_firing(
        self,
        func: "Callable[[V2CoreHealthInvoiceCountDroppedFiringEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthInvoiceCountDroppedFiringEvent` (`v2.core.health.invoice_count_dropped.firing`) event notification.
        """
        self._register(
            "v2.core.health.invoice_count_dropped.firing",
            func,
        )
        return func

    def on_v2_core_health_invoice_count_dropped_resolved(
        self,
        func: "Callable[[V2CoreHealthInvoiceCountDroppedResolvedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthInvoiceCountDroppedResolvedEvent` (`v2.core.health.invoice_count_dropped.resolved`) event notification.
        """
        self._register(
            "v2.core.health.invoice_count_dropped.resolved",
            func,
        )
        return func

    def on_v2_core_health_issuing_authorization_request_errors_firing(
        self,
        func: "Callable[[V2CoreHealthIssuingAuthorizationRequestErrorsFiringEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthIssuingAuthorizationRequestErrorsFiringEvent` (`v2.core.health.issuing_authorization_request_errors.firing`) event notification.
        """
        self._register(
            "v2.core.health.issuing_authorization_request_errors.firing",
            func,
        )
        return func

    def on_v2_core_health_issuing_authorization_request_errors_resolved(
        self,
        func: "Callable[[V2CoreHealthIssuingAuthorizationRequestErrorsResolvedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthIssuingAuthorizationRequestErrorsResolvedEvent` (`v2.core.health.issuing_authorization_request_errors.resolved`) event notification.
        """
        self._register(
            "v2.core.health.issuing_authorization_request_errors.resolved",
            func,
        )
        return func

    def on_v2_core_health_issuing_authorization_request_timeout_firing(
        self,
        func: "Callable[[V2CoreHealthIssuingAuthorizationRequestTimeoutFiringEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthIssuingAuthorizationRequestTimeoutFiringEvent` (`v2.core.health.issuing_authorization_request_timeout.firing`) event notification.
        """
        self._register(
            "v2.core.health.issuing_authorization_request_timeout.firing",
            func,
        )
        return func

    def on_v2_core_health_issuing_authorization_request_timeout_resolved(
        self,
        func: "Callable[[V2CoreHealthIssuingAuthorizationRequestTimeoutResolvedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthIssuingAuthorizationRequestTimeoutResolvedEvent` (`v2.core.health.issuing_authorization_request_timeout.resolved`) event notification.
        """
        self._register(
            "v2.core.health.issuing_authorization_request_timeout.resolved",
            func,
        )
        return func

    def on_v2_core_health_meter_event_summaries_delayed_firing(
        self,
        func: "Callable[[V2CoreHealthMeterEventSummariesDelayedFiringEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthMeterEventSummariesDelayedFiringEvent` (`v2.core.health.meter_event_summaries_delayed.firing`) event notification.
        """
        self._register(
            "v2.core.health.meter_event_summaries_delayed.firing",
            func,
        )
        return func

    def on_v2_core_health_meter_event_summaries_delayed_resolved(
        self,
        func: "Callable[[V2CoreHealthMeterEventSummariesDelayedResolvedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthMeterEventSummariesDelayedResolvedEvent` (`v2.core.health.meter_event_summaries_delayed.resolved`) event notification.
        """
        self._register(
            "v2.core.health.meter_event_summaries_delayed.resolved",
            func,
        )
        return func

    def on_v2_core_health_metronome_notification_latency_firing(
        self,
        func: "Callable[[V2CoreHealthMetronomeNotificationLatencyFiringEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthMetronomeNotificationLatencyFiringEvent` (`v2.core.health.metronome_notification_latency.firing`) event notification.
        """
        self._register(
            "v2.core.health.metronome_notification_latency.firing",
            func,
        )
        return func

    def on_v2_core_health_metronome_notification_latency_resolved(
        self,
        func: "Callable[[V2CoreHealthMetronomeNotificationLatencyResolvedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthMetronomeNotificationLatencyResolvedEvent` (`v2.core.health.metronome_notification_latency.resolved`) event notification.
        """
        self._register(
            "v2.core.health.metronome_notification_latency.resolved",
            func,
        )
        return func

    def on_v2_core_health_payment_method_error_firing(
        self,
        func: "Callable[[V2CoreHealthPaymentMethodErrorFiringEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthPaymentMethodErrorFiringEvent` (`v2.core.health.payment_method_error.firing`) event notification.
        """
        self._register(
            "v2.core.health.payment_method_error.firing",
            func,
        )
        return func

    def on_v2_core_health_payment_method_error_resolved(
        self,
        func: "Callable[[V2CoreHealthPaymentMethodErrorResolvedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthPaymentMethodErrorResolvedEvent` (`v2.core.health.payment_method_error.resolved`) event notification.
        """
        self._register(
            "v2.core.health.payment_method_error.resolved",
            func,
        )
        return func

    def on_v2_core_health_payment_method_maintenance_window_rescheduled(
        self,
        func: "Callable[[V2CoreHealthPaymentMethodMaintenanceWindowRescheduledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthPaymentMethodMaintenanceWindowRescheduledEvent` (`v2.core.health.payment_method_maintenance_window.rescheduled`) event notification.
        """
        self._register(
            "v2.core.health.payment_method_maintenance_window.rescheduled",
            func,
        )
        return func

    def on_v2_core_health_payment_method_maintenance_window_scheduled(
        self,
        func: "Callable[[V2CoreHealthPaymentMethodMaintenanceWindowScheduledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthPaymentMethodMaintenanceWindowScheduledEvent` (`v2.core.health.payment_method_maintenance_window.scheduled`) event notification.
        """
        self._register(
            "v2.core.health.payment_method_maintenance_window.scheduled",
            func,
        )
        return func

    def on_v2_core_health_sepa_debit_delayed_firing(
        self,
        func: "Callable[[V2CoreHealthSepaDebitDelayedFiringEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthSepaDebitDelayedFiringEvent` (`v2.core.health.sepa_debit_delayed.firing`) event notification.
        """
        self._register(
            "v2.core.health.sepa_debit_delayed.firing",
            func,
        )
        return func

    def on_v2_core_health_sepa_debit_delayed_resolved(
        self,
        func: "Callable[[V2CoreHealthSepaDebitDelayedResolvedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthSepaDebitDelayedResolvedEvent` (`v2.core.health.sepa_debit_delayed.resolved`) event notification.
        """
        self._register(
            "v2.core.health.sepa_debit_delayed.resolved",
            func,
        )
        return func

    def on_v2_core_health_traffic_volume_drop_firing(
        self,
        func: "Callable[[V2CoreHealthTrafficVolumeDropFiringEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthTrafficVolumeDropFiringEvent` (`v2.core.health.traffic_volume_drop.firing`) event notification.
        """
        self._register(
            "v2.core.health.traffic_volume_drop.firing",
            func,
        )
        return func

    def on_v2_core_health_traffic_volume_drop_resolved(
        self,
        func: "Callable[[V2CoreHealthTrafficVolumeDropResolvedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthTrafficVolumeDropResolvedEvent` (`v2.core.health.traffic_volume_drop.resolved`) event notification.
        """
        self._register(
            "v2.core.health.traffic_volume_drop.resolved",
            func,
        )
        return func

    def on_v2_core_health_webhook_latency_firing(
        self,
        func: "Callable[[V2CoreHealthWebhookLatencyFiringEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthWebhookLatencyFiringEvent` (`v2.core.health.webhook_latency.firing`) event notification.
        """
        self._register(
            "v2.core.health.webhook_latency.firing",
            func,
        )
        return func

    def on_v2_core_health_webhook_latency_resolved(
        self,
        func: "Callable[[V2CoreHealthWebhookLatencyResolvedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreHealthWebhookLatencyResolvedEvent` (`v2.core.health.webhook_latency.resolved`) event notification.
        """
        self._register(
            "v2.core.health.webhook_latency.resolved",
            func,
        )
        return func

    def on_v2_core_vault_network_token_activated(
        self,
        func: "Callable[[V2CoreVaultNetworkTokenActivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreVaultNetworkTokenActivatedEvent` (`v2.core.vault.network_token.activated`) event notification.
        """
        self._register(
            "v2.core.vault.network_token.activated",
            func,
        )
        return func

    def on_v2_core_vault_network_token_authorization_requirements_changed(
        self,
        func: "Callable[[V2CoreVaultNetworkTokenAuthorizationRequirementsChangedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreVaultNetworkTokenAuthorizationRequirementsChangedEvent` (`v2.core.vault.network_token.authorization_requirements_changed`) event notification.
        """
        self._register(
            "v2.core.vault.network_token.authorization_requirements_changed",
            func,
        )
        return func

    def on_v2_core_vault_network_token_deactivated(
        self,
        func: "Callable[[V2CoreVaultNetworkTokenDeactivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreVaultNetworkTokenDeactivatedEvent` (`v2.core.vault.network_token.deactivated`) event notification.
        """
        self._register(
            "v2.core.vault.network_token.deactivated",
            func,
        )
        return func

    def on_v2_core_vault_network_token_details_updated(
        self,
        func: "Callable[[V2CoreVaultNetworkTokenDetailsUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreVaultNetworkTokenDetailsUpdatedEvent` (`v2.core.vault.network_token.details_updated`) event notification.
        """
        self._register(
            "v2.core.vault.network_token.details_updated",
            func,
        )
        return func

    def on_v2_core_vault_network_token_suspended(
        self,
        func: "Callable[[V2CoreVaultNetworkTokenSuspendedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreVaultNetworkTokenSuspendedEvent` (`v2.core.vault.network_token.suspended`) event notification.
        """
        self._register(
            "v2.core.vault.network_token.suspended",
            func,
        )
        return func

    def on_v2_core_vault_network_token_underlying_card_updated(
        self,
        func: "Callable[[V2CoreVaultNetworkTokenUnderlyingCardUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreVaultNetworkTokenUnderlyingCardUpdatedEvent` (`v2.core.vault.network_token.underlying_card_updated`) event notification.
        """
        self._register(
            "v2.core.vault.network_token.underlying_card_updated",
            func,
        )
        return func

    def on_v2_core_vault_outbound_route_created(
        self,
        func: "Callable[[V2CoreVaultOutboundRouteCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreVaultOutboundRouteCreatedEvent` (`v2.core.vault.outbound_route.created`) event notification.
        """
        self._register(
            "v2.core.vault.outbound_route.created",
            func,
        )
        return func

    def on_v2_core_vault_outbound_route_deleted(
        self,
        func: "Callable[[V2CoreVaultOutboundRouteDeletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreVaultOutboundRouteDeletedEvent` (`v2.core.vault.outbound_route.deleted`) event notification.
        """
        self._register(
            "v2.core.vault.outbound_route.deleted",
            func,
        )
        return func

    def on_v2_core_vault_outbound_route_updated(
        self,
        func: "Callable[[V2CoreVaultOutboundRouteUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2CoreVaultOutboundRouteUpdatedEvent` (`v2.core.vault.outbound_route.updated`) event notification.
        """
        self._register(
            "v2.core.vault.outbound_route.updated",
            func,
        )
        return func

    def on_v2_data_query_run_created(
        self,
        func: "Callable[[V2DataQueryRunCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2DataQueryRunCreatedEvent` (`v2.data.query_run.created`) event notification.
        """
        self._register(
            "v2.data.query_run.created",
            func,
        )
        return func

    def on_v2_data_query_run_failed(
        self,
        func: "Callable[[V2DataQueryRunFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2DataQueryRunFailedEvent` (`v2.data.query_run.failed`) event notification.
        """
        self._register(
            "v2.data.query_run.failed",
            func,
        )
        return func

    def on_v2_data_query_run_succeeded(
        self,
        func: "Callable[[V2DataQueryRunSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2DataQueryRunSucceededEvent` (`v2.data.query_run.succeeded`) event notification.
        """
        self._register(
            "v2.data.query_run.succeeded",
            func,
        )
        return func

    def on_v2_data_query_run_updated(
        self,
        func: "Callable[[V2DataQueryRunUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2DataQueryRunUpdatedEvent` (`v2.data.query_run.updated`) event notification.
        """
        self._register(
            "v2.data.query_run.updated",
            func,
        )
        return func

    def on_v2_data_reporting_query_run_created(
        self,
        func: "Callable[[V2DataReportingQueryRunCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2DataReportingQueryRunCreatedEvent` (`v2.data.reporting.query_run.created`) event notification.
        """
        self._register(
            "v2.data.reporting.query_run.created",
            func,
        )
        return func

    def on_v2_data_reporting_query_run_failed(
        self,
        func: "Callable[[V2DataReportingQueryRunFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2DataReportingQueryRunFailedEvent` (`v2.data.reporting.query_run.failed`) event notification.
        """
        self._register(
            "v2.data.reporting.query_run.failed",
            func,
        )
        return func

    def on_v2_data_reporting_query_run_succeeded(
        self,
        func: "Callable[[V2DataReportingQueryRunSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2DataReportingQueryRunSucceededEvent` (`v2.data.reporting.query_run.succeeded`) event notification.
        """
        self._register(
            "v2.data.reporting.query_run.succeeded",
            func,
        )
        return func

    def on_v2_data_reporting_query_run_updated(
        self,
        func: "Callable[[V2DataReportingQueryRunUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2DataReportingQueryRunUpdatedEvent` (`v2.data.reporting.query_run.updated`) event notification.
        """
        self._register(
            "v2.data.reporting.query_run.updated",
            func,
        )
        return func

    def on_v2_data_report_run_created(
        self,
        func: "Callable[[V2DataReportRunCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2DataReportRunCreatedEvent` (`v2.data.report_run.created`) event notification.
        """
        self._register(
            "v2.data.report_run.created",
            func,
        )
        return func

    def on_v2_data_report_run_failed(
        self,
        func: "Callable[[V2DataReportRunFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2DataReportRunFailedEvent` (`v2.data.report_run.failed`) event notification.
        """
        self._register(
            "v2.data.report_run.failed",
            func,
        )
        return func

    def on_v2_data_report_run_succeeded(
        self,
        func: "Callable[[V2DataReportRunSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2DataReportRunSucceededEvent` (`v2.data.report_run.succeeded`) event notification.
        """
        self._register(
            "v2.data.report_run.succeeded",
            func,
        )
        return func

    def on_v2_data_report_run_updated(
        self,
        func: "Callable[[V2DataReportRunUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2DataReportRunUpdatedEvent` (`v2.data.report_run.updated`) event notification.
        """
        self._register(
            "v2.data.report_run.updated",
            func,
        )
        return func

    def on_v2_extend_extension_run_failed(
        self,
        func: "Callable[[V2ExtendExtensionRunFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2ExtendExtensionRunFailedEvent` (`v2.extend.extension_run.failed`) event notification.
        """
        self._register(
            "v2.extend.extension_run.failed",
            func,
        )
        return func

    def on_v2_extend_object_definition_created(
        self,
        func: "Callable[[V2ExtendObjectDefinitionCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2ExtendObjectDefinitionCreatedEvent` (`v2.extend.object_definition.created`) event notification.
        """
        self._register(
            "v2.extend.object_definition.created",
            func,
        )
        return func

    def on_v2_extend_object_definition_version_created(
        self,
        func: "Callable[[V2ExtendObjectDefinitionVersionCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2ExtendObjectDefinitionVersionCreatedEvent` (`v2.extend.object_definition_version.created`) event notification.
        """
        self._register(
            "v2.extend.object_definition_version.created",
            func,
        )
        return func

    def on_v2_extend_workflow_run_failed(
        self,
        func: "Callable[[V2ExtendWorkflowRunFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2ExtendWorkflowRunFailedEvent` (`v2.extend.workflow_run.failed`) event notification.
        """
        self._register(
            "v2.extend.workflow_run.failed",
            func,
        )
        return func

    def on_v2_extend_workflow_run_started(
        self,
        func: "Callable[[V2ExtendWorkflowRunStartedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2ExtendWorkflowRunStartedEvent` (`v2.extend.workflow_run.started`) event notification.
        """
        self._register(
            "v2.extend.workflow_run.started",
            func,
        )
        return func

    def on_v2_extend_workflow_run_succeeded(
        self,
        func: "Callable[[V2ExtendWorkflowRunSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2ExtendWorkflowRunSucceededEvent` (`v2.extend.workflow_run.succeeded`) event notification.
        """
        self._register(
            "v2.extend.workflow_run.succeeded",
            func,
        )
        return func

    def on_v2_iam_api_key_created(
        self,
        func: "Callable[[V2IamApiKeyCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2IamApiKeyCreatedEvent` (`v2.iam.api_key.created`) event notification.
        """
        self._register(
            "v2.iam.api_key.created",
            func,
        )
        return func

    def on_v2_iam_api_key_default_secret_revealed(
        self,
        func: "Callable[[V2IamApiKeyDefaultSecretRevealedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2IamApiKeyDefaultSecretRevealedEvent` (`v2.iam.api_key.default_secret_revealed`) event notification.
        """
        self._register(
            "v2.iam.api_key.default_secret_revealed",
            func,
        )
        return func

    def on_v2_iam_api_key_expired(
        self,
        func: "Callable[[V2IamApiKeyExpiredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2IamApiKeyExpiredEvent` (`v2.iam.api_key.expired`) event notification.
        """
        self._register(
            "v2.iam.api_key.expired",
            func,
        )
        return func

    def on_v2_iam_api_key_permissions_updated(
        self,
        func: "Callable[[V2IamApiKeyPermissionsUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2IamApiKeyPermissionsUpdatedEvent` (`v2.iam.api_key.permissions_updated`) event notification.
        """
        self._register(
            "v2.iam.api_key.permissions_updated",
            func,
        )
        return func

    def on_v2_iam_api_key_rotated(
        self,
        func: "Callable[[V2IamApiKeyRotatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2IamApiKeyRotatedEvent` (`v2.iam.api_key.rotated`) event notification.
        """
        self._register(
            "v2.iam.api_key.rotated",
            func,
        )
        return func

    def on_v2_iam_api_key_updated(
        self,
        func: "Callable[[V2IamApiKeyUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2IamApiKeyUpdatedEvent` (`v2.iam.api_key.updated`) event notification.
        """
        self._register(
            "v2.iam.api_key.updated",
            func,
        )
        return func

    def on_v2_iam_stripe_access_grant_approved(
        self,
        func: "Callable[[V2IamStripeAccessGrantApprovedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2IamStripeAccessGrantApprovedEvent` (`v2.iam.stripe_access_grant.approved`) event notification.
        """
        self._register(
            "v2.iam.stripe_access_grant.approved",
            func,
        )
        return func

    def on_v2_iam_stripe_access_grant_canceled(
        self,
        func: "Callable[[V2IamStripeAccessGrantCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2IamStripeAccessGrantCanceledEvent` (`v2.iam.stripe_access_grant.canceled`) event notification.
        """
        self._register(
            "v2.iam.stripe_access_grant.canceled",
            func,
        )
        return func

    def on_v2_iam_stripe_access_grant_denied(
        self,
        func: "Callable[[V2IamStripeAccessGrantDeniedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2IamStripeAccessGrantDeniedEvent` (`v2.iam.stripe_access_grant.denied`) event notification.
        """
        self._register(
            "v2.iam.stripe_access_grant.denied",
            func,
        )
        return func

    def on_v2_iam_stripe_access_grant_removed(
        self,
        func: "Callable[[V2IamStripeAccessGrantRemovedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2IamStripeAccessGrantRemovedEvent` (`v2.iam.stripe_access_grant.removed`) event notification.
        """
        self._register(
            "v2.iam.stripe_access_grant.removed",
            func,
        )
        return func

    def on_v2_iam_stripe_access_grant_requested(
        self,
        func: "Callable[[V2IamStripeAccessGrantRequestedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2IamStripeAccessGrantRequestedEvent` (`v2.iam.stripe_access_grant.requested`) event notification.
        """
        self._register(
            "v2.iam.stripe_access_grant.requested",
            func,
        )
        return func

    def on_v2_iam_stripe_access_grant_updated(
        self,
        func: "Callable[[V2IamStripeAccessGrantUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2IamStripeAccessGrantUpdatedEvent` (`v2.iam.stripe_access_grant.updated`) event notification.
        """
        self._register(
            "v2.iam.stripe_access_grant.updated",
            func,
        )
        return func

    def on_v2_money_management_adjustment_created(
        self,
        func: "Callable[[V2MoneyManagementAdjustmentCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementAdjustmentCreatedEvent` (`v2.money_management.adjustment.created`) event notification.
        """
        self._register(
            "v2.money_management.adjustment.created",
            func,
        )
        return func

    def on_v2_money_management_debit_dispute_failed(
        self,
        func: "Callable[[V2MoneyManagementDebitDisputeFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementDebitDisputeFailedEvent` (`v2.money_management.debit_dispute.failed`) event notification.
        """
        self._register(
            "v2.money_management.debit_dispute.failed",
            func,
        )
        return func

    def on_v2_money_management_debit_dispute_submitted(
        self,
        func: "Callable[[V2MoneyManagementDebitDisputeSubmittedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementDebitDisputeSubmittedEvent` (`v2.money_management.debit_dispute.submitted`) event notification.
        """
        self._register(
            "v2.money_management.debit_dispute.submitted",
            func,
        )
        return func

    def on_v2_money_management_debit_dispute_succeeded(
        self,
        func: "Callable[[V2MoneyManagementDebitDisputeSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementDebitDisputeSucceededEvent` (`v2.money_management.debit_dispute.succeeded`) event notification.
        """
        self._register(
            "v2.money_management.debit_dispute.succeeded",
            func,
        )
        return func

    def on_v2_money_management_dispute_adjustment_created(
        self,
        func: "Callable[[V2MoneyManagementDisputeAdjustmentCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementDisputeAdjustmentCreatedEvent` (`v2.money_management.dispute_adjustment.created`) event notification.
        """
        self._register(
            "v2.money_management.dispute_adjustment.created",
            func,
        )
        return func

    def on_v2_money_management_dispute_created(
        self,
        func: "Callable[[V2MoneyManagementDisputeCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementDisputeCreatedEvent` (`v2.money_management.dispute.created`) event notification.
        """
        self._register(
            "v2.money_management.dispute.created",
            func,
        )
        return func

    def on_v2_money_management_dispute_lost(
        self,
        func: "Callable[[V2MoneyManagementDisputeLostEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementDisputeLostEvent` (`v2.money_management.dispute.lost`) event notification.
        """
        self._register(
            "v2.money_management.dispute.lost",
            func,
        )
        return func

    def on_v2_money_management_dispute_updated(
        self,
        func: "Callable[[V2MoneyManagementDisputeUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementDisputeUpdatedEvent` (`v2.money_management.dispute.updated`) event notification.
        """
        self._register(
            "v2.money_management.dispute.updated",
            func,
        )
        return func

    def on_v2_money_management_dispute_won(
        self,
        func: "Callable[[V2MoneyManagementDisputeWonEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementDisputeWonEvent` (`v2.money_management.dispute.won`) event notification.
        """
        self._register(
            "v2.money_management.dispute.won",
            func,
        )
        return func

    def on_v2_money_management_earned_credit_succeeded(
        self,
        func: "Callable[[V2MoneyManagementEarnedCreditSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementEarnedCreditSucceededEvent` (`v2.money_management.earned_credit.succeeded`) event notification.
        """
        self._register(
            "v2.money_management.earned_credit.succeeded",
            func,
        )
        return func

    def on_v2_money_management_financial_account_created(
        self,
        func: "Callable[[V2MoneyManagementFinancialAccountCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementFinancialAccountCreatedEvent` (`v2.money_management.financial_account.created`) event notification.
        """
        self._register(
            "v2.money_management.financial_account.created",
            func,
        )
        return func

    def on_v2_money_management_financial_account_statement_created(
        self,
        func: "Callable[[V2MoneyManagementFinancialAccountStatementCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementFinancialAccountStatementCreatedEvent` (`v2.money_management.financial_account_statement.created`) event notification.
        """
        self._register(
            "v2.money_management.financial_account_statement.created",
            func,
        )
        return func

    def on_v2_money_management_financial_account_statement_restated(
        self,
        func: "Callable[[V2MoneyManagementFinancialAccountStatementRestatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementFinancialAccountStatementRestatedEvent` (`v2.money_management.financial_account_statement.restated`) event notification.
        """
        self._register(
            "v2.money_management.financial_account_statement.restated",
            func,
        )
        return func

    def on_v2_money_management_financial_account_updated(
        self,
        func: "Callable[[V2MoneyManagementFinancialAccountUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementFinancialAccountUpdatedEvent` (`v2.money_management.financial_account.updated`) event notification.
        """
        self._register(
            "v2.money_management.financial_account.updated",
            func,
        )
        return func

    def on_v2_money_management_financial_account_wallet_export_completed(
        self,
        func: "Callable[[V2MoneyManagementFinancialAccountWalletExportCompletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementFinancialAccountWalletExportCompletedEvent` (`v2.money_management.financial_account.wallet_export.completed`) event notification.
        """
        self._register(
            "v2.money_management.financial_account.wallet_export.completed",
            func,
        )
        return func

    def on_v2_money_management_financial_account_wallet_export_pending(
        self,
        func: "Callable[[V2MoneyManagementFinancialAccountWalletExportPendingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementFinancialAccountWalletExportPendingEvent` (`v2.money_management.financial_account.wallet_export.pending`) event notification.
        """
        self._register(
            "v2.money_management.financial_account.wallet_export.pending",
            func,
        )
        return func

    def on_v2_money_management_financial_account_wallet_export_ready(
        self,
        func: "Callable[[V2MoneyManagementFinancialAccountWalletExportReadyEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementFinancialAccountWalletExportReadyEvent` (`v2.money_management.financial_account.wallet_export.ready`) event notification.
        """
        self._register(
            "v2.money_management.financial_account.wallet_export.ready",
            func,
        )
        return func

    def on_v2_money_management_financial_address_activated(
        self,
        func: "Callable[[V2MoneyManagementFinancialAddressActivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementFinancialAddressActivatedEvent` (`v2.money_management.financial_address.activated`) event notification.
        """
        self._register(
            "v2.money_management.financial_address.activated",
            func,
        )
        return func

    def on_v2_money_management_financial_address_failed(
        self,
        func: "Callable[[V2MoneyManagementFinancialAddressFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementFinancialAddressFailedEvent` (`v2.money_management.financial_address.failed`) event notification.
        """
        self._register(
            "v2.money_management.financial_address.failed",
            func,
        )
        return func

    def on_v2_money_management_funding_intent_canceled(
        self,
        func: "Callable[[V2MoneyManagementFundingIntentCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementFundingIntentCanceledEvent` (`v2.money_management.funding_intent.canceled`) event notification.
        """
        self._register(
            "v2.money_management.funding_intent.canceled",
            func,
        )
        return func

    def on_v2_money_management_funding_intent_created(
        self,
        func: "Callable[[V2MoneyManagementFundingIntentCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementFundingIntentCreatedEvent` (`v2.money_management.funding_intent.created`) event notification.
        """
        self._register(
            "v2.money_management.funding_intent.created",
            func,
        )
        return func

    def on_v2_money_management_funding_intent_processing(
        self,
        func: "Callable[[V2MoneyManagementFundingIntentProcessingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementFundingIntentProcessingEvent` (`v2.money_management.funding_intent.processing`) event notification.
        """
        self._register(
            "v2.money_management.funding_intent.processing",
            func,
        )
        return func

    def on_v2_money_management_funding_intent_requires_action(
        self,
        func: "Callable[[V2MoneyManagementFundingIntentRequiresActionEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementFundingIntentRequiresActionEvent` (`v2.money_management.funding_intent.requires_action`) event notification.
        """
        self._register(
            "v2.money_management.funding_intent.requires_action",
            func,
        )
        return func

    def on_v2_money_management_funding_intent_requires_confirmation(
        self,
        func: "Callable[[V2MoneyManagementFundingIntentRequiresConfirmationEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementFundingIntentRequiresConfirmationEvent` (`v2.money_management.funding_intent.requires_confirmation`) event notification.
        """
        self._register(
            "v2.money_management.funding_intent.requires_confirmation",
            func,
        )
        return func

    def on_v2_money_management_funding_intent_succeeded(
        self,
        func: "Callable[[V2MoneyManagementFundingIntentSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementFundingIntentSucceededEvent` (`v2.money_management.funding_intent.succeeded`) event notification.
        """
        self._register(
            "v2.money_management.funding_intent.succeeded",
            func,
        )
        return func

    def on_v2_money_management_funding_intent_updated(
        self,
        func: "Callable[[V2MoneyManagementFundingIntentUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementFundingIntentUpdatedEvent` (`v2.money_management.funding_intent.updated`) event notification.
        """
        self._register(
            "v2.money_management.funding_intent.updated",
            func,
        )
        return func

    def on_v2_money_management_funding_intent_validating(
        self,
        func: "Callable[[V2MoneyManagementFundingIntentValidatingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementFundingIntentValidatingEvent` (`v2.money_management.funding_intent.validating`) event notification.
        """
        self._register(
            "v2.money_management.funding_intent.validating",
            func,
        )
        return func

    def on_v2_money_management_inbound_funding_available(
        self,
        func: "Callable[[V2MoneyManagementInboundFundingAvailableEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundFundingAvailableEvent` (`v2.money_management.inbound_funding.available`) event notification.
        """
        self._register(
            "v2.money_management.inbound_funding.available",
            func,
        )
        return func

    def on_v2_money_management_inbound_funding_check_failed(
        self,
        func: "Callable[[V2MoneyManagementInboundFundingCheckFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundFundingCheckFailedEvent` (`v2.money_management.inbound_funding.check_failed`) event notification.
        """
        self._register(
            "v2.money_management.inbound_funding.check_failed",
            func,
        )
        return func

    def on_v2_money_management_inbound_funding_check_processing(
        self,
        func: "Callable[[V2MoneyManagementInboundFundingCheckProcessingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundFundingCheckProcessingEvent` (`v2.money_management.inbound_funding.check_processing`) event notification.
        """
        self._register(
            "v2.money_management.inbound_funding.check_processing",
            func,
        )
        return func

    def on_v2_money_management_inbound_funding_check_queued(
        self,
        func: "Callable[[V2MoneyManagementInboundFundingCheckQueuedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundFundingCheckQueuedEvent` (`v2.money_management.inbound_funding.check_queued`) event notification.
        """
        self._register(
            "v2.money_management.inbound_funding.check_queued",
            func,
        )
        return func

    def on_v2_money_management_inbound_funding_check_returned(
        self,
        func: "Callable[[V2MoneyManagementInboundFundingCheckReturnedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundFundingCheckReturnedEvent` (`v2.money_management.inbound_funding.check_returned`) event notification.
        """
        self._register(
            "v2.money_management.inbound_funding.check_returned",
            func,
        )
        return func

    def on_v2_money_management_inbound_funding_check_succeeded(
        self,
        func: "Callable[[V2MoneyManagementInboundFundingCheckSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundFundingCheckSucceededEvent` (`v2.money_management.inbound_funding.check_succeeded`) event notification.
        """
        self._register(
            "v2.money_management.inbound_funding.check_succeeded",
            func,
        )
        return func

    def on_v2_money_management_inbound_funding_created(
        self,
        func: "Callable[[V2MoneyManagementInboundFundingCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundFundingCreatedEvent` (`v2.money_management.inbound_funding.created`) event notification.
        """
        self._register(
            "v2.money_management.inbound_funding.created",
            func,
        )
        return func

    def on_v2_money_management_inbound_funding_updated(
        self,
        func: "Callable[[V2MoneyManagementInboundFundingUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundFundingUpdatedEvent` (`v2.money_management.inbound_funding.updated`) event notification.
        """
        self._register(
            "v2.money_management.inbound_funding.updated",
            func,
        )
        return func

    def on_v2_money_management_inbound_transfer_available(
        self,
        func: "Callable[[V2MoneyManagementInboundTransferAvailableEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundTransferAvailableEvent` (`v2.money_management.inbound_transfer.available`) event notification.
        """
        self._register(
            "v2.money_management.inbound_transfer.available",
            func,
        )
        return func

    def on_v2_money_management_inbound_transfer_bank_debit_failed(
        self,
        func: "Callable[[V2MoneyManagementInboundTransferBankDebitFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundTransferBankDebitFailedEvent` (`v2.money_management.inbound_transfer.bank_debit_failed`) event notification.
        """
        self._register(
            "v2.money_management.inbound_transfer.bank_debit_failed",
            func,
        )
        return func

    def on_v2_money_management_inbound_transfer_bank_debit_processing(
        self,
        func: "Callable[[V2MoneyManagementInboundTransferBankDebitProcessingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundTransferBankDebitProcessingEvent` (`v2.money_management.inbound_transfer.bank_debit_processing`) event notification.
        """
        self._register(
            "v2.money_management.inbound_transfer.bank_debit_processing",
            func,
        )
        return func

    def on_v2_money_management_inbound_transfer_bank_debit_queued(
        self,
        func: "Callable[[V2MoneyManagementInboundTransferBankDebitQueuedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundTransferBankDebitQueuedEvent` (`v2.money_management.inbound_transfer.bank_debit_queued`) event notification.
        """
        self._register(
            "v2.money_management.inbound_transfer.bank_debit_queued",
            func,
        )
        return func

    def on_v2_money_management_inbound_transfer_bank_debit_returned(
        self,
        func: "Callable[[V2MoneyManagementInboundTransferBankDebitReturnedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundTransferBankDebitReturnedEvent` (`v2.money_management.inbound_transfer.bank_debit_returned`) event notification.
        """
        self._register(
            "v2.money_management.inbound_transfer.bank_debit_returned",
            func,
        )
        return func

    def on_v2_money_management_inbound_transfer_bank_debit_succeeded(
        self,
        func: "Callable[[V2MoneyManagementInboundTransferBankDebitSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundTransferBankDebitSucceededEvent` (`v2.money_management.inbound_transfer.bank_debit_succeeded`) event notification.
        """
        self._register(
            "v2.money_management.inbound_transfer.bank_debit_succeeded",
            func,
        )
        return func

    def on_v2_money_management_inbound_transfer_mandate_activated(
        self,
        func: "Callable[[V2MoneyManagementInboundTransferMandateActivatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundTransferMandateActivatedEvent` (`v2.money_management.inbound_transfer_mandate.activated`) event notification.
        """
        self._register(
            "v2.money_management.inbound_transfer_mandate.activated",
            func,
        )
        return func

    def on_v2_money_management_inbound_transfer_mandate_created(
        self,
        func: "Callable[[V2MoneyManagementInboundTransferMandateCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundTransferMandateCreatedEvent` (`v2.money_management.inbound_transfer_mandate.created`) event notification.
        """
        self._register(
            "v2.money_management.inbound_transfer_mandate.created",
            func,
        )
        return func

    def on_v2_money_management_inbound_transfer_mandate_expired(
        self,
        func: "Callable[[V2MoneyManagementInboundTransferMandateExpiredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundTransferMandateExpiredEvent` (`v2.money_management.inbound_transfer_mandate.expired`) event notification.
        """
        self._register(
            "v2.money_management.inbound_transfer_mandate.expired",
            func,
        )
        return func

    def on_v2_money_management_inbound_transfer_mandate_refused(
        self,
        func: "Callable[[V2MoneyManagementInboundTransferMandateRefusedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundTransferMandateRefusedEvent` (`v2.money_management.inbound_transfer_mandate.refused`) event notification.
        """
        self._register(
            "v2.money_management.inbound_transfer_mandate.refused",
            func,
        )
        return func

    def on_v2_money_management_inbound_transfer_mandate_revoked(
        self,
        func: "Callable[[V2MoneyManagementInboundTransferMandateRevokedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementInboundTransferMandateRevokedEvent` (`v2.money_management.inbound_transfer_mandate.revoked`) event notification.
        """
        self._register(
            "v2.money_management.inbound_transfer_mandate.revoked",
            func,
        )
        return func

    def on_v2_money_management_outbound_payment_canceled(
        self,
        func: "Callable[[V2MoneyManagementOutboundPaymentCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementOutboundPaymentCanceledEvent` (`v2.money_management.outbound_payment.canceled`) event notification.
        """
        self._register(
            "v2.money_management.outbound_payment.canceled",
            func,
        )
        return func

    def on_v2_money_management_outbound_payment_created(
        self,
        func: "Callable[[V2MoneyManagementOutboundPaymentCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementOutboundPaymentCreatedEvent` (`v2.money_management.outbound_payment.created`) event notification.
        """
        self._register(
            "v2.money_management.outbound_payment.created",
            func,
        )
        return func

    def on_v2_money_management_outbound_payment_failed(
        self,
        func: "Callable[[V2MoneyManagementOutboundPaymentFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementOutboundPaymentFailedEvent` (`v2.money_management.outbound_payment.failed`) event notification.
        """
        self._register(
            "v2.money_management.outbound_payment.failed",
            func,
        )
        return func

    def on_v2_money_management_outbound_payment_posted(
        self,
        func: "Callable[[V2MoneyManagementOutboundPaymentPostedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementOutboundPaymentPostedEvent` (`v2.money_management.outbound_payment.posted`) event notification.
        """
        self._register(
            "v2.money_management.outbound_payment.posted",
            func,
        )
        return func

    def on_v2_money_management_outbound_payment_returned(
        self,
        func: "Callable[[V2MoneyManagementOutboundPaymentReturnedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementOutboundPaymentReturnedEvent` (`v2.money_management.outbound_payment.returned`) event notification.
        """
        self._register(
            "v2.money_management.outbound_payment.returned",
            func,
        )
        return func

    def on_v2_money_management_outbound_payment_under_review(
        self,
        func: "Callable[[V2MoneyManagementOutboundPaymentUnderReviewEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementOutboundPaymentUnderReviewEvent` (`v2.money_management.outbound_payment.under_review`) event notification.
        """
        self._register(
            "v2.money_management.outbound_payment.under_review",
            func,
        )
        return func

    def on_v2_money_management_outbound_payment_updated(
        self,
        func: "Callable[[V2MoneyManagementOutboundPaymentUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementOutboundPaymentUpdatedEvent` (`v2.money_management.outbound_payment.updated`) event notification.
        """
        self._register(
            "v2.money_management.outbound_payment.updated",
            func,
        )
        return func

    def on_v2_money_management_outbound_transfer_canceled(
        self,
        func: "Callable[[V2MoneyManagementOutboundTransferCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementOutboundTransferCanceledEvent` (`v2.money_management.outbound_transfer.canceled`) event notification.
        """
        self._register(
            "v2.money_management.outbound_transfer.canceled",
            func,
        )
        return func

    def on_v2_money_management_outbound_transfer_created(
        self,
        func: "Callable[[V2MoneyManagementOutboundTransferCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementOutboundTransferCreatedEvent` (`v2.money_management.outbound_transfer.created`) event notification.
        """
        self._register(
            "v2.money_management.outbound_transfer.created",
            func,
        )
        return func

    def on_v2_money_management_outbound_transfer_failed(
        self,
        func: "Callable[[V2MoneyManagementOutboundTransferFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementOutboundTransferFailedEvent` (`v2.money_management.outbound_transfer.failed`) event notification.
        """
        self._register(
            "v2.money_management.outbound_transfer.failed",
            func,
        )
        return func

    def on_v2_money_management_outbound_transfer_posted(
        self,
        func: "Callable[[V2MoneyManagementOutboundTransferPostedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementOutboundTransferPostedEvent` (`v2.money_management.outbound_transfer.posted`) event notification.
        """
        self._register(
            "v2.money_management.outbound_transfer.posted",
            func,
        )
        return func

    def on_v2_money_management_outbound_transfer_returned(
        self,
        func: "Callable[[V2MoneyManagementOutboundTransferReturnedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementOutboundTransferReturnedEvent` (`v2.money_management.outbound_transfer.returned`) event notification.
        """
        self._register(
            "v2.money_management.outbound_transfer.returned",
            func,
        )
        return func

    def on_v2_money_management_outbound_transfer_under_review(
        self,
        func: "Callable[[V2MoneyManagementOutboundTransferUnderReviewEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementOutboundTransferUnderReviewEvent` (`v2.money_management.outbound_transfer.under_review`) event notification.
        """
        self._register(
            "v2.money_management.outbound_transfer.under_review",
            func,
        )
        return func

    def on_v2_money_management_outbound_transfer_updated(
        self,
        func: "Callable[[V2MoneyManagementOutboundTransferUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementOutboundTransferUpdatedEvent` (`v2.money_management.outbound_transfer.updated`) event notification.
        """
        self._register(
            "v2.money_management.outbound_transfer.updated",
            func,
        )
        return func

    def on_v2_money_management_payout_intent_canceled(
        self,
        func: "Callable[[V2MoneyManagementPayoutIntentCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementPayoutIntentCanceledEvent` (`v2.money_management.payout_intent.canceled`) event notification.
        """
        self._register(
            "v2.money_management.payout_intent.canceled",
            func,
        )
        return func

    def on_v2_money_management_payout_intent_created(
        self,
        func: "Callable[[V2MoneyManagementPayoutIntentCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementPayoutIntentCreatedEvent` (`v2.money_management.payout_intent.created`) event notification.
        """
        self._register(
            "v2.money_management.payout_intent.created",
            func,
        )
        return func

    def on_v2_money_management_payout_intent_pending(
        self,
        func: "Callable[[V2MoneyManagementPayoutIntentPendingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementPayoutIntentPendingEvent` (`v2.money_management.payout_intent.pending`) event notification.
        """
        self._register(
            "v2.money_management.payout_intent.pending",
            func,
        )
        return func

    def on_v2_money_management_payout_intent_posted(
        self,
        func: "Callable[[V2MoneyManagementPayoutIntentPostedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementPayoutIntentPostedEvent` (`v2.money_management.payout_intent.posted`) event notification.
        """
        self._register(
            "v2.money_management.payout_intent.posted",
            func,
        )
        return func

    def on_v2_money_management_payout_intent_processing(
        self,
        func: "Callable[[V2MoneyManagementPayoutIntentProcessingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementPayoutIntentProcessingEvent` (`v2.money_management.payout_intent.processing`) event notification.
        """
        self._register(
            "v2.money_management.payout_intent.processing",
            func,
        )
        return func

    def on_v2_money_management_payout_intent_requires_action(
        self,
        func: "Callable[[V2MoneyManagementPayoutIntentRequiresActionEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementPayoutIntentRequiresActionEvent` (`v2.money_management.payout_intent.requires_action`) event notification.
        """
        self._register(
            "v2.money_management.payout_intent.requires_action",
            func,
        )
        return func

    def on_v2_money_management_payout_intent_updated(
        self,
        func: "Callable[[V2MoneyManagementPayoutIntentUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementPayoutIntentUpdatedEvent` (`v2.money_management.payout_intent.updated`) event notification.
        """
        self._register(
            "v2.money_management.payout_intent.updated",
            func,
        )
        return func

    def on_v2_money_management_payout_method_created(
        self,
        func: "Callable[[V2MoneyManagementPayoutMethodCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementPayoutMethodCreatedEvent` (`v2.money_management.payout_method.created`) event notification.
        """
        self._register(
            "v2.money_management.payout_method.created",
            func,
        )
        return func

    def on_v2_money_management_payout_method_updated(
        self,
        func: "Callable[[V2MoneyManagementPayoutMethodUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementPayoutMethodUpdatedEvent` (`v2.money_management.payout_method.updated`) event notification.
        """
        self._register(
            "v2.money_management.payout_method.updated",
            func,
        )
        return func

    def on_v2_money_management_received_credit_available(
        self,
        func: "Callable[[V2MoneyManagementReceivedCreditAvailableEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementReceivedCreditAvailableEvent` (`v2.money_management.received_credit.available`) event notification.
        """
        self._register(
            "v2.money_management.received_credit.available",
            func,
        )
        return func

    def on_v2_money_management_received_credit_failed(
        self,
        func: "Callable[[V2MoneyManagementReceivedCreditFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementReceivedCreditFailedEvent` (`v2.money_management.received_credit.failed`) event notification.
        """
        self._register(
            "v2.money_management.received_credit.failed",
            func,
        )
        return func

    def on_v2_money_management_received_credit_returned(
        self,
        func: "Callable[[V2MoneyManagementReceivedCreditReturnedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementReceivedCreditReturnedEvent` (`v2.money_management.received_credit.returned`) event notification.
        """
        self._register(
            "v2.money_management.received_credit.returned",
            func,
        )
        return func

    def on_v2_money_management_received_credit_succeeded(
        self,
        func: "Callable[[V2MoneyManagementReceivedCreditSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementReceivedCreditSucceededEvent` (`v2.money_management.received_credit.succeeded`) event notification.
        """
        self._register(
            "v2.money_management.received_credit.succeeded",
            func,
        )
        return func

    def on_v2_money_management_received_debit_canceled(
        self,
        func: "Callable[[V2MoneyManagementReceivedDebitCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementReceivedDebitCanceledEvent` (`v2.money_management.received_debit.canceled`) event notification.
        """
        self._register(
            "v2.money_management.received_debit.canceled",
            func,
        )
        return func

    def on_v2_money_management_received_debit_created(
        self,
        func: "Callable[[V2MoneyManagementReceivedDebitCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementReceivedDebitCreatedEvent` (`v2.money_management.received_debit.created`) event notification.
        """
        self._register(
            "v2.money_management.received_debit.created",
            func,
        )
        return func

    def on_v2_money_management_received_debit_failed(
        self,
        func: "Callable[[V2MoneyManagementReceivedDebitFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementReceivedDebitFailedEvent` (`v2.money_management.received_debit.failed`) event notification.
        """
        self._register(
            "v2.money_management.received_debit.failed",
            func,
        )
        return func

    def on_v2_money_management_received_debit_mandate_canceled(
        self,
        func: "Callable[[V2MoneyManagementReceivedDebitMandateCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementReceivedDebitMandateCanceledEvent` (`v2.money_management.received_debit_mandate.canceled`) event notification.
        """
        self._register(
            "v2.money_management.received_debit_mandate.canceled",
            func,
        )
        return func

    def on_v2_money_management_received_debit_mandate_created(
        self,
        func: "Callable[[V2MoneyManagementReceivedDebitMandateCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementReceivedDebitMandateCreatedEvent` (`v2.money_management.received_debit_mandate.created`) event notification.
        """
        self._register(
            "v2.money_management.received_debit_mandate.created",
            func,
        )
        return func

    def on_v2_money_management_received_debit_mandate_expired(
        self,
        func: "Callable[[V2MoneyManagementReceivedDebitMandateExpiredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementReceivedDebitMandateExpiredEvent` (`v2.money_management.received_debit_mandate.expired`) event notification.
        """
        self._register(
            "v2.money_management.received_debit_mandate.expired",
            func,
        )
        return func

    def on_v2_money_management_received_debit_mandate_pending_cancellation(
        self,
        func: "Callable[[V2MoneyManagementReceivedDebitMandatePendingCancellationEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementReceivedDebitMandatePendingCancellationEvent` (`v2.money_management.received_debit_mandate.pending_cancellation`) event notification.
        """
        self._register(
            "v2.money_management.received_debit_mandate.pending_cancellation",
            func,
        )
        return func

    def on_v2_money_management_received_debit_mandate_updated(
        self,
        func: "Callable[[V2MoneyManagementReceivedDebitMandateUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementReceivedDebitMandateUpdatedEvent` (`v2.money_management.received_debit_mandate.updated`) event notification.
        """
        self._register(
            "v2.money_management.received_debit_mandate.updated",
            func,
        )
        return func

    def on_v2_money_management_received_debit_pending(
        self,
        func: "Callable[[V2MoneyManagementReceivedDebitPendingEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementReceivedDebitPendingEvent` (`v2.money_management.received_debit.pending`) event notification.
        """
        self._register(
            "v2.money_management.received_debit.pending",
            func,
        )
        return func

    def on_v2_money_management_received_debit_scheduled(
        self,
        func: "Callable[[V2MoneyManagementReceivedDebitScheduledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementReceivedDebitScheduledEvent` (`v2.money_management.received_debit.scheduled`) event notification.
        """
        self._register(
            "v2.money_management.received_debit.scheduled",
            func,
        )
        return func

    def on_v2_money_management_received_debit_succeeded(
        self,
        func: "Callable[[V2MoneyManagementReceivedDebitSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementReceivedDebitSucceededEvent` (`v2.money_management.received_debit.succeeded`) event notification.
        """
        self._register(
            "v2.money_management.received_debit.succeeded",
            func,
        )
        return func

    def on_v2_money_management_received_debit_updated(
        self,
        func: "Callable[[V2MoneyManagementReceivedDebitUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementReceivedDebitUpdatedEvent` (`v2.money_management.received_debit.updated`) event notification.
        """
        self._register(
            "v2.money_management.received_debit.updated",
            func,
        )
        return func

    def on_v2_money_management_recipient_verification_created(
        self,
        func: "Callable[[V2MoneyManagementRecipientVerificationCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementRecipientVerificationCreatedEvent` (`v2.money_management.recipient_verification.created`) event notification.
        """
        self._register(
            "v2.money_management.recipient_verification.created",
            func,
        )
        return func

    def on_v2_money_management_recipient_verification_updated(
        self,
        func: "Callable[[V2MoneyManagementRecipientVerificationUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementRecipientVerificationUpdatedEvent` (`v2.money_management.recipient_verification.updated`) event notification.
        """
        self._register(
            "v2.money_management.recipient_verification.updated",
            func,
        )
        return func

    def on_v2_money_management_reward_program_reward_earned(
        self,
        func: "Callable[[V2MoneyManagementRewardProgramRewardEarnedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementRewardProgramRewardEarnedEvent` (`v2.money_management.reward_program.reward_earned`) event notification.
        """
        self._register(
            "v2.money_management.reward_program.reward_earned",
            func,
        )
        return func

    def on_v2_money_management_reward_program_reward_reversed(
        self,
        func: "Callable[[V2MoneyManagementRewardProgramRewardReversedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementRewardProgramRewardReversedEvent` (`v2.money_management.reward_program.reward_reversed`) event notification.
        """
        self._register(
            "v2.money_management.reward_program.reward_reversed",
            func,
        )
        return func

    def on_v2_money_management_spending_mandate_canceled(
        self,
        func: "Callable[[V2MoneyManagementSpendingMandateCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementSpendingMandateCanceledEvent` (`v2.money_management.spending_mandate.canceled`) event notification.
        """
        self._register(
            "v2.money_management.spending_mandate.canceled",
            func,
        )
        return func

    def on_v2_money_management_spending_mandate_created(
        self,
        func: "Callable[[V2MoneyManagementSpendingMandateCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementSpendingMandateCreatedEvent` (`v2.money_management.spending_mandate.created`) event notification.
        """
        self._register(
            "v2.money_management.spending_mandate.created",
            func,
        )
        return func

    def on_v2_money_management_spending_mandate_expired(
        self,
        func: "Callable[[V2MoneyManagementSpendingMandateExpiredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementSpendingMandateExpiredEvent` (`v2.money_management.spending_mandate.expired`) event notification.
        """
        self._register(
            "v2.money_management.spending_mandate.expired",
            func,
        )
        return func

    def on_v2_money_management_spending_mandate_pending_cancellation(
        self,
        func: "Callable[[V2MoneyManagementSpendingMandatePendingCancellationEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementSpendingMandatePendingCancellationEvent` (`v2.money_management.spending_mandate.pending_cancellation`) event notification.
        """
        self._register(
            "v2.money_management.spending_mandate.pending_cancellation",
            func,
        )
        return func

    def on_v2_money_management_spending_mandate_updated(
        self,
        func: "Callable[[V2MoneyManagementSpendingMandateUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementSpendingMandateUpdatedEvent` (`v2.money_management.spending_mandate.updated`) event notification.
        """
        self._register(
            "v2.money_management.spending_mandate.updated",
            func,
        )
        return func

    def on_v2_money_management_transaction_created(
        self,
        func: "Callable[[V2MoneyManagementTransactionCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementTransactionCreatedEvent` (`v2.money_management.transaction.created`) event notification.
        """
        self._register(
            "v2.money_management.transaction.created",
            func,
        )
        return func

    def on_v2_money_management_transaction_updated(
        self,
        func: "Callable[[V2MoneyManagementTransactionUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2MoneyManagementTransactionUpdatedEvent` (`v2.money_management.transaction.updated`) event notification.
        """
        self._register(
            "v2.money_management.transaction.updated",
            func,
        )
        return func

    def on_v2_orchestrated_commerce_agreement_confirmed(
        self,
        func: "Callable[[V2OrchestratedCommerceAgreementConfirmedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2OrchestratedCommerceAgreementConfirmedEvent` (`v2.orchestrated_commerce.agreement.confirmed`) event notification.
        """
        self._register(
            "v2.orchestrated_commerce.agreement.confirmed",
            func,
        )
        return func

    def on_v2_orchestrated_commerce_agreement_created(
        self,
        func: "Callable[[V2OrchestratedCommerceAgreementCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2OrchestratedCommerceAgreementCreatedEvent` (`v2.orchestrated_commerce.agreement.created`) event notification.
        """
        self._register(
            "v2.orchestrated_commerce.agreement.created",
            func,
        )
        return func

    def on_v2_orchestrated_commerce_agreement_partially_confirmed(
        self,
        func: "Callable[[V2OrchestratedCommerceAgreementPartiallyConfirmedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2OrchestratedCommerceAgreementPartiallyConfirmedEvent` (`v2.orchestrated_commerce.agreement.partially_confirmed`) event notification.
        """
        self._register(
            "v2.orchestrated_commerce.agreement.partially_confirmed",
            func,
        )
        return func

    def on_v2_orchestrated_commerce_agreement_terminated(
        self,
        func: "Callable[[V2OrchestratedCommerceAgreementTerminatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2OrchestratedCommerceAgreementTerminatedEvent` (`v2.orchestrated_commerce.agreement.terminated`) event notification.
        """
        self._register(
            "v2.orchestrated_commerce.agreement.terminated",
            func,
        )
        return func

    def on_v2_payments_off_session_payment_attempt_failed(
        self,
        func: "Callable[[V2PaymentsOffSessionPaymentAttemptFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsOffSessionPaymentAttemptFailedEvent` (`v2.payments.off_session_payment.attempt_failed`) event notification.
        """
        self._register(
            "v2.payments.off_session_payment.attempt_failed",
            func,
        )
        return func

    def on_v2_payments_off_session_payment_attempt_started(
        self,
        func: "Callable[[V2PaymentsOffSessionPaymentAttemptStartedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsOffSessionPaymentAttemptStartedEvent` (`v2.payments.off_session_payment.attempt_started`) event notification.
        """
        self._register(
            "v2.payments.off_session_payment.attempt_started",
            func,
        )
        return func

    def on_v2_payments_off_session_payment_canceled(
        self,
        func: "Callable[[V2PaymentsOffSessionPaymentCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsOffSessionPaymentCanceledEvent` (`v2.payments.off_session_payment.canceled`) event notification.
        """
        self._register(
            "v2.payments.off_session_payment.canceled",
            func,
        )
        return func

    def on_v2_payments_off_session_payment_created(
        self,
        func: "Callable[[V2PaymentsOffSessionPaymentCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsOffSessionPaymentCreatedEvent` (`v2.payments.off_session_payment.created`) event notification.
        """
        self._register(
            "v2.payments.off_session_payment.created",
            func,
        )
        return func

    def on_v2_payments_off_session_payment_failed(
        self,
        func: "Callable[[V2PaymentsOffSessionPaymentFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsOffSessionPaymentFailedEvent` (`v2.payments.off_session_payment.failed`) event notification.
        """
        self._register(
            "v2.payments.off_session_payment.failed",
            func,
        )
        return func

    def on_v2_payments_off_session_payment_paused(
        self,
        func: "Callable[[V2PaymentsOffSessionPaymentPausedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsOffSessionPaymentPausedEvent` (`v2.payments.off_session_payment.paused`) event notification.
        """
        self._register(
            "v2.payments.off_session_payment.paused",
            func,
        )
        return func

    def on_v2_payments_off_session_payment_resumed(
        self,
        func: "Callable[[V2PaymentsOffSessionPaymentResumedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsOffSessionPaymentResumedEvent` (`v2.payments.off_session_payment.resumed`) event notification.
        """
        self._register(
            "v2.payments.off_session_payment.resumed",
            func,
        )
        return func

    def on_v2_payments_off_session_payment_succeeded(
        self,
        func: "Callable[[V2PaymentsOffSessionPaymentSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsOffSessionPaymentSucceededEvent` (`v2.payments.off_session_payment.succeeded`) event notification.
        """
        self._register(
            "v2.payments.off_session_payment.succeeded",
            func,
        )
        return func

    def on_v2_payments_settlement_allocation_intent_canceled(
        self,
        func: "Callable[[V2PaymentsSettlementAllocationIntentCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsSettlementAllocationIntentCanceledEvent` (`v2.payments.settlement_allocation_intent.canceled`) event notification.
        """
        self._register(
            "v2.payments.settlement_allocation_intent.canceled",
            func,
        )
        return func

    def on_v2_payments_settlement_allocation_intent_created(
        self,
        func: "Callable[[V2PaymentsSettlementAllocationIntentCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsSettlementAllocationIntentCreatedEvent` (`v2.payments.settlement_allocation_intent.created`) event notification.
        """
        self._register(
            "v2.payments.settlement_allocation_intent.created",
            func,
        )
        return func

    def on_v2_payments_settlement_allocation_intent_errored(
        self,
        func: "Callable[[V2PaymentsSettlementAllocationIntentErroredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsSettlementAllocationIntentErroredEvent` (`v2.payments.settlement_allocation_intent.errored`) event notification.
        """
        self._register(
            "v2.payments.settlement_allocation_intent.errored",
            func,
        )
        return func

    def on_v2_payments_settlement_allocation_intent_funds_not_received(
        self,
        func: "Callable[[V2PaymentsSettlementAllocationIntentFundsNotReceivedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsSettlementAllocationIntentFundsNotReceivedEvent` (`v2.payments.settlement_allocation_intent.funds_not_received`) event notification.
        """
        self._register(
            "v2.payments.settlement_allocation_intent.funds_not_received",
            func,
        )
        return func

    def on_v2_payments_settlement_allocation_intent_matched(
        self,
        func: "Callable[[V2PaymentsSettlementAllocationIntentMatchedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsSettlementAllocationIntentMatchedEvent` (`v2.payments.settlement_allocation_intent.matched`) event notification.
        """
        self._register(
            "v2.payments.settlement_allocation_intent.matched",
            func,
        )
        return func

    def on_v2_payments_settlement_allocation_intent_not_found(
        self,
        func: "Callable[[V2PaymentsSettlementAllocationIntentNotFoundEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsSettlementAllocationIntentNotFoundEvent` (`v2.payments.settlement_allocation_intent.not_found`) event notification.
        """
        self._register(
            "v2.payments.settlement_allocation_intent.not_found",
            func,
        )
        return func

    def on_v2_payments_settlement_allocation_intent_settled(
        self,
        func: "Callable[[V2PaymentsSettlementAllocationIntentSettledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsSettlementAllocationIntentSettledEvent` (`v2.payments.settlement_allocation_intent.settled`) event notification.
        """
        self._register(
            "v2.payments.settlement_allocation_intent.settled",
            func,
        )
        return func

    def on_v2_payments_settlement_allocation_intent_split_canceled(
        self,
        func: "Callable[[V2PaymentsSettlementAllocationIntentSplitCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsSettlementAllocationIntentSplitCanceledEvent` (`v2.payments.settlement_allocation_intent_split.canceled`) event notification.
        """
        self._register(
            "v2.payments.settlement_allocation_intent_split.canceled",
            func,
        )
        return func

    def on_v2_payments_settlement_allocation_intent_split_created(
        self,
        func: "Callable[[V2PaymentsSettlementAllocationIntentSplitCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsSettlementAllocationIntentSplitCreatedEvent` (`v2.payments.settlement_allocation_intent_split.created`) event notification.
        """
        self._register(
            "v2.payments.settlement_allocation_intent_split.created",
            func,
        )
        return func

    def on_v2_payments_settlement_allocation_intent_split_settled(
        self,
        func: "Callable[[V2PaymentsSettlementAllocationIntentSplitSettledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsSettlementAllocationIntentSplitSettledEvent` (`v2.payments.settlement_allocation_intent_split.settled`) event notification.
        """
        self._register(
            "v2.payments.settlement_allocation_intent_split.settled",
            func,
        )
        return func

    def on_v2_payments_settlement_allocation_intent_submitted(
        self,
        func: "Callable[[V2PaymentsSettlementAllocationIntentSubmittedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2PaymentsSettlementAllocationIntentSubmittedEvent` (`v2.payments.settlement_allocation_intent.submitted`) event notification.
        """
        self._register(
            "v2.payments.settlement_allocation_intent.submitted",
            func,
        )
        return func

    def on_v2_reporting_report_run_created(
        self,
        func: "Callable[[V2ReportingReportRunCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2ReportingReportRunCreatedEvent` (`v2.reporting.report_run.created`) event notification.
        """
        self._register(
            "v2.reporting.report_run.created",
            func,
        )
        return func

    def on_v2_reporting_report_run_failed(
        self,
        func: "Callable[[V2ReportingReportRunFailedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2ReportingReportRunFailedEvent` (`v2.reporting.report_run.failed`) event notification.
        """
        self._register(
            "v2.reporting.report_run.failed",
            func,
        )
        return func

    def on_v2_reporting_report_run_succeeded(
        self,
        func: "Callable[[V2ReportingReportRunSucceededEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2ReportingReportRunSucceededEvent` (`v2.reporting.report_run.succeeded`) event notification.
        """
        self._register(
            "v2.reporting.report_run.succeeded",
            func,
        )
        return func

    def on_v2_reporting_report_run_updated(
        self,
        func: "Callable[[V2ReportingReportRunUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2ReportingReportRunUpdatedEvent` (`v2.reporting.report_run.updated`) event notification.
        """
        self._register(
            "v2.reporting.report_run.updated",
            func,
        )
        return func

    def on_v2_risk_evaluation_outcome_delinquency_ready(
        self,
        func: "Callable[[V2RiskEvaluationOutcomeDelinquencyReadyEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2RiskEvaluationOutcomeDelinquencyReadyEvent` (`v2.risk.evaluation_outcome.delinquency_ready`) event notification.
        """
        self._register(
            "v2.risk.evaluation_outcome.delinquency_ready",
            func,
        )
        return func

    def on_v2_signals_account_evaluation_complete(
        self,
        func: "Callable[[V2SignalsAccountEvaluationCompleteEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2SignalsAccountEvaluationCompleteEvent` (`v2.signals.account_evaluation.complete`) event notification.
        """
        self._register(
            "v2.signals.account_evaluation.complete",
            func,
        )
        return func

    def on_v2_signals_account_signal_customer_risk_ready(
        self,
        func: "Callable[[V2SignalsAccountSignalCustomerRiskReadyEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2SignalsAccountSignalCustomerRiskReadyEvent` (`v2.signals.account_signal.customer_risk_ready`) event notification.
        """
        self._register(
            "v2.signals.account_signal.customer_risk_ready",
            func,
        )
        return func

    def on_v2_signals_account_signal_fraudulent_merchant_ready(
        self,
        func: "Callable[[V2SignalsAccountSignalFraudulentMerchantReadyEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2SignalsAccountSignalFraudulentMerchantReadyEvent` (`v2.signals.account_signal.fraudulent_merchant_ready`) event notification.
        """
        self._register(
            "v2.signals.account_signal.fraudulent_merchant_ready",
            func,
        )
        return func

    def on_v2_signals_account_signal_fraudulent_website_ready(
        self,
        func: "Callable[[V2SignalsAccountSignalFraudulentWebsiteReadyEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2SignalsAccountSignalFraudulentWebsiteReadyEvent` (`v2.signals.account_signal.fraudulent_website_ready`) event notification.
        """
        self._register(
            "v2.signals.account_signal.fraudulent_website_ready",
            func,
        )
        return func

    def on_v2_signals_account_signal_merchant_delinquency_ready(
        self,
        func: "Callable[[V2SignalsAccountSignalMerchantDelinquencyReadyEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2SignalsAccountSignalMerchantDelinquencyReadyEvent` (`v2.signals.account_signal.merchant_delinquency_ready`) event notification.
        """
        self._register(
            "v2.signals.account_signal.merchant_delinquency_ready",
            func,
        )
        return func

    def on_v2_signals_account_signal_payment_delinquency_exposure_ready(
        self,
        func: "Callable[[V2SignalsAccountSignalPaymentDelinquencyExposureReadyEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2SignalsAccountSignalPaymentDelinquencyExposureReadyEvent` (`v2.signals.account_signal.payment_delinquency_exposure_ready`) event notification.
        """
        self._register(
            "v2.signals.account_signal.payment_delinquency_exposure_ready",
            func,
        )
        return func

    def on_v2_signals_payment_retry_evaluation_canceled(
        self,
        func: "Callable[[V2SignalsPaymentRetryEvaluationCanceledEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2SignalsPaymentRetryEvaluationCanceledEvent` (`v2.signals.payment_retry_evaluation.canceled`) event notification.
        """
        self._register(
            "v2.signals.payment_retry_evaluation.canceled",
            func,
        )
        return func

    def on_v2_signals_payment_retry_evaluation_completed(
        self,
        func: "Callable[[V2SignalsPaymentRetryEvaluationCompletedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2SignalsPaymentRetryEvaluationCompletedEvent` (`v2.signals.payment_retry_evaluation.completed`) event notification.
        """
        self._register(
            "v2.signals.payment_retry_evaluation.completed",
            func,
        )
        return func

    def on_v2_signals_payment_retry_evaluation_created(
        self,
        func: "Callable[[V2SignalsPaymentRetryEvaluationCreatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2SignalsPaymentRetryEvaluationCreatedEvent` (`v2.signals.payment_retry_evaluation.created`) event notification.
        """
        self._register(
            "v2.signals.payment_retry_evaluation.created",
            func,
        )
        return func

    def on_v2_signals_payment_retry_evaluation_expired(
        self,
        func: "Callable[[V2SignalsPaymentRetryEvaluationExpiredEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2SignalsPaymentRetryEvaluationExpiredEvent` (`v2.signals.payment_retry_evaluation.expired`) event notification.
        """
        self._register(
            "v2.signals.payment_retry_evaluation.expired",
            func,
        )
        return func

    def on_v2_signals_payment_retry_evaluations_retry_recommended(
        self,
        func: "Callable[[V2SignalsPaymentRetryEvaluationsRetryRecommendedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2SignalsPaymentRetryEvaluationsRetryRecommendedEvent` (`v2.signals.payment_retry_evaluations.retry_recommended`) event notification.
        """
        self._register(
            "v2.signals.payment_retry_evaluations.retry_recommended",
            func,
        )
        return func

    def on_v2_signals_payment_retry_evaluation_updated(
        self,
        func: "Callable[[V2SignalsPaymentRetryEvaluationUpdatedEventNotification, StripeClient], CallbackReturn]",
    ):
        """
        Registers a callback for the `V2SignalsPaymentRetryEvaluationUpdatedEvent` (`v2.signals.payment_retry_evaluation.updated`) event notification.
        """
        self._register(
            "v2.signals.payment_retry_evaluation.updated",
            func,
        )
        return func

    # event-notification-registration-methods: The end of the section generated from our OpenAPI spec


class _SyncEventNotificationHandler(_BaseEventNotificationHandler[None, bool]):
    """
    Adds synchronous dispatch. Shared by the verifying and non-verifying sync
    handlers, which differ only in how they parse the incoming payload.
    """

    def _dispatch(self, event_notif: "EventNotification") -> None:
        client = self._client.with_stripe_context(event_notif.context)

        if self._pre_handle_callback and not self._pre_handle_callback(
            event_notif, client
        ):
            return

        if callback := self._callback_for(event_notif):
            callback(event_notif, client)
        else:
            self.fallback_callback(
                event_notif, client, self._unhandled_details(event_notif)
            )


class _AsyncEventNotificationHandler(
    _BaseEventNotificationHandler[Awaitable[None], Awaitable[bool]]
):
    """
    Adds asynchronous dispatch. Only the callbacks are awaited: verifying a
    signature and parsing the payload are pure CPU work, so they stay
    synchronous even here.
    """

    async def _dispatch_async(self, event_notif: "EventNotification") -> None:
        client = self._client.with_stripe_context(event_notif.context)

        if self._pre_handle_callback and not await self._pre_handle_callback(
            event_notif, client
        ):
            return

        if callback := self._callback_for(event_notif):
            await callback(event_notif, client)
        else:
            await self.fallback_callback(
                event_notif, client, self._unhandled_details(event_notif)
            )


class StripeEventNotificationHandler(_SyncEventNotificationHandler):
    """
    An on-rails experience for handling Stripe event notifications. Define callbacks for individual event types and an instance of this class will be responsible for verifying and routing the event.
    """

    def __init__(
        self,
        client: "StripeClient",
        webhook_secret: Optional[str],
        fallback_callback: FallbackCallback,
    ) -> None:
        """`webhook_secret` is only marked as `Optional` so it plays nicely with the types commonly returned from web frameworks. This raises a `ValueError` if a secret is not provided."""
        super().__init__(client, fallback_callback)
        if not webhook_secret:
            raise ValueError("webhook_secret must be a non-empty string")
        self._webhook_secret = webhook_secret

    def handle(self, webhook_body: WebhookPayload, sig_header: Optional[str]):
        """
        Process an incoming webhook, routing it to the correct registered callback (or your fallback).

        `sig_header` is only marked as `Optional` so it plays nicely with the types commonly returned from web frameworks. This raises a `SignatureVerificationError` if a signature is not provided.
        """
        # set before parsing, so that even a failed parse locks out registration.
        # modification isn't thread-safe, but we expect callbacks to get registered synchronously at startup
        # making a race condition here unlikely
        self._has_handled_events = True

        event_notif = self._client.parse_event_notification(
            webhook_body, sig_header, self._webhook_secret
        )

        self._dispatch(event_notif)

    @staticmethod
    def without_verification(
        client: "StripeClient",
        fallback_callback: FallbackCallback,
    ) -> "StripeEventNotificationHandlerWithoutVerification":
        return StripeEventNotificationHandlerWithoutVerification(
            client, fallback_callback
        )


class StripeEventNotificationHandlerWithoutVerification(
    _SyncEventNotificationHandler
):
    """
    A variant of StripeEventNotificationHandler that parses events without verifying webhook signatures. Intended for pre-authenticated channels like AWS EventBridge, Azure Event Grid, or your own pre-authenticated queuing system.

    Prefer `StripeEventNotificationHandler.without_verification()` or `client.notification_handler_without_verification()` instead of constructing it directly.
    """

    def handle(self, webhook_body: WebhookPayload):
        """
        Process an incoming webhook, routing it to the correct registered callback (or your fallback) without signature verification.
        """
        self._has_handled_events = True

        event_notif = (
            self._client.parse_event_notification_without_verification(
                webhook_body
            )
        )

        self._dispatch(event_notif)


class AsyncStripeEventNotificationHandler(_AsyncEventNotificationHandler):
    """
    The async equivalent of `StripeEventNotificationHandler`, for use from async web frameworks. Register `async def` callbacks and await `.handle_async()`.
    """

    def __init__(
        self,
        client: "StripeClient",
        webhook_secret: Optional[str],
        fallback_callback: AsyncFallbackCallback,
    ) -> None:
        """`webhook_secret` is only marked as `Optional` so it plays nicely with the types commonly returned from web frameworks. This raises a `ValueError` if a secret is not provided."""
        super().__init__(client, fallback_callback)
        if not webhook_secret:
            raise ValueError("webhook_secret must be a non-empty string")
        self._webhook_secret = webhook_secret

    async def handle_async(
        self, webhook_body: WebhookPayload, sig_header: Optional[str]
    ):
        """
        Process an incoming webhook, routing it to the correct registered callback (or your fallback).

        `sig_header` is only marked as `Optional` so it plays nicely with the types commonly returned from web frameworks. This raises a `SignatureVerificationError` if a signature is not provided.
        """
        self._has_handled_events = True

        event_notif = self._client.parse_event_notification(
            webhook_body, sig_header, self._webhook_secret
        )

        await self._dispatch_async(event_notif)

    @staticmethod
    def without_verification(
        client: "StripeClient",
        fallback_callback: AsyncFallbackCallback,
    ) -> "AsyncStripeEventNotificationHandlerWithoutVerification":
        return AsyncStripeEventNotificationHandlerWithoutVerification(
            client, fallback_callback
        )


class AsyncStripeEventNotificationHandlerWithoutVerification(
    _AsyncEventNotificationHandler
):
    """
    A variant of AsyncStripeEventNotificationHandler that parses events without verifying webhook signatures. Intended for pre-authenticated channels like AWS EventBridge, Azure Event Grid, or your own pre-authenticated queuing system.

    Prefer `AsyncStripeEventNotificationHandler.without_verification()` or `client.async_notification_handler_without_verification()` instead of constructing it directly.
    """

    async def handle_async(self, webhook_body: WebhookPayload):
        """
        Process an incoming webhook, routing it to the correct registered callback (or your fallback) without signature verification.
        """
        self._has_handled_events = True

        event_notif = (
            self._client.parse_event_notification_without_verification(
                webhook_body
            )
        )

        await self._dispatch_async(event_notif)

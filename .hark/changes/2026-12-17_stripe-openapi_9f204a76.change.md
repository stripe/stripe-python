---
title: Update generated code
pr_url: https://github.com/stripe/stripe-python/pull/2027
semver_level: major
is_stripe_api_change: true
released_in_version: 17.3.0a1
---

* Add support for new resources `v2.extend.ExtensionRun`, `v2.extend.ExtensionVersion`, and `v2.extend.Extension`
* Add support for `list` and `retrieve` methods on resource `v2.extend.Extension`
* Add support for `invoke`, `list`, and `retrieve` methods on resource `v2.extend.ExtensionVersion`
* Add support for `create_from_token` method on resource `v2.money_management.OutboundSetupIntent`
* ⚠️ Change `V2.Billing.ContractTerm.PricingOverride.priority` to be optional
* Add support for `collection_options` on `AccountLink`
* Add support for `mandate` on `Charge.PaymentMethodDetail.Swish`
* Add support for `payment_method` on `Checkout.Session.CollectedInformation`
* Add support for `line_items` on `InvoiceRenderingTemplate.RenderingSetting`, `InvoiceRenderingTemplateCreateParamsRenderingSetting`, and `InvoiceRenderingTemplateModifyParamsRenderingSetting`
* Add support for `atm_data` on `issuing.AuthorizationCaptureParams`, `issuing.TransactionCreateForceCaptureParams`, `issuing.TransactionCreateUnlinkedRefundParams`, and `issuing.TransactionRefundParams`
* Add support for `address` and `chain` on `issuing.CardModifyParamsCryptoWallet`
* Change `issuing.CardModifyParamsCryptoWallet.currency` to be optional
* Add support for `tracking_events` on `Issuing.Card.Shipping`
* Add support for new values `rerouted` and `returning_to_sender` on enum `Issuing.Card.Shipping.LatestTrackingEvent.event_type`
* Add support for `swish` on `Mandate.PaymentMethodDetail` and `SetupAttempt.PaymentMethodDetail`
* Add support for `vipps` on `Mandate.PaymentMethodDetail`, `SetupAttempt.PaymentMethodDetail`, `SetupIntent.PaymentMethodOption`, `SetupIntentConfirmParamsPaymentMethodOption`, `SetupIntentCreateParamsPaymentMethodOption`, and `SetupIntentModifyParamsPaymentMethodOption`
* Add support for `mcc` on `PaymentAttemptRecord.PaymentMethodDetail.Card`, `PaymentRecord.PaymentMethodDetail.Card`, `PaymentRecordReportPaymentAttemptParamsPaymentMethodDetailCard`, and `PaymentRecordReportPaymentParamsPaymentMethodDetailCard`
* Add support for `mandate_options` on `PaymentIntent.PaymentMethodOption.Vipp`, `PaymentIntentConfirmParamsPaymentMethodOptionVipp`, `PaymentIntentCreateParamsPaymentMethodOptionVipp`, and `PaymentIntentModifyParamsPaymentMethodOptionVipp`
* Change type of `PaymentIntentConfirmParamsPaymentMethodOptionVipp.setup_future_usage`, `PaymentIntentCreateParamsPaymentMethodOptionVipp.setup_future_usage`, and `PaymentIntentModifyParamsPaymentMethodOptionVipp.setup_future_usage` from `literal('none')` to `enum('none'|'off_session')`
* ⚠️ Remove support for `radar_options` on `PaymentIntent` and `SetupIntent`
* Add support for `swish_await_authorization` on `PaymentIntent.NextAction` and `SetupIntent.NextAction`
* ⚠️ Change type of `PaymentIntent.PaymentMethodOption.Vipp.setup_future_usage` from `literal('none')` to `enum('none'|'off_session')`
* Add support for `customer_presence` on `PaymentRecordReportPaymentAttemptParams`
* Add support for `network_advice_code`, `network_decline_code`, and `network` on `PaymentRecordReportPaymentAttemptParamsPaymentMethodDetailCard` and `PaymentRecordReportPaymentParamsPaymentMethodDetailCard`
* Add support for `cashapp`, `paypal`, and `type` on `Radar.PaymentEvaluation.PaymentDetail.PaymentMethodDetail` and `radar.PaymentEvaluationCreateParamsPaymentDetailPaymentMethodDetail`
* Add support for `dependencies`, `pending`, and `status` on `Radar.PaymentEvaluation.Rule`
* ⚠️ Change type of `Refund.payment_record` from `string` to `nullable(expandable($PaymentRecord))`
* Add support for `is_free_trial` on `SetupIntentConfirmParamsRadarOption` and `SetupIntentCreateParamsRadarOption`
* ⚠️ Remove support for `session` on `SetupIntentConfirmParamsRadarOption` and `SetupIntentCreateParamsRadarOption`
* Add support for `swish_handle_redirect_or_display_qr_code` on `SetupIntent.NextAction`
* Add support for new value `off` on enums `V2.Billing.BillSetting.Calculation.Tax.type`, `V2.Billing.BillSettingVersion.Calculation.Tax.type`, `v2.billing.BillSettingCreateParamsCalculationTax.type`, and `v2.billing.BillSettingModifyParamsCalculationTax.type`
* Add support for `test_clock` on `V2.Billing.Contract`
* ⚠️ Remove support for `one_time_fees`, `pricing_lines`, and `pricing_overrides` on `V2.Billing.Contract`
* Add support for `collection_method`, `default_payment_method`, `invoice_time_until_due`, `payment_method_configuration`, and `tax` on `V2.Billing.Contract.BillingSetting`, `v2.billing.ContractCreateParamsBillingSetting`, and `v2.billing.ContractModifyParamsBillingSetting`
* ⚠️ Remove support for `bill_settings_details`, `billing_profile_details`, and `collection_settings_details` on `V2.Billing.Contract.BillingSetting`, `v2.billing.ContractCreateParamsBillingSetting`, and `v2.billing.ContractModifyParamsBillingSetting`
* Add support for `has_more` on `V2.Billing.Contract.Term`
* ⚠️ Change `V2.Billing.Group.next_billing_date` to be optional
* ⚠️ Add support for new value `subscription_details` on enums `V2.Billing.IntentAction.Deactivate.type`, `V2.Billing.IntentAction.Modify.type`, `V2.Billing.IntentAction.Subscribe.type`, `v2.billing.IntentCreateParamsActionDeactivate.type`, `v2.billing.IntentCreateParamsActionModify.type`, and `v2.billing.IntentCreateParamsActionSubscribe.type`
* ⚠️ Remove support for value `v1_subscription_details` from enums `V2.Billing.IntentAction.Deactivate.type`, `V2.Billing.IntentAction.Modify.type`, `V2.Billing.IntentAction.Subscribe.type`, `v2.billing.IntentCreateParamsActionDeactivate.type`, `v2.billing.IntentCreateParamsActionModify.type`, and `v2.billing.IntentCreateParamsActionSubscribe.type`
* Add support for `subscription_details` on `V2.Billing.IntentAction.Subscribe` and `v2.billing.IntentCreateParamsActionSubscribe`
* ⚠️ Remove support for `v1_subscription_details` on `V2.Billing.IntentAction.Subscribe` and `v2.billing.IntentCreateParamsActionSubscribe`
* Add support for `momo_payments` on `V2.Core.Account.Configuration.Merchant.Capability`, `v2.core.AccountCreateParamsConfigurationMerchantCapability`, and `v2.core.AccountModifyParamsConfigurationMerchantCapability`
* Add support for `event_filters_api_version` and `event_filters` on `V2.Core.EventDestination`, `v2.core.EventDestinationCreateParams`, and `v2.core.EventDestinationModifyParams`
* Add support for `underlying_card` on `V2.Core.Vault.NetworkToken`
* Add support for `balance_type` on `V2.MoneyManagement.CurrencyConversion` and `v2.money_management.CurrencyConversionCreateParams`
* Add support for `base_rate` on `V2.MoneyManagement.CurrencyConversion`
* ⚠️ Remove support for `exchange_rate` on `V2.MoneyManagement.CurrencyConversion`
* Add support for new values `account_closed`, `account_frozen_or_blocked`, `altered_or_fictitious_item`, `branch_or_account_sold`, `cannot_be_represented`, `cannot_determine_amount`, `could_not_process`, `duplicate_presentment`, `endorsement_irregular`, `endorsement_missing`, `forged_and_counterfeit_warranty_breach`, `forgery`, `image_security_check_failed`, `item_exceeds_dollar_limit`, `non_cash_item`, `post_dated`, `rcc_warranty_breach`, `refer_to_image`, `refer_to_maker`, `retired_or_ineligible_routing_number`, `signature_irregular`, `signature_missing`, `stale_dated`, `stop_payment`, `unable_to_locate_account`, `uncollected_funds`, `unusable_image`, and `warranty_breach` on enum `V2.MoneyManagement.FundingIntent.NextAction.HandleFailure.reason`
* Add support for `return_code` on `V2.MoneyManagement.InboundTransfer.TransferHistory.BankDebitFailed`, `V2.MoneyManagement.InboundTransfer.TransferHistory.BankDebitReturned`, and `v2.money_management.InboundTransferFailParams`
* Add support for `amount_total`, `presentment_details`, `retries`, and `total_details` on `V2.Payments.OffSessionPayment`
* Add support for `automatic_tax`, `currency`, `customer_account`, `future_payment_context`, and `items` on `V2.Payments.OffSessionPayment` and `v2.payments.OffSessionPaymentCreateParams`
* ⚠️ Remove support for `amount_requested` and `last_authorization_attempt_error` on `V2.Payments.OffSessionPayment`
* ⚠️ Remove support for `cadence` and `retry_details` on `V2.Payments.OffSessionPayment` and `v2.payments.OffSessionPaymentCreateParams`
* ⚠️ Add support for new values `customer_invalid` and `payment_method_currency_invalid` on enum `V2.Payments.OffSessionPayment.failure_reason`
* ⚠️ Remove support for value `authorization_expired` from enum `V2.Payments.OffSessionPayment.failure_reason`
* ⚠️ Add support for new value `pending_initial_attempt` on enum `V2.Payments.OffSessionPayment.status`
* ⚠️ Remove support for value `pending` from enum `V2.Payments.OffSessionPayment.status`
* ⚠️ Change `V2.Payments.OffSessionPayment.customer` to be optional
* ⚠️ Remove support for values `account_restricted`, `account_reviewed`, `account_suspended`, `custom_marketing_action`, `login_decision`, and `registration_decision` from enum `v2.signals.AccountEvaluationCreateParamsAccountActivityDetailData.type`
* Add support for `raw_amount` on `v2.payments.OffSessionPaymentCreateParams`
* ⚠️ Add support for `retries` on `v2.payments.OffSessionPaymentCreateParams`
* ⚠️ Remove support for `amount` on `v2.payments.OffSessionPaymentCreateParams`
* Add support for `last4` and `network_token` on `v2.payments.OffSessionPaymentCreateParamsPaymentMethodDatumCard`
* ⚠️ Add support for `stored_credential_usage` on `v2.payments.OffSessionPaymentCreateParamsPaymentMethodOptionCard`
* Change `v2.payments.OffSessionPaymentCreateParams.customer` to be optional
* ⚠️ Remove support for values `one_time_fees`, `pricing_lines`, and `pricing_overrides` from enums `v2.billing.ContractActivateParams.include`, `v2.billing.ContractCancelParams.include`, `v2.billing.ContractCreateParams.include`, `v2.billing.ContractListParams.include`, `v2.billing.ContractModifyParams.include`, and `v2.billing.ContractRetrieveParams.include`
* ⚠️ Add support for `customer` on `v2.billing.ContractCreateParams`
* ⚠️ Remove support for `last_attempt_error` on `EventsV2PaymentsOffSessionPaymentAttemptFailedEvent` and `EventsV2PaymentsOffSessionPaymentFailedEvent`
* Add support for event notifications `V2CoreHealthPaymentMethodMaintenanceWindowRescheduledEvent` and `V2CoreHealthPaymentMethodMaintenanceWindowScheduledEvent`
* Add support for event notification `V2CoreVaultNetworkTokenUnderlyingCardUpdatedEvent` with related object `v2.core.vault.NetworkToken`
* ⚠️ Remove error type `FeatureNotEnabledError` on `v2.money_management.CurrencyConversion#create`
* ⚠️ Add error type `ServiceUnavailableError` on `v2.core.vault.NetworkToken#create_from_credential`, `v2.core.vault.NetworkToken#create`, and `v2.core.vault.NetworkToken#generate_cryptogram`
* ⚠️ Add error type `CannotProceedError` on `v2.billing.Contract#activate`, `v2.billing.Contract#cancel`, and `v2.billing.Contract#delete`
* Add support for error codes `cash_funding_intent_daily_transaction_count_exceeded_3`, `cash_funding_intent_monthly_transaction_count_exceeded_20`, and `cash_funding_intent_weekly_transaction_count_exceeded_12` on `CannotProceedError`
* ⚠️ Remove support for error code `one_time_fee_already_billed` on `CannotProceedError`
* Add support for error code `network_unavailable` on `ServiceUnavailableError`

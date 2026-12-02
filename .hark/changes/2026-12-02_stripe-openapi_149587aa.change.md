---
title: Update generated code
pr_url: https://github.com/stripe/stripe-python/pull/2004
semver_level: major
is_stripe_api_change: true
released_in_version: 17.2.0a2
---

* Add support for new resources `v2.money_management.DisputeAdjustment`, `v2.money_management.Dispute`, and `v2.risk.EvaluationOutcome`
* ⚠️ Remove support for `update_crypto_refund_address` method on resource `PaymentIntent`
* ⚠️ Remove support for `attach_cadence` method on resource `Subscription`
* Add support for `fail` and `succeed` methods on resource `v2.money_management.InboundTransfer`
* Add support for `list` and `retrieve` methods on resources `v2.money_management.DisputeAdjustment` and `v2.risk.EvaluationOutcome`
* Add support for `create`, `list`, and `retrieve` methods on resource `v2.money_management.Dispute`
* Add support for `create` and `modify` methods on resource `v2.money_management.SpendingMandate`
* Add support for `billing_scheme`, `tiers_mode`, and `tiers` on `V2.Billing.Contract.PricingLine.Datum.Pricing.PriceDetail.PricingOverride.Datum.OverwritePrice`, `V2.Billing.ContractTerm.PricingOverride.Overwrite`, `v2.billing.ContractCreateParamsTermPricingOverrideOverwrite`, and `v2.billing.ContractModifyParamsActionAddTermPricingOverrideOverwrite`
* Add support for `quantity` on `V2.Billing.ContractTerm.ScheduledFee.BillSchedule.Custom`, `v2.billing.ContractCreateParamsTermScheduledFeeBillScheduleCustom`, `v2.billing.ContractModifyParamsActionAddTermScheduledFeeBillScheduleCustom`, and `v2.billing.ContractModifyParamsActionUpdateTermScheduledFeeBillScheduleCustom`
* Add support for `unit_amount_decimal` on `V2.Billing.ContractTerm.ScheduledFee.BillSchedule.Custom`
* ⚠️ Remove support for `amount` on `V2.Billing.ContractTerm.ScheduledFee.BillSchedule.Custom`, `v2.billing.ContractCreateParamsTermScheduledFeeBillScheduleCustom`, `v2.billing.ContractModifyParamsActionAddTermScheduledFeeBillScheduleCustom`, and `v2.billing.ContractModifyParamsActionUpdateTermScheduledFeeBillScheduleCustom`
* Change `BalanceSettings.Payment.default_settlement_currency` to be required
* Change `BalanceSettings.Payment.settlement_currencies` to be required
* Add support for `payment_method_update` on `BillingPortal.Session.Flow` and `billing_portal.SessionCreateParamsFlowDatum`
* Add support for `benefits` on `Charge.PaymentMethodDetail.CardPresent`, `ConfirmationToken.PaymentMethodPreview.Card.GeneratedFrom.PaymentMethodDetail.CardPresent`, `ConfirmationToken.PaymentMethodPreview.CardPresent`, `PaymentAttemptRecord.PaymentMethodDetail.CardPresent`, `PaymentMethod.Card.GeneratedFrom.PaymentMethodDetail.CardPresent`, `PaymentMethod.CardPresent`, and `PaymentRecord.PaymentMethodDetail.CardPresent`
* Add support for `mandate` on `Charge.PaymentMethodDetail.TossPay`
* Add support for new values `aeon_pay`, `au_pay`, `dbarai`, `merpay`, and `rakuten_pay` on enum `checkout.SessionCreateParams.allowed_payment_method_types`
* Add support for new values `aeon_pay`, `au_pay`, `dbarai`, `merpay`, and `rakuten_pay` on enum `checkout.SessionCreateParams.excluded_payment_method_types`
* Add support for `template_version` on `Checkout.Session.InvoiceCreation.InvoiceDatum.RenderingOption`, `PaymentLink.InvoiceCreation.InvoiceDatum.RenderingOption`, and `checkout.SessionCreateParamsInvoiceCreationInvoiceDatumRenderingOption`
* Add support for `one_time_price` on `Checkout.Session.Item` and `checkout.SessionCreateParamsItem`
* Add support for new value `one_time_price` on enums `Checkout.Session.Item.type` and `checkout.SessionCreateParamsItem.type`
* Add support for `source_url` and `user_agent` on `Checkout.Session.MarketingAttribution.AdConversion`, `Customer.MarketingAttribution.AdConversion`, `CustomerCreateParamsMarketingAttributionAdConversion`, `CustomerModifyParamsMarketingAttributionAdConversion`, and `checkout.SessionCreateParamsMarketingAttributionAdConversion`
* Add support for new value `heycentric` on enums `Checkout.Session.AutomaticSurcharge.provider` and `PaymentLink.AutomaticSurcharge.provider`
* ⚠️ Change type of `Crypto.DepositAddress.SupportedToken.token_currency` from `literal('usdc')` to `enum('ousd'|'phantom_cash'|'usdc')`
* Add support for `payment_method` on `crypto.OnrampSessionCreateParams`
* Add support for `payment_method_options` on `crypto.OnrampSessionCheckoutParams`
* Add support for `creation_source` on `CustomerTaxExemption`
* Add support for `appeal_method` on `Dispute.EvidenceDetail`
* Add support for `dispute_id` on `Dispute.PaymentMethodDetail.Klarna`
* Add support for `suspicious_behavior` on `Identity.VerificationReport.Signal`
* ⚠️ Add support for new value `presentation_attack` on enum `Identity.VerificationReport.Signal.FraudulentDocument.Indicator.indicator`
* ⚠️ Remove support for value `static_document` from enum `Identity.VerificationReport.Signal.FraudulentDocument.Indicator.indicator`
* ⚠️ Add support for new value `presentation_attack` on enum `Identity.VerificationReport.Signal.FraudulentSelfie.Indicator.indicator`
* ⚠️ Remove support for value `static_selfie` from enum `Identity.VerificationReport.Signal.FraudulentSelfie.Indicator.indicator`
* Add support for `custom_plain_text` on `InvoiceRenderingTemplate.RenderingSetting.InvoicePdf.Block`, `InvoiceRenderingTemplateCreateParamsRenderingSettingInvoicePdfBlock`, and `InvoiceRenderingTemplateModifyParamsRenderingSettingInvoicePdfBlock`
* Add support for new value `custom_plain_text` on enums `InvoiceRenderingTemplate.RenderingSetting.InvoicePdf.Block.type`, `InvoiceRenderingTemplateCreateParamsRenderingSettingInvoicePdfBlock.type`, and `InvoiceRenderingTemplateModifyParamsRenderingSettingInvoicePdfBlock.type`
* ⚠️ Remove support for `applied_credit_memos` on `Invoice` and `QuotePreviewInvoice`
* Add support for `atm_data` on `Issuing.Authorization` and `Issuing.Transaction`
* Add support for `flexible_credential` on `Issuing.Card`
* Add support for `aeon_pay`, `au_pay`, `dbarai`, `merpay`, and `rakuten_pay` on `Mandate.PaymentMethodDetail`, `PaymentIntent.PaymentMethodOption`, `PaymentIntentConfirmParamsPaymentMethodOption`, `PaymentIntentCreateParamsPaymentMethodOption`, `PaymentIntentModifyParamsPaymentMethodOption`, and `SetupAttempt.PaymentMethodDetail`
* Add support for `stripe` on `PaymentAttemptRecord.ProcessorDetail` and `PaymentRecord.ProcessorDetail`
* Add support for new value `stripe` on enums `PaymentAttemptRecord.ProcessorDetail.type` and `PaymentRecord.ProcessorDetail.type`
* ⚠️ Remove support for `static_address` on `PaymentIntent.PaymentMethodOption.Crypto.DepositOption`, `PaymentIntentConfirmParamsPaymentMethodOptionCryptoDepositOption`, `PaymentIntentCreateParamsPaymentMethodOptionCryptoDepositOption`, and `PaymentIntentModifyParamsPaymentMethodOptionCryptoDepositOption`
* ⚠️ Remove support for values `ethereum` and `polygon` from enums `PaymentIntent.PaymentMethodOption.Crypto.DepositOption.networks`, `PaymentIntentConfirmParamsPaymentMethodOptionCryptoDepositOption.networks`, `PaymentIntentCreateParamsPaymentMethodOptionCryptoDepositOption.networks`, and `PaymentIntentModifyParamsPaymentMethodOptionCryptoDepositOption.networks`
* ⚠️ Remove support for values `ethereum` and `polygon` from enums `PaymentIntent.PaymentMethodOption.Crypto.TransactionVerificationOption.network`, `PaymentIntentConfirmParamsPaymentMethodOptionCryptoTransactionVerificationOption.network`, `PaymentIntentCreateParamsPaymentMethodOptionCryptoTransactionVerificationOption.network`, `PaymentIntentModifyParamsPaymentMethodOptionCryptoTransactionVerificationOption.network`, and `PaymentIntentSimulateCryptoDepositParams.network`
* ⚠️ Add support for new values `ousd` and `phantom_cash` on enums `PaymentIntent.NextAction.CryptoDisplayDetail.DepositAddress.Base.SupportedToken.token_currency`, `PaymentIntent.NextAction.CryptoDisplayDetail.DepositAddress.Solana.SupportedToken.token_currency`, `PaymentIntent.NextAction.CryptoDisplayDetail.DepositAddress.Tempo.SupportedToken.token_currency`, and `PaymentIntentSimulateCryptoDepositParams.token_currency`
* ⚠️ Remove support for values `usdg` and `usdp` from enums `PaymentIntent.NextAction.CryptoDisplayDetail.DepositAddress.Base.SupportedToken.token_currency`, `PaymentIntent.NextAction.CryptoDisplayDetail.DepositAddress.Solana.SupportedToken.token_currency`, `PaymentIntent.NextAction.CryptoDisplayDetail.DepositAddress.Tempo.SupportedToken.token_currency`, and `PaymentIntentSimulateCryptoDepositParams.token_currency`
* ⚠️ Remove support for `ethereum` and `polygon` on `PaymentIntent.NextAction.CryptoDisplayDetail.DepositAddress`
* ⚠️ Remove support for `refund_address` on `PaymentIntent.NextAction.CryptoDisplayDetail.DepositAddress.Base`, `PaymentIntent.NextAction.CryptoDisplayDetail.DepositAddress.Solana`, and `PaymentIntent.NextAction.CryptoDisplayDetail.DepositAddress.Tempo`
* Change type of `PaymentIntent.RadarOption.is_free_trial_transaction` and `SetupIntent.RadarOption.is_free_trial_transaction` from `nullable(boolean)` to `boolean`
* Add support for new values `aeon_pay`, `au_pay`, `dbarai`, `merpay`, and `rakuten_pay` on enums `PaymentLink.payment_method_types`, `PaymentLinkCreateParams.payment_method_types`, and `PaymentLinkModifyParams.payment_method_types`
* Add support for `carecredit` and `getflex` on `PaymentMethodConfigurationCreateParams`, `PaymentMethodConfigurationModifyParams`, `PaymentMethodConfiguration`, and `SetupAttempt.PaymentMethodDetail`
* Add support for `sezzle` on `PaymentMethodConfigurationCreateParams`, `PaymentMethodConfigurationModifyParams`, and `PaymentMethodConfiguration`
* Add support for `additional_details` on `Radar.AccountEvaluation.Signal.AccountSharing` and `Radar.AccountEvaluation.Signal.MultiAccounting`
* ⚠️ Change type of `RefundCreateParamsPaymentMethodDatum.type` from `enum` to `literal('gift_card')`
* Change `shared_payment.IssuedTokenCreateParams.seller_details` to be optional
* Add support for `treasury_tipped_occupation_code` on `Tax.Form.Us1099K`, `Tax.Form.Us1099Misc`, and `Tax.Form.Us1099Nec`
* Add support for `gift_card` on `Terminal.Reader.Action.RefundPayment.RefundPaymentConfig` and `terminal.ReaderRefundPaymentParamsRefundPaymentConfig`
* Add support for `tiering_mode` on `V2.Billing.Contract.PricingLine.Datum.Pricing.PriceDetail.PricingOverride.Datum.OverwritePrice`
* Add support for new value `user_buyer_classification` on enum `V2.Core.AccountEvaluation.evaluations_triggered`
* Add support for `chf`, `hkd`, `huf`, `jpy`, `ron`, and `zar` on `V2.Core.Account.Configuration.MoneyManager.Capability.BusinessStorage.Inbound`, `V2.Core.Account.Configuration.MoneyManager.Capability.BusinessStorage.Outbound`, `v2.core.AccountCreateParamsConfigurationMoneyManagerCapabilityBusinessStorageInbound`, `v2.core.AccountCreateParamsConfigurationMoneyManagerCapabilityBusinessStorageOutbound`, `v2.core.AccountModifyParamsConfigurationMoneyManagerCapabilityBusinessStorageInbound`, and `v2.core.AccountModifyParamsConfigurationMoneyManagerCapabilityBusinessStorageOutbound`
* Add support for `reserves_funds` on `V2.Core.Account.FutureRequirement.Entry.Impact` and `V2.Core.Account.Requirement.Entry.Impact`
* Add support for `self_custodial_wallet` on `V2.Core.Account.Identity.Attestation.TermsOfService`, `v2.core.AccountCreateParamsIdentityAttestationTermsOfService`, and `v2.core.AccountModifyParamsIdentityAttestationTermsOfService`
* Add support for new value `shared_payment_token_issuer` on enums `V2.Core.FeeBatch.CollectedBy.type` and `V2.Core.FeeEntry.ChargedBy.type`
* Add support for new value `canceled` on enum `V2.Core.FeeBatch.status`
* Add support for `canceled_at` on `V2.Core.FeeBatch.StatusTransition`
* Add support for `status` on `V2.Core.FeeEntry`
* Add support for `shared_payment_token_issuer` on `V2.Core.FeeEntry.ChargedBy`
* Add support for new value `referral_fee` on enum `V2.Core.FeeEntry.type`
* Add support for `flow_settings` on `V2.MoneyManagement.FinancialAccount` and `v2.money_management.FinancialAccountModifyParams`
* Add support for `disputed` on `V2.MoneyManagement.ReceivedDebit`
* Add support for new value `sepa` on enums `V2.MoneyManagement.ReceivedDebit.BankTransfer.network` and `v2.money_management.FinancialAddressDebitSimulationDebitParams.network`
* Add support for new value `sepa_bank_account` on enum `V2.MoneyManagement.ReceivedDebit.BankTransfer.origin_type`
* Add support for `iban` on `V2.MoneyManagement.ReceivedDebit.BankTransfer.OriginatingBankAccount`
* Add support for new value `iban` on enum `V2.MoneyManagement.ReceivedDebit.BankTransfer.OriginatingBankAccount.type`
* Add support for new value `sepa_bank_account` on enum `V2.MoneyManagement.ReceivedDebit.BankTransfer.payment_method_type`
* Add support for new values `debits_disabled` and `transaction_limit_exceeded` on enum `V2.MoneyManagement.ReceivedDebit.StatusDetail.Failed.reason`
* Add support for new value `dispute_won` on enum `V2.MoneyManagement.ReceivedDebit.StatusDetail.Returned.reason`
* Add support for `ach` on `V2.MoneyManagement.SpendingMandate.BankTransfer`
* Add support for new values `ach` and `sepa` on enum `V2.MoneyManagement.SpendingMandate.BankTransfer.network`
* Add support for new value `dispute_adjustment` on enums `V2.MoneyManagement.Transaction.category` and `V2.MoneyManagement.TransactionEntry.TransactionDetail.category`
* Add support for `dispute_adjustment` on `V2.MoneyManagement.Transaction.Flow` and `V2.MoneyManagement.TransactionEntry.TransactionDetail.Flow`
* Add support for new value `dispute_adjustment` on enums `V2.MoneyManagement.Transaction.Flow.type` and `V2.MoneyManagement.TransactionEntry.TransactionDetail.Flow.type`
* Add support for `user_buyer_classification` on `V2.Signals.AccountEvaluation.EvaluatedSignal` and `V2.Signals.AccountSignal`
* Add support for new value `user_buyer_classification` on enum `V2.Signals.AccountEvaluation.pending_signals`
* Add support for new value `user_buyer_classification` on enums `V2.Signals.AccountEvaluation.requested_signals` and `v2.signals.AccountEvaluationCreateParams.requested_signals`
* Add support for new value `user_buyer_classification` on enums `V2.Signals.AccountSignal.type` and `v2.signals.AccountSignalListParams.type`
* Add support for `network_details` on `v2.money_management.FinancialAddressDebitSimulationDebitParams`
* Add support for `network` on `v2.money_management.SpendingMandateListParams`
* Add support for `statuses` on `v2.core.FeeBatchListParams`
* Add support for new value `user_buyer_classification` on enum `v2.core.AccountEvaluationCreateParams.signals`
* ⚠️ Add support for `unit_amount_decimal` on `v2.billing.ContractCreateParamsTermScheduledFeeBillScheduleCustom`, `v2.billing.ContractModifyParamsActionAddTermScheduledFeeBillScheduleCustom`, and `v2.billing.ContractModifyParamsActionUpdateTermScheduledFeeBillScheduleCustom`
* Add support for new values `business_storage.inbound.chf`, `business_storage.inbound.hkd`, `business_storage.inbound.huf`, `business_storage.inbound.jpy`, `business_storage.inbound.ron`, `business_storage.inbound.zar`, `business_storage.outbound.chf`, `business_storage.outbound.hkd`, `business_storage.outbound.huf`, `business_storage.outbound.jpy`, `business_storage.outbound.ron`, and `business_storage.outbound.zar` on enum `EventsV2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEvent.updated_capability`
* Add support for event notifications `V2MoneyManagementDisputeCreatedEvent`, `V2MoneyManagementDisputeLostEvent`, `V2MoneyManagementDisputeUpdatedEvent`, and `V2MoneyManagementDisputeWonEvent` with related object `v2.money_management.Dispute`
* Add support for event notification `V2MoneyManagementDisputeAdjustmentCreatedEvent` with related object `v2.money_management.DisputeAdjustment`
* Add support for event notification `V2RiskEvaluationOutcomeDelinquencyReadyEvent` with related object `v2.risk.EvaluationOutcome`
* Add support for error code `dispute_already_exists` on `AlreadyExistsError`
* Add support for error codes `cash_funding_intent_amount_too_large`, `cash_funding_intent_amount_too_small`, `cash_funding_intent_cannot_be_confirmed`, `dispute_path_unavailable`, `dispute_reason_not_supported`, `dispute_target_invalid_status`, and `dispute_window_closed` on `CannotProceedError`

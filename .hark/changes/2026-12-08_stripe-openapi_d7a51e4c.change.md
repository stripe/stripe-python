---
title: Update generated code
pr_url: https://github.com/stripe/stripe-python/pull/2016
semver_level: minor
is_stripe_api_change: true
released_in_version: 17.2.0a3
---

* Add support for new resources `PricingExperimentAssignment`, `PricingExperiment`, `v2.core.AccountMerge`, `v2.core.AccountTaxInformationRequirementsUpdateResult`, and `v2.core.vault.OutboundRoute`
* Add support for `resolve` and `retrieve` methods on resource `PricingExperiment`
* Add support for `create`, `delete`, `list`, `modify`, and `retrieve` methods on resource `v2.core.vault.OutboundRoute`
* Add support for `create` and `retrieve` methods on resource `v2.core.AccountMerge`
* Add support for `update_tax_information_requirements` method on resource `v2.core.Account`
* Add support for `country` on `Capital.FinancingOffer`
* Change `Charge.PaymentMethodDetail.Pix.bank_transaction_id`, `PaymentAttemptRecord.PaymentMethodDetail.Pix.bank_transaction_id`, and `PaymentRecord.PaymentMethodDetail.Pix.bank_transaction_id` to be required
* Add support for `pricing_experiment_assignment` on `Checkout.Session` and `checkout.SessionCreateParams`
* Add support for new values `carecredit`, `getflex`, and `sezzle` on enum `checkout.SessionCreateParams.allowed_payment_method_types`
* Add support for new values `carecredit`, `getflex`, and `sezzle` on enum `checkout.SessionCreateParams.excluded_payment_method_types`
* Add support for `tax_rates` on `Checkout.Session.Item.Subscription.Item` and `checkout.SessionCreateParamsItemSubscriptionItem`
* Add support for `payment_record` on `Dispute` and `Review`
* Add support for `ownership_verified` on `Identity.VerificationReport.Email` and `Identity.VerificationReport.Phone`
* Add support for `contract_details` on `Invoice.Parent`, `InvoiceItem.Parent`, `InvoiceLineItem.Parent`, and `QuotePreviewInvoice.Parent`
* Add support for new value `contract_details` on enum `InvoiceItem.Parent.type`
* Add support for new value `toss_pay` on enums `Invoice.PaymentSetting.payment_method_types`, `InvoiceCreateParamsPaymentSetting.payment_method_types`, `InvoiceModifyParamsPaymentSetting.payment_method_types`, `QuotePreviewInvoice.PaymentSetting.payment_method_types`, `Subscription.PaymentSetting.payment_method_types`, `SubscriptionCreateParamsPaymentSetting.payment_method_types`, and `SubscriptionModifyParamsPaymentSetting.payment_method_types`
* Add support for `contract` on `InvoiceListParams`
* Add support for new value `contract_details` on enums `Invoice.Parent.type` and `QuotePreviewInvoice.Parent.type`
* Add support for new value `contract_details` on enum `InvoiceLineItem.Parent.type`
* Add support for `atm_data` on `issuing.AuthorizationCreateParams`
* Add support for `latest_tracking_event` on `Issuing.Card.Shipping`
* Add support for new value `australia_post` on enum `Issuing.Card.Shipping.carrier`
* Add support for `funding_source_group` on `PaymentAttemptRecord.PaymentMethodDetail.Card.Wallet.Link` and `PaymentRecord.PaymentMethodDetail.Card.Wallet.Link`
* Add support for `funding_sources` on `PaymentAttemptRecord.PaymentMethodDetail.Link` and `PaymentRecord.PaymentMethodDetail.Link`
* Add support for `derived_transfers` on `PaymentAttemptRecord.ProcessorDetail.Stripe` and `PaymentRecord.ProcessorDetail.Stripe`
* Change `PaymentIntent.NextAction.PixDisplayQrCode.data` to be required
* Change `PaymentIntent.NextAction.PixDisplayQrCode.expires_at` to be required
* Change `PaymentIntent.NextAction.PixDisplayQrCode.hosted_instructions_url` to be required
* Change `PaymentIntent.NextAction.PixDisplayQrCode.image_url_png` to be required
* Change `PaymentIntent.NextAction.PixDisplayQrCode.image_url_svg` to be required
* Add support for new values `carecredit`, `getflex`, and `sezzle` on enums `PaymentLink.payment_method_types`, `PaymentLinkCreateParams.payment_method_types`, and `PaymentLinkModifyParams.payment_method_types`
* Add support for `additional_details` on `Radar.CustomerEvaluation.Signal.AccountSharing`, `Radar.CustomerEvaluation.Signal.MultiAccounting`, and `Radar.PaymentEvaluation`
* Add support for new value `bot` on enums `Radar.PaymentEvaluation.requested_signals` and `radar.PaymentEvaluationCreateParams.requested_signals`
* Add support for `bot` on `Radar.PaymentEvaluation.Signal`
* Add support for `issuing_card` on `shared_payment.IssuedTokenCreateParams`
* Change `shared_payment.IssuedTokenCreateParams.payment_method` to be optional
* Add support for `payment_instruction` on `V2.Core.Account.Configuration.Merchant.Capability`, `v2.core.AccountCreateParamsConfigurationMerchantCapability`, and `v2.core.AccountModifyParamsConfigurationMerchantCapability`
* Add support for `eur` and `gbp` on `V2.Core.Account.Configuration.MoneyManager.Capability.ConsumerStorage.Inbound`, `V2.Core.Account.Configuration.MoneyManager.Capability.ConsumerStorage.Outbound`, `v2.core.AccountCreateParamsConfigurationMoneyManagerCapabilityConsumerStorageInbound`, `v2.core.AccountCreateParamsConfigurationMoneyManagerCapabilityConsumerStorageOutbound`, `v2.core.AccountModifyParamsConfigurationMoneyManagerCapabilityConsumerStorageInbound`, and `v2.core.AccountModifyParamsConfigurationMoneyManagerCapabilityConsumerStorageOutbound`
* Add support for new values `consumer_storage.inbound.eur`, `consumer_storage.inbound.gbp`, `consumer_storage.outbound.eur`, `consumer_storage.outbound.gbp`, and `payment_instruction` on enums `V2.Core.Account.FutureRequirement.Entry.Impact.RestrictsCapability.capability` and `V2.Core.Account.Requirement.Entry.Impact.RestrictsCapability.capability`
* Add support for `metadata` on `V2.MoneyManagement.InboundTransfer` and `v2.money_management.InboundTransferCreateParams`
* Add support for new value `chf` on enum `v2.money_management.FinancialAddressCreateParamsBankAccount.currency`
* Add support for new value `payment_instruction` on enum `EventsV2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent.updated_capability`
* Add support for new values `consumer_storage.inbound.eur`, `consumer_storage.inbound.gbp`, `consumer_storage.outbound.eur`, and `consumer_storage.outbound.gbp` on enum `EventsV2CoreAccountIncludingConfigurationMoneyManagerCapabilityStatusUpdatedEvent.updated_capability`
* Add support for event notifications `V2CoreAccountMergeCreatedEvent`, `V2CoreAccountMergeFailedEvent`, `V2CoreAccountMergePendingEvent`, `V2CoreAccountMergeRevertedEvent`, `V2CoreAccountMergeSucceededEvent`, and `V2CoreAccountMergeUpdatedEvent` with related object `v2.core.AccountMerge`
* Add support for event notifications `V2CoreVaultOutboundRouteCreatedEvent`, `V2CoreVaultOutboundRouteDeletedEvent`, and `V2CoreVaultOutboundRouteUpdatedEvent` with related object `v2.core.vault.OutboundRoute`
* Add support for error codes `tokenization_in_progress` and `unsupported_card_reference` on `CannotProceedError`

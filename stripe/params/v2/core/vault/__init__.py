# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from importlib import import_module
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe.params.v2.core.vault._gb_bank_account_archive_params import (
        GbBankAccountArchiveParams as GbBankAccountArchiveParams,
    )
    from stripe.params.v2.core.vault._gb_bank_account_create_params import (
        GbBankAccountCreateParams as GbBankAccountCreateParams,
        GbBankAccountCreateParamsConfirmationOfPayee as GbBankAccountCreateParamsConfirmationOfPayee,
    )
    from stripe.params.v2.core.vault._gb_bank_account_list_params import (
        GbBankAccountListParams as GbBankAccountListParams,
    )
    from stripe.params.v2.core.vault._gb_bank_account_retrieve_params import (
        GbBankAccountRetrieveParams as GbBankAccountRetrieveParams,
    )
    from stripe.params.v2.core.vault._gb_bank_account_unarchive_params import (
        GbBankAccountUnarchiveParams as GbBankAccountUnarchiveParams,
    )
    from stripe.params.v2.core.vault._network_token_create_from_credential_params import (
        NetworkTokenCreateFromCredentialParams as NetworkTokenCreateFromCredentialParams,
        NetworkTokenCreateFromCredentialParamsCard as NetworkTokenCreateFromCredentialParamsCard,
    )
    from stripe.params.v2.core.vault._network_token_create_params import (
        NetworkTokenCreateParams as NetworkTokenCreateParams,
        NetworkTokenCreateParamsCard as NetworkTokenCreateParamsCard,
        NetworkTokenCreateParamsCardOwnerDetails as NetworkTokenCreateParamsCardOwnerDetails,
    )
    from stripe.params.v2.core.vault._network_token_generate_cryptogram_params import (
        NetworkTokenGenerateCryptogramParams as NetworkTokenGenerateCryptogramParams,
    )
    from stripe.params.v2.core.vault._network_token_retrieve_params import (
        NetworkTokenRetrieveParams as NetworkTokenRetrieveParams,
    )
    from stripe.params.v2.core.vault._outbound_route_create_params import (
        OutboundRouteCreateParams as OutboundRouteCreateParams,
        OutboundRouteCreateParamsOperation as OutboundRouteCreateParamsOperation,
        OutboundRouteCreateParamsRequestHandling as OutboundRouteCreateParamsRequestHandling,
        OutboundRouteCreateParamsRequestHandlingInjections as OutboundRouteCreateParamsRequestHandlingInjections,
        OutboundRouteCreateParamsRequestHandlingInjectionsCard as OutboundRouteCreateParamsRequestHandlingInjectionsCard,
        OutboundRouteCreateParamsRequestHandlingInjectionsCardCvc as OutboundRouteCreateParamsRequestHandlingInjectionsCardCvc,
        OutboundRouteCreateParamsRequestHandlingInjectionsCardExpiryMonth as OutboundRouteCreateParamsRequestHandlingInjectionsCardExpiryMonth,
        OutboundRouteCreateParamsRequestHandlingInjectionsCardExpiryYear as OutboundRouteCreateParamsRequestHandlingInjectionsCardExpiryYear,
        OutboundRouteCreateParamsRequestHandlingInjectionsCardNumber as OutboundRouteCreateParamsRequestHandlingInjectionsCardNumber,
        OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkToken as OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkToken,
        OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogram as OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogram,
        OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramDynamicCvc as OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramDynamicCvc,
        OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramTokenCryptogram as OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramTokenCryptogram,
        OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenElectronicCommerceIndicator as OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenElectronicCommerceIndicator,
        OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryMonth as OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryMonth,
        OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryYear as OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryYear,
        OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenNumber as OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenNumber,
        OutboundRouteCreateParamsRequestHandlingInjectionsCvc as OutboundRouteCreateParamsRequestHandlingInjectionsCvc,
        OutboundRouteCreateParamsRequestHandlingInjectionsCvcValue as OutboundRouteCreateParamsRequestHandlingInjectionsCvcValue,
        OutboundRouteCreateParamsRequestHandlingInjectionsNetworkToken as OutboundRouteCreateParamsRequestHandlingInjectionsNetworkToken,
        OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenCryptogram as OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenCryptogram,
        OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenCryptogramDynamicCvc as OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenCryptogramDynamicCvc,
        OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenCryptogramTokenCryptogram as OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenCryptogramTokenCryptogram,
        OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenElectronicCommerceIndicator as OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenElectronicCommerceIndicator,
        OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenExpiryMonth as OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenExpiryMonth,
        OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenExpiryYear as OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenExpiryYear,
        OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenNumber as OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenNumber,
        OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecure as OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecure,
        OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureAuthenticationResponse as OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureAuthenticationResponse,
        OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureCryptogram as OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureCryptogram,
        OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureCryptogramAlgorithm as OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureCryptogramAlgorithm,
        OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureDirectoryResponse as OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureDirectoryResponse,
        OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureDsTransactionId as OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureDsTransactionId,
        OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureElectronicCommerceIndicator as OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureElectronicCommerceIndicator,
        OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureProtocolVersion as OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureProtocolVersion,
        OutboundRouteCreateParamsRequestHandlingInjectionsUsBankAccount as OutboundRouteCreateParamsRequestHandlingInjectionsUsBankAccount,
        OutboundRouteCreateParamsRequestHandlingInjectionsUsBankAccountAccountNumber as OutboundRouteCreateParamsRequestHandlingInjectionsUsBankAccountAccountNumber,
        OutboundRouteCreateParamsRequestHandlingInjectionsUsBankAccountRoutingNumber as OutboundRouteCreateParamsRequestHandlingInjectionsUsBankAccountRoutingNumber,
        OutboundRouteCreateParamsResponseHandling as OutboundRouteCreateParamsResponseHandling,
        OutboundRouteCreateParamsResponseHandlingRedaction as OutboundRouteCreateParamsResponseHandlingRedaction,
    )
    from stripe.params.v2.core.vault._outbound_route_delete_params import (
        OutboundRouteDeleteParams as OutboundRouteDeleteParams,
    )
    from stripe.params.v2.core.vault._outbound_route_list_params import (
        OutboundRouteListParams as OutboundRouteListParams,
    )
    from stripe.params.v2.core.vault._outbound_route_retrieve_params import (
        OutboundRouteRetrieveParams as OutboundRouteRetrieveParams,
    )
    from stripe.params.v2.core.vault._outbound_route_update_params import (
        OutboundRouteUpdateParams as OutboundRouteUpdateParams,
        OutboundRouteUpdateParamsOperation as OutboundRouteUpdateParamsOperation,
        OutboundRouteUpdateParamsRequestHandling as OutboundRouteUpdateParamsRequestHandling,
        OutboundRouteUpdateParamsRequestHandlingInjections as OutboundRouteUpdateParamsRequestHandlingInjections,
        OutboundRouteUpdateParamsRequestHandlingInjectionsCard as OutboundRouteUpdateParamsRequestHandlingInjectionsCard,
        OutboundRouteUpdateParamsRequestHandlingInjectionsCardCvc as OutboundRouteUpdateParamsRequestHandlingInjectionsCardCvc,
        OutboundRouteUpdateParamsRequestHandlingInjectionsCardExpiryMonth as OutboundRouteUpdateParamsRequestHandlingInjectionsCardExpiryMonth,
        OutboundRouteUpdateParamsRequestHandlingInjectionsCardExpiryYear as OutboundRouteUpdateParamsRequestHandlingInjectionsCardExpiryYear,
        OutboundRouteUpdateParamsRequestHandlingInjectionsCardNumber as OutboundRouteUpdateParamsRequestHandlingInjectionsCardNumber,
        OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkToken as OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkToken,
        OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogram as OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogram,
        OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramDynamicCvc as OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramDynamicCvc,
        OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramTokenCryptogram as OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramTokenCryptogram,
        OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenElectronicCommerceIndicator as OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenElectronicCommerceIndicator,
        OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryMonth as OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryMonth,
        OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryYear as OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryYear,
        OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenNumber as OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenNumber,
        OutboundRouteUpdateParamsRequestHandlingInjectionsCvc as OutboundRouteUpdateParamsRequestHandlingInjectionsCvc,
        OutboundRouteUpdateParamsRequestHandlingInjectionsCvcValue as OutboundRouteUpdateParamsRequestHandlingInjectionsCvcValue,
        OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkToken as OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkToken,
        OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenCryptogram as OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenCryptogram,
        OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenCryptogramDynamicCvc as OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenCryptogramDynamicCvc,
        OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenCryptogramTokenCryptogram as OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenCryptogramTokenCryptogram,
        OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenElectronicCommerceIndicator as OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenElectronicCommerceIndicator,
        OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenExpiryMonth as OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenExpiryMonth,
        OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenExpiryYear as OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenExpiryYear,
        OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenNumber as OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenNumber,
        OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecure as OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecure,
        OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureAuthenticationResponse as OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureAuthenticationResponse,
        OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureCryptogram as OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureCryptogram,
        OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureCryptogramAlgorithm as OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureCryptogramAlgorithm,
        OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureDirectoryResponse as OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureDirectoryResponse,
        OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureDsTransactionId as OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureDsTransactionId,
        OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureElectronicCommerceIndicator as OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureElectronicCommerceIndicator,
        OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureProtocolVersion as OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureProtocolVersion,
        OutboundRouteUpdateParamsRequestHandlingInjectionsUsBankAccount as OutboundRouteUpdateParamsRequestHandlingInjectionsUsBankAccount,
        OutboundRouteUpdateParamsRequestHandlingInjectionsUsBankAccountAccountNumber as OutboundRouteUpdateParamsRequestHandlingInjectionsUsBankAccountAccountNumber,
        OutboundRouteUpdateParamsRequestHandlingInjectionsUsBankAccountRoutingNumber as OutboundRouteUpdateParamsRequestHandlingInjectionsUsBankAccountRoutingNumber,
        OutboundRouteUpdateParamsResponseHandling as OutboundRouteUpdateParamsResponseHandling,
        OutboundRouteUpdateParamsResponseHandlingRedaction as OutboundRouteUpdateParamsResponseHandlingRedaction,
    )
    from stripe.params.v2.core.vault._us_bank_account_archive_params import (
        UsBankAccountArchiveParams as UsBankAccountArchiveParams,
    )
    from stripe.params.v2.core.vault._us_bank_account_confirm_microdeposits_params import (
        UsBankAccountConfirmMicrodepositsParams as UsBankAccountConfirmMicrodepositsParams,
    )
    from stripe.params.v2.core.vault._us_bank_account_create_params import (
        UsBankAccountCreateParams as UsBankAccountCreateParams,
    )
    from stripe.params.v2.core.vault._us_bank_account_list_params import (
        UsBankAccountListParams as UsBankAccountListParams,
    )
    from stripe.params.v2.core.vault._us_bank_account_retrieve_params import (
        UsBankAccountRetrieveParams as UsBankAccountRetrieveParams,
    )
    from stripe.params.v2.core.vault._us_bank_account_send_microdeposits_params import (
        UsBankAccountSendMicrodepositsParams as UsBankAccountSendMicrodepositsParams,
    )
    from stripe.params.v2.core.vault._us_bank_account_unarchive_params import (
        UsBankAccountUnarchiveParams as UsBankAccountUnarchiveParams,
    )
    from stripe.params.v2.core.vault._us_bank_account_update_params import (
        UsBankAccountUpdateParams as UsBankAccountUpdateParams,
    )

# name -> (import_target, is_submodule)
_import_map = {
    "GbBankAccountArchiveParams": (
        "stripe.params.v2.core.vault._gb_bank_account_archive_params",
        False,
    ),
    "GbBankAccountCreateParams": (
        "stripe.params.v2.core.vault._gb_bank_account_create_params",
        False,
    ),
    "GbBankAccountCreateParamsConfirmationOfPayee": (
        "stripe.params.v2.core.vault._gb_bank_account_create_params",
        False,
    ),
    "GbBankAccountListParams": (
        "stripe.params.v2.core.vault._gb_bank_account_list_params",
        False,
    ),
    "GbBankAccountRetrieveParams": (
        "stripe.params.v2.core.vault._gb_bank_account_retrieve_params",
        False,
    ),
    "GbBankAccountUnarchiveParams": (
        "stripe.params.v2.core.vault._gb_bank_account_unarchive_params",
        False,
    ),
    "NetworkTokenCreateFromCredentialParams": (
        "stripe.params.v2.core.vault._network_token_create_from_credential_params",
        False,
    ),
    "NetworkTokenCreateFromCredentialParamsCard": (
        "stripe.params.v2.core.vault._network_token_create_from_credential_params",
        False,
    ),
    "NetworkTokenCreateParams": (
        "stripe.params.v2.core.vault._network_token_create_params",
        False,
    ),
    "NetworkTokenCreateParamsCard": (
        "stripe.params.v2.core.vault._network_token_create_params",
        False,
    ),
    "NetworkTokenCreateParamsCardOwnerDetails": (
        "stripe.params.v2.core.vault._network_token_create_params",
        False,
    ),
    "NetworkTokenGenerateCryptogramParams": (
        "stripe.params.v2.core.vault._network_token_generate_cryptogram_params",
        False,
    ),
    "NetworkTokenRetrieveParams": (
        "stripe.params.v2.core.vault._network_token_retrieve_params",
        False,
    ),
    "OutboundRouteCreateParams": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsOperation": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandling": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjections": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsCard": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsCardCvc": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsCardExpiryMonth": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsCardExpiryYear": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsCardNumber": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkToken": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogram": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramDynamicCvc": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramTokenCryptogram": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenElectronicCommerceIndicator": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryMonth": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryYear": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenNumber": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsCvc": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsCvcValue": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsNetworkToken": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenCryptogram": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenCryptogramDynamicCvc": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenCryptogramTokenCryptogram": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenElectronicCommerceIndicator": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenExpiryMonth": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenExpiryYear": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsNetworkTokenNumber": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecure": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureAuthenticationResponse": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureCryptogram": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureCryptogramAlgorithm": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureDirectoryResponse": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureDsTransactionId": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureElectronicCommerceIndicator": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsThreeDSecureProtocolVersion": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsUsBankAccount": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsUsBankAccountAccountNumber": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsRequestHandlingInjectionsUsBankAccountRoutingNumber": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsResponseHandling": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteCreateParamsResponseHandlingRedaction": (
        "stripe.params.v2.core.vault._outbound_route_create_params",
        False,
    ),
    "OutboundRouteDeleteParams": (
        "stripe.params.v2.core.vault._outbound_route_delete_params",
        False,
    ),
    "OutboundRouteListParams": (
        "stripe.params.v2.core.vault._outbound_route_list_params",
        False,
    ),
    "OutboundRouteRetrieveParams": (
        "stripe.params.v2.core.vault._outbound_route_retrieve_params",
        False,
    ),
    "OutboundRouteUpdateParams": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsOperation": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandling": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjections": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsCard": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsCardCvc": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsCardExpiryMonth": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsCardExpiryYear": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsCardNumber": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkToken": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogram": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramDynamicCvc": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenCryptogramTokenCryptogram": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenElectronicCommerceIndicator": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryMonth": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenExpiryYear": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsCardStripeManagedNetworkTokenNumber": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsCvc": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsCvcValue": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkToken": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenCryptogram": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenCryptogramDynamicCvc": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenCryptogramTokenCryptogram": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenElectronicCommerceIndicator": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenExpiryMonth": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenExpiryYear": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsNetworkTokenNumber": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecure": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureAuthenticationResponse": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureCryptogram": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureCryptogramAlgorithm": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureDirectoryResponse": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureDsTransactionId": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureElectronicCommerceIndicator": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsThreeDSecureProtocolVersion": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsUsBankAccount": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsUsBankAccountAccountNumber": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsRequestHandlingInjectionsUsBankAccountRoutingNumber": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsResponseHandling": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "OutboundRouteUpdateParamsResponseHandlingRedaction": (
        "stripe.params.v2.core.vault._outbound_route_update_params",
        False,
    ),
    "UsBankAccountArchiveParams": (
        "stripe.params.v2.core.vault._us_bank_account_archive_params",
        False,
    ),
    "UsBankAccountConfirmMicrodepositsParams": (
        "stripe.params.v2.core.vault._us_bank_account_confirm_microdeposits_params",
        False,
    ),
    "UsBankAccountCreateParams": (
        "stripe.params.v2.core.vault._us_bank_account_create_params",
        False,
    ),
    "UsBankAccountListParams": (
        "stripe.params.v2.core.vault._us_bank_account_list_params",
        False,
    ),
    "UsBankAccountRetrieveParams": (
        "stripe.params.v2.core.vault._us_bank_account_retrieve_params",
        False,
    ),
    "UsBankAccountSendMicrodepositsParams": (
        "stripe.params.v2.core.vault._us_bank_account_send_microdeposits_params",
        False,
    ),
    "UsBankAccountUnarchiveParams": (
        "stripe.params.v2.core.vault._us_bank_account_unarchive_params",
        False,
    ),
    "UsBankAccountUpdateParams": (
        "stripe.params.v2.core.vault._us_bank_account_update_params",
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

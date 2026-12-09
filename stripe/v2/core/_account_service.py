# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._encode import _coerce_v2_params
from stripe._stripe_service import StripeService
from stripe._util import sanitize_id
from typing import Optional, cast
from importlib import import_module
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._request_options import RequestOptions
    from stripe.params.v2.core._account_close_params import AccountCloseParams
    from stripe.params.v2.core._account_create_params import (
        AccountCreateParams,
    )
    from stripe.params.v2.core._account_list_params import AccountListParams
    from stripe.params.v2.core._account_reject_params import (
        AccountRejectParams,
    )
    from stripe.params.v2.core._account_retrieve_params import (
        AccountRetrieveParams,
    )
    from stripe.params.v2.core._account_unreject_params import (
        AccountUnrejectParams,
    )
    from stripe.params.v2.core._account_update_params import (
        AccountUpdateParams,
    )
    from stripe.params.v2.core._account_update_tax_information_requirements_params import (
        AccountUpdateTaxInformationRequirementsParams,
    )
    from stripe.v2._list_object import ListObject
    from stripe.v2.core._account import Account
    from stripe.v2.core._account_tax_information_requirements_update_result import (
        AccountTaxInformationRequirementsUpdateResult,
    )
    from stripe.v2.core.accounts._merge_service import MergeService
    from stripe.v2.core.accounts._person_service import PersonService
    from stripe.v2.core.accounts._person_token_service import (
        PersonTokenService,
    )

_subservices = {
    "merges": ["stripe.v2.core.accounts._merge_service", "MergeService"],
    "persons": ["stripe.v2.core.accounts._person_service", "PersonService"],
    "person_tokens": [
        "stripe.v2.core.accounts._person_token_service",
        "PersonTokenService",
    ],
}


class AccountService(StripeService):
    merges: "MergeService"
    persons: "PersonService"
    person_tokens: "PersonTokenService"

    def __init__(self, requestor):
        super().__init__(requestor)

    def __getattr__(self, name):
        try:
            import_from, service = _subservices[name]
            service_class = getattr(
                import_module(import_from),
                service,
            )
            setattr(
                self,
                name,
                service_class(self._requestor),
            )
            return getattr(self, name)
        except KeyError:
            raise AttributeError()

    def list(
        self,
        params: Optional["AccountListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[Account]":
        """
        Returns a list of Accounts.
        """
        return cast(
            "ListObject[Account]",
            self._request(
                "get",
                "/v2/core/accounts",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def list_async(
        self,
        params: Optional["AccountListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[Account]":
        """
        Returns a list of Accounts.
        """
        return cast(
            "ListObject[Account]",
            await self._request_async(
                "get",
                "/v2/core/accounts",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def create(
        self,
        params: Optional["AccountCreateParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Account":
        """
        Create an Account that represents a company, individual, or other entity that your business interacts with. Accounts contain identifying information about the entity, and configurations that store the features an account has access to. An account can be configured as any or all of the following configurations: Customer, Merchant and/or Recipient.
        """
        return cast(
            "Account",
            self._request(
                "post",
                "/v2/core/accounts",
                base_address="api",
                params=_coerce_v2_params(
                    params,
                    {
                        "identity": {
                            "individual": {
                                "relationship": {
                                    "percent_ownership": "decimal_string",
                                },
                            },
                        },
                    },
                ),
                options=options,
            ),
        )

    async def create_async(
        self,
        params: Optional["AccountCreateParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Account":
        """
        Create an Account that represents a company, individual, or other entity that your business interacts with. Accounts contain identifying information about the entity, and configurations that store the features an account has access to. An account can be configured as any or all of the following configurations: Customer, Merchant and/or Recipient.
        """
        return cast(
            "Account",
            await self._request_async(
                "post",
                "/v2/core/accounts",
                base_address="api",
                params=_coerce_v2_params(
                    params,
                    {
                        "identity": {
                            "individual": {
                                "relationship": {
                                    "percent_ownership": "decimal_string",
                                },
                            },
                        },
                    },
                ),
                options=options,
            ),
        )

    def retrieve(
        self,
        id: str,
        /,
        params: Optional["AccountRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Account":
        """
        Retrieves the details of an Account.
        """
        return cast(
            "Account",
            self._request(
                "get",
                "/v2/core/accounts/{id}".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def retrieve_async(
        self,
        id: str,
        /,
        params: Optional["AccountRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Account":
        """
        Retrieves the details of an Account.
        """
        return cast(
            "Account",
            await self._request_async(
                "get",
                "/v2/core/accounts/{id}".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def update(
        self,
        id: str,
        /,
        params: Optional["AccountUpdateParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Account":
        """
        Updates the details of an Account.
        """
        return cast(
            "Account",
            self._request(
                "post",
                "/v2/core/accounts/{id}".format(id=sanitize_id(id)),
                base_address="api",
                params=_coerce_v2_params(
                    params,
                    {
                        "identity": {
                            "individual": {
                                "relationship": {
                                    "percent_ownership": "decimal_string",
                                },
                            },
                        },
                    },
                ),
                options=options,
            ),
        )

    async def update_async(
        self,
        id: str,
        /,
        params: Optional["AccountUpdateParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Account":
        """
        Updates the details of an Account.
        """
        return cast(
            "Account",
            await self._request_async(
                "post",
                "/v2/core/accounts/{id}".format(id=sanitize_id(id)),
                base_address="api",
                params=_coerce_v2_params(
                    params,
                    {
                        "identity": {
                            "individual": {
                                "relationship": {
                                    "percent_ownership": "decimal_string",
                                },
                            },
                        },
                    },
                ),
                options=options,
            ),
        )

    def close(
        self,
        id: str,
        /,
        params: Optional["AccountCloseParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Account":
        """
        Removes access to the Account and its associated resources. Closed Accounts can no longer be operated on, but limited information can still be retrieved through the API in order to be able to track their history.
        """
        return cast(
            "Account",
            self._request(
                "post",
                "/v2/core/accounts/{id}/close".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def close_async(
        self,
        id: str,
        /,
        params: Optional["AccountCloseParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Account":
        """
        Removes access to the Account and its associated resources. Closed Accounts can no longer be operated on, but limited information can still be retrieved through the API in order to be able to track their history.
        """
        return cast(
            "Account",
            await self._request_async(
                "post",
                "/v2/core/accounts/{id}/close".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def reject(
        self,
        id: str,
        /,
        params: "AccountRejectParams",
        options: Optional["RequestOptions"] = None,
    ) -> "Account":
        """
        Rejects an Account and prevents it from operating across its configurations.
        """
        return cast(
            "Account",
            self._request(
                "post",
                "/v2/core/accounts/{id}/reject".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def reject_async(
        self,
        id: str,
        /,
        params: "AccountRejectParams",
        options: Optional["RequestOptions"] = None,
    ) -> "Account":
        """
        Rejects an Account and prevents it from operating across its configurations.
        """
        return cast(
            "Account",
            await self._request_async(
                "post",
                "/v2/core/accounts/{id}/reject".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def unreject(
        self,
        id: str,
        /,
        params: Optional["AccountUnrejectParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Account":
        """
        Reverses a platform rejection on an Account. Restrictions applied by Stripe or other risk controls remain in place.
        """
        return cast(
            "Account",
            self._request(
                "post",
                "/v2/core/accounts/{id}/unreject".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def unreject_async(
        self,
        id: str,
        /,
        params: Optional["AccountUnrejectParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Account":
        """
        Reverses a platform rejection on an Account. Restrictions applied by Stripe or other risk controls remain in place.
        """
        return cast(
            "Account",
            await self._request_async(
                "post",
                "/v2/core/accounts/{id}/unreject".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def update_tax_information_requirements(
        self,
        id: str,
        /,
        params: Optional[
            "AccountUpdateTaxInformationRequirementsParams"
        ] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "AccountTaxInformationRequirementsUpdateResult":
        """
        Updates W-8/W-9 collection enrollment for an Account with a recipient configuration.
        Requesting collection is not supported for Accounts with a merchant configuration.
        """
        return cast(
            "AccountTaxInformationRequirementsUpdateResult",
            self._request(
                "post",
                "/v2/core/accounts/{id}/update_tax_information_requirements".format(
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def update_tax_information_requirements_async(
        self,
        id: str,
        /,
        params: Optional[
            "AccountUpdateTaxInformationRequirementsParams"
        ] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "AccountTaxInformationRequirementsUpdateResult":
        """
        Updates W-8/W-9 collection enrollment for an Account with a recipient configuration.
        Requesting collection is not supported for Accounts with a merchant configuration.
        """
        return cast(
            "AccountTaxInformationRequirementsUpdateResult",
            await self._request_async(
                "post",
                "/v2/core/accounts/{id}/update_tax_information_requirements".format(
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

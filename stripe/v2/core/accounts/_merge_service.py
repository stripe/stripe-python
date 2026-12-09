# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_service import StripeService
from stripe._util import sanitize_id
from typing import Optional, cast
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._request_options import RequestOptions
    from stripe.params.v2.core.accounts._merge_create_params import (
        MergeCreateParams,
    )
    from stripe.params.v2.core.accounts._merge_retrieve_params import (
        MergeRetrieveParams,
    )
    from stripe.v2.core._account_merge import AccountMerge


class MergeService(StripeService):
    def create(
        self,
        account_id: str,
        /,
        params: "MergeCreateParams",
        options: Optional["RequestOptions"] = None,
    ) -> "AccountMerge":
        """
        Submits a request to merge a source resource onto a target Account. The merge runs asynchronously.
        To resubmit a failed merge, call this endpoint again with the same source and target.
        Returns the Account Merge object, not the merged Account. The response includes any merge errors
        Stripe found during submission. If the merge is `pending`, later validation can add errors to the object.
        """
        return cast(
            "AccountMerge",
            self._request(
                "post",
                "/v2/core/accounts/{account_id}/merges".format(
                    account_id=sanitize_id(account_id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def create_async(
        self,
        account_id: str,
        /,
        params: "MergeCreateParams",
        options: Optional["RequestOptions"] = None,
    ) -> "AccountMerge":
        """
        Submits a request to merge a source resource onto a target Account. The merge runs asynchronously.
        To resubmit a failed merge, call this endpoint again with the same source and target.
        Returns the Account Merge object, not the merged Account. The response includes any merge errors
        Stripe found during submission. If the merge is `pending`, later validation can add errors to the object.
        """
        return cast(
            "AccountMerge",
            await self._request_async(
                "post",
                "/v2/core/accounts/{account_id}/merges".format(
                    account_id=sanitize_id(account_id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def retrieve(
        self,
        account_id: str,
        id: str,
        /,
        params: Optional["MergeRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "AccountMerge":
        """
        Retrieves an Account Merge associated with an Account.
        Returns the Account Merge object with its current status and any recorded errors.
        Retrieving the merge doesn't recompute its errors.
        """
        return cast(
            "AccountMerge",
            self._request(
                "get",
                "/v2/core/accounts/{account_id}/merges/{id}".format(
                    account_id=sanitize_id(account_id),
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def retrieve_async(
        self,
        account_id: str,
        id: str,
        /,
        params: Optional["MergeRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "AccountMerge":
        """
        Retrieves an Account Merge associated with an Account.
        Returns the Account Merge object with its current status and any recorded errors.
        Retrieving the merge doesn't recompute its errors.
        """
        return cast(
            "AccountMerge",
            await self._request_async(
                "get",
                "/v2/core/accounts/{account_id}/merges/{id}".format(
                    account_id=sanitize_id(account_id),
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

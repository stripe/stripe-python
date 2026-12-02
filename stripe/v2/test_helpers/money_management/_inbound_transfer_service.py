# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_service import StripeService
from stripe._util import sanitize_id
from typing import Optional, cast
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._request_options import RequestOptions
    from stripe.params.v2.test_helpers.money_management._inbound_transfer_fail_params import (
        InboundTransferFailParams,
    )
    from stripe.params.v2.test_helpers.money_management._inbound_transfer_succeed_params import (
        InboundTransferSucceedParams,
    )
    from stripe.v2.money_management._inbound_transfer import InboundTransfer


class InboundTransferService(StripeService):
    def fail(
        self,
        id: str,
        /,
        params: Optional["InboundTransferFailParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "InboundTransfer":
        """
        Fails an InboundTransfer for testing purposes in a Sandbox environment.
        """
        return cast(
            "InboundTransfer",
            self._request(
                "post",
                "/v2/test_helpers/money_management/inbound_transfers/{id}/fail".format(
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def fail_async(
        self,
        id: str,
        /,
        params: Optional["InboundTransferFailParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "InboundTransfer":
        """
        Fails an InboundTransfer for testing purposes in a Sandbox environment.
        """
        return cast(
            "InboundTransfer",
            await self._request_async(
                "post",
                "/v2/test_helpers/money_management/inbound_transfers/{id}/fail".format(
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def succeed(
        self,
        id: str,
        /,
        params: Optional["InboundTransferSucceedParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "InboundTransfer":
        """
        Succeeds an InboundTransfer for testing purposes in a Sandbox environment.
        """
        return cast(
            "InboundTransfer",
            self._request(
                "post",
                "/v2/test_helpers/money_management/inbound_transfers/{id}/succeed".format(
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def succeed_async(
        self,
        id: str,
        /,
        params: Optional["InboundTransferSucceedParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "InboundTransfer":
        """
        Succeeds an InboundTransfer for testing purposes in a Sandbox environment.
        """
        return cast(
            "InboundTransfer",
            await self._request_async(
                "post",
                "/v2/test_helpers/money_management/inbound_transfers/{id}/succeed".format(
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

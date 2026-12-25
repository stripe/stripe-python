# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_service import StripeService
from stripe._util import sanitize_id
from typing import Optional, cast
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._line_item import LineItem
    from stripe._list_object import ListObject
    from stripe._request_options import RequestOptions
    from stripe.params.checkout._session_line_item_list_params import (
        SessionLineItemListParams,
    )


class SessionLineItemService(StripeService):
    def list(
        self,
        session: str,
        /,
        params: Optional["SessionLineItemListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[LineItem]":
        """
        When retrieving a Checkout Session, expanding line_items includes only the first 10 items. Check has_more and use this endpoint to retrieve the remaining items with pagination.
        """
        return cast(
            "ListObject[LineItem]",
            self._request(
                "get",
                "/v1/checkout/sessions/{session}/line_items".format(
                    session=sanitize_id(session),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def list_async(
        self,
        session: str,
        /,
        params: Optional["SessionLineItemListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[LineItem]":
        """
        When retrieving a Checkout Session, expanding line_items includes only the first 10 items. Check has_more and use this endpoint to retrieve the remaining items with pagination.
        """
        return cast(
            "ListObject[LineItem]",
            await self._request_async(
                "get",
                "/v1/checkout/sessions/{session}/line_items".format(
                    session=sanitize_id(session),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

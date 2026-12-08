# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_service import StripeService
from stripe._util import sanitize_id
from typing import Optional, cast
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._request_options import RequestOptions
    from stripe.params.v2.core.vault._outbound_route_create_params import (
        OutboundRouteCreateParams,
    )
    from stripe.params.v2.core.vault._outbound_route_delete_params import (
        OutboundRouteDeleteParams,
    )
    from stripe.params.v2.core.vault._outbound_route_list_params import (
        OutboundRouteListParams,
    )
    from stripe.params.v2.core.vault._outbound_route_retrieve_params import (
        OutboundRouteRetrieveParams,
    )
    from stripe.params.v2.core.vault._outbound_route_update_params import (
        OutboundRouteUpdateParams,
    )
    from stripe.v2._deleted_object import DeletedObject
    from stripe.v2._list_object import ListObject
    from stripe.v2.core.vault._outbound_route import OutboundRoute


class OutboundRouteService(StripeService):
    def list(
        self,
        params: Optional["OutboundRouteListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[OutboundRoute]":
        """
        Lists a page of the account's outbound routes.
        """
        return cast(
            "ListObject[OutboundRoute]",
            self._request(
                "get",
                "/v2/core/vault/outbound_routes",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def list_async(
        self,
        params: Optional["OutboundRouteListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[OutboundRoute]":
        """
        Lists a page of the account's outbound routes.
        """
        return cast(
            "ListObject[OutboundRoute]",
            await self._request_async(
                "get",
                "/v2/core/vault/outbound_routes",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def create(
        self,
        params: "OutboundRouteCreateParams",
        options: Optional["RequestOptions"] = None,
    ) -> "OutboundRoute":
        """
        Creates an outbound route.
        """
        return cast(
            "OutboundRoute",
            self._request(
                "post",
                "/v2/core/vault/outbound_routes",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def create_async(
        self,
        params: "OutboundRouteCreateParams",
        options: Optional["RequestOptions"] = None,
    ) -> "OutboundRoute":
        """
        Creates an outbound route.
        """
        return cast(
            "OutboundRoute",
            await self._request_async(
                "post",
                "/v2/core/vault/outbound_routes",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def delete(
        self,
        id: str,
        /,
        params: Optional["OutboundRouteDeleteParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeletedObject":
        """
        Deletes an outbound route.
        """
        return cast(
            "DeletedObject",
            self._request(
                "delete",
                "/v2/core/vault/outbound_routes/{id}".format(
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def delete_async(
        self,
        id: str,
        /,
        params: Optional["OutboundRouteDeleteParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeletedObject":
        """
        Deletes an outbound route.
        """
        return cast(
            "DeletedObject",
            await self._request_async(
                "delete",
                "/v2/core/vault/outbound_routes/{id}".format(
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def retrieve(
        self,
        id: str,
        /,
        params: Optional["OutboundRouteRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "OutboundRoute":
        """
        Retrieves an outbound route by its resource ID.
        """
        return cast(
            "OutboundRoute",
            self._request(
                "get",
                "/v2/core/vault/outbound_routes/{id}".format(
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def retrieve_async(
        self,
        id: str,
        /,
        params: Optional["OutboundRouteRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "OutboundRoute":
        """
        Retrieves an outbound route by its resource ID.
        """
        return cast(
            "OutboundRoute",
            await self._request_async(
                "get",
                "/v2/core/vault/outbound_routes/{id}".format(
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def update(
        self,
        id: str,
        /,
        params: Optional["OutboundRouteUpdateParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "OutboundRoute":
        """
        Updates an outbound route. Omitted fields remain unchanged.
        """
        return cast(
            "OutboundRoute",
            self._request(
                "post",
                "/v2/core/vault/outbound_routes/{id}".format(
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def update_async(
        self,
        id: str,
        /,
        params: Optional["OutboundRouteUpdateParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "OutboundRoute":
        """
        Updates an outbound route. Omitted fields remain unchanged.
        """
        return cast(
            "OutboundRoute",
            await self._request_async(
                "post",
                "/v2/core/vault/outbound_routes/{id}".format(
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

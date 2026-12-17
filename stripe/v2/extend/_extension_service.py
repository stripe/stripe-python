# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_service import StripeService
from stripe._util import sanitize_id
from typing import Optional, cast
from importlib import import_module
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._request_options import RequestOptions
    from stripe.params.v2.extend._extension_list_params import (
        ExtensionListParams,
    )
    from stripe.params.v2.extend._extension_retrieve_params import (
        ExtensionRetrieveParams,
    )
    from stripe.v2._list_object import ListObject
    from stripe.v2.extend._extension import Extension
    from stripe.v2.extend.extensions._version_service import VersionService

_subservices = {
    "versions": [
        "stripe.v2.extend.extensions._version_service",
        "VersionService",
    ],
}


class ExtensionService(StripeService):
    versions: "VersionService"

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
        params: Optional["ExtensionListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[Extension]":
        """
        List Extensions visible to the target account. Optionally filter by interface.
        """
        return cast(
            "ListObject[Extension]",
            self._request(
                "get",
                "/v2/extend/extensions",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def list_async(
        self,
        params: Optional["ExtensionListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[Extension]":
        """
        List Extensions visible to the target account. Optionally filter by interface.
        """
        return cast(
            "ListObject[Extension]",
            await self._request_async(
                "get",
                "/v2/extend/extensions",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def retrieve(
        self,
        extension_id: str,
        /,
        params: Optional["ExtensionRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Extension":
        """
        Retrieve the current details of an Extension visible to the target account.
        """
        return cast(
            "Extension",
            self._request(
                "get",
                "/v2/extend/extensions/{extension_id}".format(
                    extension_id=sanitize_id(extension_id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def retrieve_async(
        self,
        extension_id: str,
        /,
        params: Optional["ExtensionRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Extension":
        """
        Retrieve the current details of an Extension visible to the target account.
        """
        return cast(
            "Extension",
            await self._request_async(
                "get",
                "/v2/extend/extensions/{extension_id}".format(
                    extension_id=sanitize_id(extension_id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

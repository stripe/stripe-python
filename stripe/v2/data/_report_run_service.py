# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_service import StripeService
from stripe._util import sanitize_id
from typing import Optional, cast
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._request_options import RequestOptions
    from stripe.params.v2.data._report_run_create_params import (
        ReportRunCreateParams,
    )
    from stripe.params.v2.data._report_run_list_params import (
        ReportRunListParams,
    )
    from stripe.params.v2.data._report_run_retrieve_params import (
        ReportRunRetrieveParams,
    )
    from stripe.v2._list_object import ListObject
    from stripe.v2.data._report_run import ReportRun


class ReportRunService(StripeService):
    def list(
        self,
        params: Optional["ReportRunListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[ReportRun]":
        """
        Returns a list of `ReportRun` objects created through the API, most recent first. Listed
        `ReportRun` objects don't include `result` or `sql`. Retrieve a `ReportRun` to access them.
        Returns a `404` error if `report` doesn't match an existing `Report`.
        """
        return cast(
            "ListObject[ReportRun]",
            self._request(
                "get",
                "/v2/data/report_runs",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def list_async(
        self,
        params: Optional["ReportRunListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[ReportRun]":
        """
        Returns a list of `ReportRun` objects created through the API, most recent first. Listed
        `ReportRun` objects don't include `result` or `sql`. Retrieve a `ReportRun` to access them.
        Returns a `404` error if `report` doesn't match an existing `Report`.
        """
        return cast(
            "ListObject[ReportRun]",
            await self._request_async(
                "get",
                "/v2/data/report_runs",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def create(
        self,
        params: "ReportRunCreateParams",
        options: Optional["RequestOptions"] = None,
    ) -> "ReportRun":
        """
        Initiates the generation of a `ReportRun` based on the specified `Report` and
        caller-provided parameters. Returns a `ReportRun` object which can be used to track
        the progress and retrieve the results of the report.
        """
        return cast(
            "ReportRun",
            self._request(
                "post",
                "/v2/data/report_runs",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def create_async(
        self,
        params: "ReportRunCreateParams",
        options: Optional["RequestOptions"] = None,
    ) -> "ReportRun":
        """
        Initiates the generation of a `ReportRun` based on the specified `Report` and
        caller-provided parameters. Returns a `ReportRun` object which can be used to track
        the progress and retrieve the results of the report.
        """
        return cast(
            "ReportRun",
            await self._request_async(
                "post",
                "/v2/data/report_runs",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def retrieve(
        self,
        id: str,
        /,
        params: Optional["ReportRunRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ReportRun":
        """
        Fetches the current state and details of a previously created `ReportRun`. If the
        `ReportRun` has succeeded, the endpoint provides details for how to retrieve the results.
        Returns a `404` error if the `ReportRun` doesn't exist or its retention period has ended.
        """
        return cast(
            "ReportRun",
            self._request(
                "get",
                "/v2/data/report_runs/{id}".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def retrieve_async(
        self,
        id: str,
        /,
        params: Optional["ReportRunRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ReportRun":
        """
        Fetches the current state and details of a previously created `ReportRun`. If the
        `ReportRun` has succeeded, the endpoint provides details for how to retrieve the results.
        Returns a `404` error if the `ReportRun` doesn't exist or its retention period has ended.
        """
        return cast(
            "ReportRun",
            await self._request_async(
                "get",
                "/v2/data/report_runs/{id}".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

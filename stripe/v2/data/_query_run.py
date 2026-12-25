# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import StripeObject, UntypedStripeObject
from typing import Any, ClassVar, List, Optional, Union
from typing_extensions import Literal


class QueryRun(StripeObject):
    """
    The `QueryRun` resource represents an execution of ad-hoc SQL. Once created, Stripe
    processes the query. When the query has finished running, the object
    provides a reference to the results. A `QueryRun` and its results are retained for 90 days
    after the run completes. After that, Stripe deletes them and retrieving the `QueryRun`
    returns a `404` error.
    """

    OBJECT_NAME: ClassVar[Literal["v2.data.query_run"]] = "v2.data.query_run"

    class Query(StripeObject):
        sql: Optional[str]
        """
        Ad-hoc SQL to execute. The maximum length is 100,000 characters.
        """

    class Result(StripeObject):
        class File(StripeObject):
            class Column(StripeObject):
                name: str
                """
                The name of the column.
                """
                type: Union[
                    Literal[
                        "bigint",
                        "boolean",
                        "date",
                        "datetime",
                        "decimal",
                        "double",
                        "integer",
                        "timestamp",
                        "varchar",
                    ],
                    str,
                ]
                """
                The data type of the column.
                """

            class DownloadUrl(StripeObject):
                expires_at: Optional[str]
                """
                The time that the URL expires.
                """
                url: str
                """
                The URL that can be used for accessing the file.
                """

            columns: List[Column]
            """
            The schema of the result data.
            """
            content_type: Union[Literal["csv"], str]
            """
            The content type of the file.
            """
            download_url: DownloadUrl
            """
            A pre-signed URL that allows secure, time-limited access to download the file.
            """
            size: int
            """
            The total size of the file in bytes.
            """
            _inner_class_types = {
                "columns": Column,
                "download_url": DownloadUrl,
            }
            _field_encodings = {"size": "int64_string"}

        class Inline(StripeObject):
            class Column(StripeObject):
                name: str
                """
                The name of the column.
                """
                type: Union[
                    Literal[
                        "bigint",
                        "boolean",
                        "date",
                        "datetime",
                        "decimal",
                        "double",
                        "integer",
                        "timestamp",
                        "varchar",
                    ],
                    str,
                ]
                """
                The data type of the column.
                """

            class Row(StripeObject):
                data: UntypedStripeObject[Any]
                """
                The column data in this row, keyed by column name.
                """

            columns: List[Column]
            """
            The schema of the result data.
            """
            next_page_url: Optional[str]
            """
            Token for the next page of rows.
            """
            previous_page_url: Optional[str]
            """
            Token for the previous page of rows.
            """
            rows: List[Row]
            """
            The result rows, each represented as a map of column name to value.
            """
            _inner_class_types = {"columns": Column, "rows": Row}

        col_count: Optional[int]
        """
        The total number of columns in the result.
        """
        file: Optional[File]
        """
        File result with a download URL. This is the default result type.
        """
        inline: Optional[Inline]
        """
        Inline result with data returned directly. Only present when requested via
        `include[0]=result.inline`.
        """
        row_count: Optional[int]
        """
        The total number of data rows in the result, excluding any header row.
        """
        _inner_class_types = {"file": File, "inline": Inline}
        _field_encodings = {
            "col_count": "int64_string",
            "row_count": "int64_string",
        }

    class ResultOptions(StripeObject):
        compression: Optional[Union[Literal["none", "zip"], str]]
        """
        The compression applied to the generated result file. Defaults to `none`. This applies
        only to downloadable file results.
        """

    class StatusDetails(StripeObject):
        class QueryError(StripeObject):
            message: str
            """
            A human-readable description of the error.
            """
            type: str
            """
            A short identifier categorizing the type of error.
            """

        canceled_at: Optional[str]
        """
        Time at which the run was canceled. Populated when the run is in the `canceled` state.
        """
        code: Optional[
            Union[
                Literal[
                    "execution_failed",
                    "file_size_above_limit",
                    "internal_error",
                    "query_run_invalid_sql",
                    "resource_limit_exceeded",
                ],
                str,
            ]
        ]
        """
        Error code categorizing the reason the run failed.
        """
        message: Optional[str]
        """
        Error message with additional details about the failure.
        """
        query_errors: List[QueryError]
        """
        Errors found in the submitted SQL. Populated when the failure was caused by invalid SQL.
        """
        _inner_class_types = {"query_errors": QueryError}

    class StatusTransitions(StripeObject):
        canceled_at: Optional[str]
        """
        Time at which the run was canceled.
        """
        failed_at: Optional[str]
        """
        Time at which the run failed.
        """
        succeeded_at: Optional[str]
        """
        Time at which the run succeeded.
        """

    class Usage(StripeObject):
        units: int
        """
        The number of usage units the run consumed. This is a non-negative integer. It is 0 for a run that
        failed or was canceled, and for a run that did no billable work, such as one served from the query
        engine's cache or one that returned no rows. It is independent of credits, trials, and rates.
        """
        _field_encodings = {"units": "int64_string"}

    created: str
    """
    Time at which the `QueryRun` was created.
    """
    execution_seconds: Optional[int]
    """
    Execution duration, rounded to the nearest second, including engine queuing and result streaming.
    Excludes time queued before submission to the query engine and subsequent result-file preparation.
    Null while running or when execution timing is unavailable.
    """
    format: Union[Literal["csv"], str]
    """
    The file format of the result. Only applicable when the result is a file.
    """
    id: str
    """
    The unique identifier of the `QueryRun`.
    """
    livemode: bool
    """
    Whether the `QueryRun` was executed in live mode.
    """
    object: Literal["v2.data.query_run"]
    """
    String representing the object's type. Objects of the same type share the same value of the object field.
    """
    query: Query
    """
    The query that was submitted for execution.
    """
    refreshed_at: Optional[str]
    """
    Time at which the data used by this query was last refreshed.
    """
    result: Optional[Result]
    """
    The result of the `QueryRun`, populated when it has completed.
    """
    result_options: Optional[ResultOptions]
    """
    Settings applied to the generated result file.
    """
    status: Union[Literal["canceled", "failed", "running", "succeeded"], str]
    """
    The current status of the `QueryRun`.
    """
    status_details: Optional[StatusDetails]
    """
    Additional details about the current state of the `QueryRun`.
    """
    status_transitions: StatusTransitions
    """
    Timestamps of when the `QueryRun` entered each terminal status.
    """
    usage: Optional[Usage]
    """
    The usage the `QueryRun` consumed, for example `{"units": "2"}`. Populated only when you request
    `usage` with `include` on retrieve or list. Null when you omit the include, always null on create,
    and null while the run is queued or running. Also null, permanently, when usage is unavailable for
    the run, such as a run that finished before usage charging was active for your account. Units are
    independent of credits, trials, and rates.
    """
    _inner_class_types = {
        "query": Query,
        "result": Result,
        "result_options": ResultOptions,
        "status_details": StatusDetails,
        "status_transitions": StatusTransitions,
        "usage": Usage,
    }

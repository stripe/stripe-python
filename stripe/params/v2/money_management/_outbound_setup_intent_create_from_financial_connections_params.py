# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from typing_extensions import Literal, NotRequired, TypedDict


class OutboundSetupIntentCreateFromFinancialConnectionsParams(TypedDict):
    financial_connections_account: NotRequired[str]
    """
    Used to create a US Bank Account directly from a Financial Connections Account.
    """
    usage_intent: NotRequired[Literal["payment", "transfer"]]
    """
    Specify which type of outbound money movement this credential should be set up for (payment | transfer).
    If not provided, defaults to payment.
    """

# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from typing_extensions import Literal, NotRequired, TypedDict


class InboundTransferFailParams(TypedDict):
    failure_reason: NotRequired[
        "Literal['bank_account_closed', 'bank_account_not_found', 'bank_debit_could_not_be_processed', 'bank_debit_not_authorized', 'insufficient_funds']|str"
    ]
    """
    The failure reason to attach to the failed InboundTransfer.
    """

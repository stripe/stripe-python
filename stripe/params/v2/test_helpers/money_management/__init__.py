# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from importlib import import_module
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe.params.v2.test_helpers.money_management._inbound_transfer_fail_params import (
        InboundTransferFailParams as InboundTransferFailParams,
    )
    from stripe.params.v2.test_helpers.money_management._inbound_transfer_succeed_params import (
        InboundTransferSucceedParams as InboundTransferSucceedParams,
    )

# name -> (import_target, is_submodule)
_import_map = {
    "InboundTransferFailParams": (
        "stripe.params.v2.test_helpers.money_management._inbound_transfer_fail_params",
        False,
    ),
    "InboundTransferSucceedParams": (
        "stripe.params.v2.test_helpers.money_management._inbound_transfer_succeed_params",
        False,
    ),
}
if not TYPE_CHECKING:

    def __getattr__(name):
        try:
            target, is_submodule = _import_map[name]
            module = import_module(target)
            if is_submodule:
                return module

            return getattr(
                module,
                name,
            )
        except KeyError:
            raise AttributeError()

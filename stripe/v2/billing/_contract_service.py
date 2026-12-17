# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._encode import _coerce_v2_params
from stripe._stripe_service import StripeService
from stripe._util import sanitize_id
from typing import Optional, cast
from importlib import import_module
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._request_options import RequestOptions
    from stripe.params.v2.billing._contract_activate_params import (
        ContractActivateParams,
    )
    from stripe.params.v2.billing._contract_cancel_params import (
        ContractCancelParams,
    )
    from stripe.params.v2.billing._contract_create_params import (
        ContractCreateParams,
    )
    from stripe.params.v2.billing._contract_delete_params import (
        ContractDeleteParams,
    )
    from stripe.params.v2.billing._contract_list_params import (
        ContractListParams,
    )
    from stripe.params.v2.billing._contract_retrieve_params import (
        ContractRetrieveParams,
    )
    from stripe.params.v2.billing._contract_update_params import (
        ContractUpdateParams,
    )
    from stripe.v2._deleted_object import DeletedObject
    from stripe.v2._list_object import ListObject
    from stripe.v2.billing._contract import Contract
    from stripe.v2.billing.contracts._term_service import TermService

_subservices = {
    "terms": ["stripe.v2.billing.contracts._term_service", "TermService"],
}


class ContractService(StripeService):
    terms: "TermService"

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
        params: Optional["ContractListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[Contract]":
        """
        Returns a list of your contracts, with the most recently created contracts first. To get the contracts of one
        customer, pass the customer's ID in `customer`.
        By default, the response doesn't contain the terms or billing settings of the contracts. To get them, pass `terms`
        or `billing_settings` in the `include` parameter.
        """
        return cast(
            "ListObject[Contract]",
            self._request(
                "get",
                "/v2/billing/contracts",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def list_async(
        self,
        params: Optional["ContractListParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "ListObject[Contract]":
        """
        Returns a list of your contracts, with the most recently created contracts first. To get the contracts of one
        customer, pass the customer's ID in `customer`.
        By default, the response doesn't contain the terms or billing settings of the contracts. To get them, pass `terms`
        or `billing_settings` in the `include` parameter.
        """
        return cast(
            "ListObject[Contract]",
            await self._request_async(
                "get",
                "/v2/billing/contracts",
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def create(
        self,
        params: "ContractCreateParams",
        options: Optional["RequestOptions"] = None,
    ) -> "Contract":
        """
        Creates a contract in `draft` status.
        A contract records what you agreed to sell a customer: which prices they pay, how much, and for how long. You
        describe the agreement with `terms`, and each term is one part of the deal. For example, a contract can have three
        terms: a `recurring_price` term that bills 50 seats of a monthly price for one year, a `scheduled_fee` term that
        bills a one-time setup fee, and a `pricing_override` term of type `multiply` that gives the customer 20% off for
        the first three months.
        A draft contract doesn't bill the customer. You can review it, change it, or delete it. When it's ready, activate
        it to start billing.
        """
        return cast(
            "Contract",
            self._request(
                "post",
                "/v2/billing/contracts",
                base_address="api",
                params=_coerce_v2_params(
                    params,
                    {
                        "terms": {
                            "pricing_override": {
                                "multiply": {"factor": "decimal_string"},
                                "overwrite": {
                                    "tiers": {
                                        "flat_amount_decimal": "decimal_string",
                                        "unit_amount_decimal": "decimal_string",
                                        "up_to": "int64_string",
                                    },
                                    "unit_amount_decimal": "decimal_string",
                                },
                            },
                            "recurring_price": {"quantity": "decimal_string"},
                            "scheduled_fee": {
                                "bill_schedule": {
                                    "custom": {
                                        "quantity": "decimal_string",
                                        "unit_amount_decimal": "decimal_string",
                                    },
                                },
                            },
                        },
                    },
                ),
                options=options,
            ),
        )

    async def create_async(
        self,
        params: "ContractCreateParams",
        options: Optional["RequestOptions"] = None,
    ) -> "Contract":
        """
        Creates a contract in `draft` status.
        A contract records what you agreed to sell a customer: which prices they pay, how much, and for how long. You
        describe the agreement with `terms`, and each term is one part of the deal. For example, a contract can have three
        terms: a `recurring_price` term that bills 50 seats of a monthly price for one year, a `scheduled_fee` term that
        bills a one-time setup fee, and a `pricing_override` term of type `multiply` that gives the customer 20% off for
        the first three months.
        A draft contract doesn't bill the customer. You can review it, change it, or delete it. When it's ready, activate
        it to start billing.
        """
        return cast(
            "Contract",
            await self._request_async(
                "post",
                "/v2/billing/contracts",
                base_address="api",
                params=_coerce_v2_params(
                    params,
                    {
                        "terms": {
                            "pricing_override": {
                                "multiply": {"factor": "decimal_string"},
                                "overwrite": {
                                    "tiers": {
                                        "flat_amount_decimal": "decimal_string",
                                        "unit_amount_decimal": "decimal_string",
                                        "up_to": "int64_string",
                                    },
                                    "unit_amount_decimal": "decimal_string",
                                },
                            },
                            "recurring_price": {"quantity": "decimal_string"},
                            "scheduled_fee": {
                                "bill_schedule": {
                                    "custom": {
                                        "quantity": "decimal_string",
                                        "unit_amount_decimal": "decimal_string",
                                    },
                                },
                            },
                        },
                    },
                ),
                options=options,
            ),
        )

    def delete(
        self,
        id: str,
        /,
        params: Optional["ContractDeleteParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeletedObject":
        """
        Permanently deletes a contract. You can delete a contract only when its status is `draft`. You can't undo this.
        To stop billing an `active` contract, cancel it instead.
        """
        return cast(
            "DeletedObject",
            self._request(
                "delete",
                "/v2/billing/contracts/{id}".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def delete_async(
        self,
        id: str,
        /,
        params: Optional["ContractDeleteParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "DeletedObject":
        """
        Permanently deletes a contract. You can delete a contract only when its status is `draft`. You can't undo this.
        To stop billing an `active` contract, cancel it instead.
        """
        return cast(
            "DeletedObject",
            await self._request_async(
                "delete",
                "/v2/billing/contracts/{id}".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def retrieve(
        self,
        id: str,
        /,
        params: Optional["ContractRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Contract":
        """
        Retrieves a contract by its ID.
        By default, the response doesn't contain the contract's terms. To get them, pass `terms` in the `include`
        parameter.
        """
        return cast(
            "Contract",
            self._request(
                "get",
                "/v2/billing/contracts/{id}".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def retrieve_async(
        self,
        id: str,
        /,
        params: Optional["ContractRetrieveParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Contract":
        """
        Retrieves a contract by its ID.
        By default, the response doesn't contain the contract's terms. To get them, pass `terms` in the `include`
        parameter.
        """
        return cast(
            "Contract",
            await self._request_async(
                "get",
                "/v2/billing/contracts/{id}".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def update(
        self,
        id: str,
        /,
        params: Optional["ContractUpdateParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Contract":
        """
        Updates a `draft` or `active` contract.
        You can change the contract's details (such as `metadata` or `billing_settings`) and change its terms with
        `actions`. For example, you can add a recurring price term, change a seat quantity, or end a pricing override term
        early. Stripe applies all actions in one request together: if one action fails, Stripe applies none of them.
        Updating a term is more limited than adding one. You can change some attributes of a term but not others. For
        example, you can change the `quantity` of a `recurring_price` term, but not its `price`. For details, see
        `update_term`.
        Stripe prorates changes to an `active` contract. You can't update a contract that is `ended` or `canceled`.
        """
        return cast(
            "Contract",
            self._request(
                "post",
                "/v2/billing/contracts/{id}".format(id=sanitize_id(id)),
                base_address="api",
                params=_coerce_v2_params(
                    params,
                    {
                        "actions": {
                            "add_term": {
                                "pricing_override": {
                                    "multiply": {"factor": "decimal_string"},
                                    "overwrite": {
                                        "tiers": {
                                            "flat_amount_decimal": "decimal_string",
                                            "unit_amount_decimal": "decimal_string",
                                            "up_to": "int64_string",
                                        },
                                        "unit_amount_decimal": "decimal_string",
                                    },
                                },
                                "recurring_price": {
                                    "quantity": "decimal_string",
                                },
                                "scheduled_fee": {
                                    "bill_schedule": {
                                        "custom": {
                                            "quantity": "decimal_string",
                                            "unit_amount_decimal": "decimal_string",
                                        },
                                    },
                                },
                            },
                            "update_term": {
                                "recurring_price": {
                                    "quantity": "decimal_string",
                                },
                                "scheduled_fee": {
                                    "bill_schedule": {
                                        "custom": {
                                            "quantity": "decimal_string",
                                            "unit_amount_decimal": "decimal_string",
                                        },
                                    },
                                },
                            },
                        },
                    },
                ),
                options=options,
            ),
        )

    async def update_async(
        self,
        id: str,
        /,
        params: Optional["ContractUpdateParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Contract":
        """
        Updates a `draft` or `active` contract.
        You can change the contract's details (such as `metadata` or `billing_settings`) and change its terms with
        `actions`. For example, you can add a recurring price term, change a seat quantity, or end a pricing override term
        early. Stripe applies all actions in one request together: if one action fails, Stripe applies none of them.
        Updating a term is more limited than adding one. You can change some attributes of a term but not others. For
        example, you can change the `quantity` of a `recurring_price` term, but not its `price`. For details, see
        `update_term`.
        Stripe prorates changes to an `active` contract. You can't update a contract that is `ended` or `canceled`.
        """
        return cast(
            "Contract",
            await self._request_async(
                "post",
                "/v2/billing/contracts/{id}".format(id=sanitize_id(id)),
                base_address="api",
                params=_coerce_v2_params(
                    params,
                    {
                        "actions": {
                            "add_term": {
                                "pricing_override": {
                                    "multiply": {"factor": "decimal_string"},
                                    "overwrite": {
                                        "tiers": {
                                            "flat_amount_decimal": "decimal_string",
                                            "unit_amount_decimal": "decimal_string",
                                            "up_to": "int64_string",
                                        },
                                        "unit_amount_decimal": "decimal_string",
                                    },
                                },
                                "recurring_price": {
                                    "quantity": "decimal_string",
                                },
                                "scheduled_fee": {
                                    "bill_schedule": {
                                        "custom": {
                                            "quantity": "decimal_string",
                                            "unit_amount_decimal": "decimal_string",
                                        },
                                    },
                                },
                            },
                            "update_term": {
                                "recurring_price": {
                                    "quantity": "decimal_string",
                                },
                                "scheduled_fee": {
                                    "bill_schedule": {
                                        "custom": {
                                            "quantity": "decimal_string",
                                            "unit_amount_decimal": "decimal_string",
                                        },
                                    },
                                },
                            },
                        },
                    },
                ),
                options=options,
            ),
        )

    def activate(
        self,
        id: str,
        /,
        params: Optional["ContractActivateParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Contract":
        """
        Activates a `draft` contract so that it starts billing the customer.
        After activation, the contract status changes to `active` and Stripe creates invoices on the schedule that the
        contract's terms define. You can only activate a contract in `draft` status, and the contract must have at least
        one `recurring_price` or `scheduled_fee` term.
        """
        return cast(
            "Contract",
            self._request(
                "post",
                "/v2/billing/contracts/{id}/activate".format(
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def activate_async(
        self,
        id: str,
        /,
        params: Optional["ContractActivateParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Contract":
        """
        Activates a `draft` contract so that it starts billing the customer.
        After activation, the contract status changes to `active` and Stripe creates invoices on the schedule that the
        contract's terms define. You can only activate a contract in `draft` status, and the contract must have at least
        one `recurring_price` or `scheduled_fee` term.
        """
        return cast(
            "Contract",
            await self._request_async(
                "post",
                "/v2/billing/contracts/{id}/activate".format(
                    id=sanitize_id(id),
                ),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    def cancel(
        self,
        id: str,
        /,
        params: Optional["ContractCancelParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Contract":
        """
        Cancels an `active` contract. The contract status changes to `canceled`, and the contract stops billing.
        By default, Stripe prorates partial service periods when the cancellation takes effect. For example, it credits the
        unused part of a period that the customer already paid for. Use `proration_behavior` to turn off proration for the
        whole contract or for specific terms.
        """
        return cast(
            "Contract",
            self._request(
                "post",
                "/v2/billing/contracts/{id}/cancel".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

    async def cancel_async(
        self,
        id: str,
        /,
        params: Optional["ContractCancelParams"] = None,
        options: Optional["RequestOptions"] = None,
    ) -> "Contract":
        """
        Cancels an `active` contract. The contract status changes to `canceled`, and the contract stops billing.
        By default, Stripe prorates partial service periods when the cancellation takes effect. For example, it credits the
        unused part of a period that the customer already paid for. Use `proration_behavior` to turn off proration for the
        whole contract or for specific terms.
        """
        return cast(
            "Contract",
            await self._request_async(
                "post",
                "/v2/billing/contracts/{id}/cancel".format(id=sanitize_id(id)),
                base_address="api",
                params=params,
                options=options,
            ),
        )

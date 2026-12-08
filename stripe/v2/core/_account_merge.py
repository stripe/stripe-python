# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import StripeObject
from typing import ClassVar, List, Optional, Union
from typing_extensions import Literal


class AccountMerge(StripeObject):
    """
    An Account Merge tracks an asynchronous merge of a source resource onto a target Account. It contains the source and target identifiers, the current merge status, and any recorded errors and guidance for resolving them.
    <!-- -->
    The merge unifies separate representations of the same person or business into a single Account v2 with multiple configurations. After the merge, the source's associated resources are available through the target Account. The merge preserves balances and transaction history and prepares eligible credentials for use on the target. The target keeps its ID, and its identity remains the primary identity of the merged Account.
    <!-- -->
    Stripe checks corresponding fields on the source and target for conflicts before merging. If a corresponding field is `null` on the source and set on the target, Stripe fills the source field with the target value. Stripe combines metadata from both resources.
    <!-- -->
    In private preview, the source can be a [Customer](https://docs.stripe.com/api/customers/object) that doesn't already exist as an Account v2. The target can be an Account v2 with a merchant, money manager, or recipient configuration.
    """

    OBJECT_NAME: ClassVar[Literal["v2.core.account_merge"]] = (
        "v2.core.account_merge"
    )

    class Error(StripeObject):
        class ImpactedFields(StripeObject):
            source_field: str
            """
            The field path or metadata key on the source.
            """
            target_field: str
            """
            The field path or metadata key on the target Account.
            """

        code: Union[
            Literal[
                "deleted_source",
                "deleted_target",
                "field_conflict",
                "field_conflict_with_null_target",
                "key_conflict",
                "metadata_union_exceeds_limit",
                "source_address_country_invalid",
                "source_address_country_invalid_postal_code",
                "source_address_country_invalid_state",
                "source_address_field_empty_string",
                "source_address_state_postal_code_mismatch",
                "source_customer_exists_as_v2_account",
                "source_customer_is_shared",
                "source_invalid_email",
                "source_invalid_phone",
                "source_unsupported_address_postal_code",
                "target_has_additional_configurations",
                "target_has_existing_deactivated_source_configuration",
                "target_has_existing_source_configuration",
                "target_has_no_eligible_configuration",
                "target_is_not_cbsp",
            ],
            str,
        ]
        """
        A machine-readable code identifying the error. Stripe can add new codes over time.
        """
        impacted_configurations: Optional[
            List[
                Union[
                    Literal[
                        "borrower",
                        "cardholder",
                        "card_creator",
                        "custom",
                        "customer",
                        "developer",
                        "merchant",
                        "recipient",
                        "money_manager",
                    ],
                    str,
                ]
            ]
        ]
        """
        A list of Account configurations associated with the error. `null` if the error doesn't identify any impacted configurations.
        """
        impacted_fields: Optional[ImpactedFields]
        """
        A reference to the pair of field paths or metadata keys on the source and target associated with the error. `null` if the error doesn't identify a pair.
        """
        resolvable: bool
        """
        Whether or not the user can take an action to resolve the error.
        """
        _inner_class_types = {"impacted_fields": ImpactedFields}

    class Source(StripeObject):
        customer: str
        """
        ID of the [Customer](https://docs.stripe.com/api/customers/object).
        """
        type: Union[Literal["customer"], str]
        """
        The type of source resource.
        """

    class StatusDetails(StripeObject):
        code: Union[
            Literal[
                "determining_status",
                "ineligible",
                "preparing_credentials",
                "unresolved_errors",
            ],
            str,
        ]
        """
        A machine-readable code that explains the current merge status.
        """
        resolution: Union[Literal["no_resolution", "resolve_errors"], str]
        """
        The action the user can take, if any, to proceed with the merge.
        """

    account: str
    """
    The ID of the target [Account](https://docs.stripe.com/api/v2/core/accounts) for the merge.
    """
    created: str
    """
    Time at which the object was created. Represented as an RFC 3339 date and time in UTC with millisecond precision, for example, `2022-09-18T13:22:18.123Z`.
    """
    errors: Optional[List[Error]]
    """
    Errors recorded for the latest merge submission. Stripe can compute errors during submission or asynchronously afterward.
    To recompute the errors for a failed merge, resubmit it with the same source and target.
    Retrieving the merge or updating the source or target doesn't recompute the errors.
    When listing, `errors` is `null` unless requested with `include=errors`; when included and no errors are recorded, it's an empty array.
    """
    id: str
    """
    Unique identifier for the object.
    """
    livemode: bool
    """
    Has the value `true` if the object exists in live mode or the value `false` if the object exists in test mode.
    """
    object: Literal["v2.core.account_merge"]
    """
    String representing the object's type. Objects of the same type share the same value of the object field.
    """
    populate_null_target_fields_from_source: bool
    """
    Whether the merge uses values from the source to fill otherwise conflicting `null` fields on the target Account.
    """
    reverted_at: Optional[str]
    """
    Time at which the merge was reverted. Represented as an RFC 3339 date and time in UTC with millisecond precision. `null` if the merge hasn't been reverted.
    """
    source: Source
    """
    The source resource for the merge.
    """
    status: Literal["failed", "pending", "reverted", "succeeded"]
    """
    The current status of the merge.
    """
    status_details: Optional[StatusDetails]
    """
    Details about the current status and any action the user can take. `null` if the merge succeeded or was reverted.
    """
    _inner_class_types = {
        "errors": Error,
        "source": Source,
        "status_details": StatusDetails,
    }

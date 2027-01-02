# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._stripe_object import StripeObject
from typing import ClassVar, Optional, Union
from typing_extensions import Literal


class FeeEntry(StripeObject):
    """
    A FeeEntry is an atomic record of an assessed fee. Its assessment attributes are
    immutable, while its FeeBatch association and derived status can change as the fee
    progresses through billing.
    """

    OBJECT_NAME: ClassVar[Literal["v2.core.fee_entry"]] = "v2.core.fee_entry"

    class Amount(StripeObject):
        currency: str
        """
        A lowercase alpha3 currency code like "usd".
        """
        value: str
        """
        In major units like "1.23" for 1.23 USD.
        """

    class ChargedBy(StripeObject):
        class Application(StripeObject):
            feature_name: Optional[str]
            """
            Human-readable product name, e.g. "Card payments - Stripe fee".
            """

        class Network(StripeObject):
            card_brand: Optional[str]
            """
            The card brand for this network cost, e.g. `visa`, `mastercard`, `amex`,
            `cartes_bancaires` or `unknown`. The list of values is non-exhaustive. Null for network
            fees that aren't tied to a card brand.
            """
            cost_plan_name: Optional[str]
            """
            The human-readable network plan name, matching the Cost+ IC+ report. This is a display
            string, not a stable identifier.
            """
            cost_type: Optional[
                Union[
                    Literal[
                        "card_scheme",
                        "discount",
                        "interchange",
                        "non_transactional_card_scheme",
                    ],
                    str,
                ]
            ]
            """
            The category of network cost. Currently populated only for IC+ network costs.
            """
            feature_name: Optional[str]
            """
            Human-readable product name, e.g. "Card payments - Network fee".
            """

        class SharedPaymentTokenIssuer(StripeObject):
            feature_name: Optional[str]
            """
            Human-readable product name, e.g. "Card payments - Stripe fee".
            """

        class Stripe(StripeObject):
            feature_name: Optional[str]
            """
            Human-readable product name, e.g. "Card payments - Stripe fee".
            """

        application: Optional[Application]
        """
        Details for a fee charged by a Connect application.
        """
        network: Optional[Network]
        """
        Details for a fee charged by the payment network.
        """
        shared_payment_token_issuer: Optional[SharedPaymentTokenIssuer]
        """
        Details for a referral fee charged by a Shared Payment Token issuer.
        """
        stripe: Optional[Stripe]
        """
        Details for a fee charged by Stripe.
        """
        type: Union[
            Literal[
                "application",
                "network",
                "shared_payment_token_issuer",
                "stripe",
            ],
            str,
        ]
        """
        The type of entity that charged this fee.
        """
        _inner_class_types = {
            "application": Application,
            "network": Network,
            "shared_payment_token_issuer": SharedPaymentTokenIssuer,
            "stripe": Stripe,
        }

    class IncurredBy(StripeObject):
        account: Optional[str]
        """
        The account that incurred the usage (may differ from the billing account).
        """
        id: str
        """
        Public API object id, e.g. ch_xxx.
        """
        occurred_at: Optional[str]
        """
        Timestamp of when the usage event occurred.
        """
        type: str
        """
        Public API object type: "charge", "payment", "refund", "dispute", "payout", etc.
        """

    class Tax(StripeObject):
        class Amount(StripeObject):
            currency: str
            """
            A lowercase alpha3 currency code like "usd".
            """
            value: str
            """
            In major units like "1.23" for 1.23 USD.
            """

        amount: Amount
        """
        The tax amount calculated for this fee.
        """
        _inner_class_types = {"amount": Amount}

    amount: Amount
    """
    The fee amount.
    """
    charged_by: ChargedBy
    """
    The entity that assessed this fee.
    """
    created: str
    """
    Timestamp of when this fee entry was created.
    """
    fee_batch: Optional[str]
    """
    The ID of the FeeBatch currently assigned to collect this fee, if any. If Stripe
    cancels the assigned FeeBatch before billing, Stripe reassigns the FeeEntry to a
    replacement FeeBatch. During reassociation, this field can temporarily continue
    to reference the canceled FeeBatch.
    """
    id: str
    """
    Unique identifier for the FeeEntry.
    """
    incurred_by: IncurredBy
    """
    The usage event that caused this fee to be assessed.
    """
    livemode: bool
    """
    Has the value `true` if the object exists in live mode, or `false` if in test mode.
    """
    object: Literal["v2.core.fee_entry"]
    """
    String representing the object's type. Objects of the same type share the same value of the object field.
    """
    reason: Union[
        Literal[
            "other",
            "processing_fee",
            "refund",
            "refund_failure",
            "reprice",
            "tier_true_up",
        ],
        str,
    ]
    """
    The reason this fee entry was created.
    """
    status: Union[Literal["assessed", "billed"], str]
    """
    The current billing status of the fee. Every FeeEntry eventually transitions
    from `assessed` to `billed` when its associated FeeBatch is billed. While
    `assessed`, its FeeBatch association can change if the assigned batch is canceled.
    Once `billed`, the status and FeeBatch association are terminal.
    """
    tax: Optional[Tax]
    """
    The tax portion of the fee, if applicable.
    """
    type: Union[
        Literal[
            "application_fee", "passthrough_fee", "referral_fee", "stripe_fee"
        ],
        str,
    ]
    """
    The category of this fee.
    """
    _inner_class_types = {
        "amount": Amount,
        "charged_by": ChargedBy,
        "incurred_by": IncurredBy,
        "tax": Tax,
    }

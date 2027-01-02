# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._request_options import RequestOptions
from stripe._stripe_object import UntypedStripeObject
from typing import Dict, List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class IssuedTokenCreateParams(RequestOptions):
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """
    issuing_card: NotRequired[str]
    """
    The ID of an Issuing card (`ic_...`) associated with this SharedPaymentToken.
    """
    payment_method: NotRequired[str]
    """
    The PaymentMethod that is going to be shared by the SharedPaymentIssuedToken.
    """
    referral_fee_details: NotRequired[
        "IssuedTokenCreateParamsReferralFeeDetails"
    ]
    """
    Referral fee details for this SharedPaymentToken.
    """
    return_url: NotRequired[str]
    """
    If the customer does not exit their browser while authenticating, they will be redirected to this specified URL after completion.
    """
    seller_details: NotRequired["IssuedTokenCreateParamsSellerDetails"]
    """
    {% if $features.spt_issuer_scoped_creation_lifecycle %}
    The recipient of the SharedPaymentIssuedToken. Omit this parameter or set `seller_details.network_business_profile` to your account's own business profile to create a token that you resolve yourself.
    {% else /%}
    Seller details of the SharedPaymentIssuedToken, including network_id and external_id.
    {% /if %}
    """
    setup_future_usage: NotRequired[Literal["on_session"]]
    """
    Indicates that you intend to save the PaymentMethod of this SharedPaymentToken to a customer later.
    """
    shared_metadata: NotRequired["Dict[str, str]|UntypedStripeObject[str]"]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to the SharedPaymentIssuedToken. The values here are visible by default with the party that you share this SharedPaymentIssuedToken with.
    """
    usage_limits: NotRequired["IssuedTokenCreateParamsUsageLimits"]
    """
    {% if $features.spt_issuer_scoped_creation_lifecycle %}
    Limits on how this SharedPaymentToken can be used. Tokens created without usage limits expire after 10 minutes. You can't resolve these tokens.
    {% else /%}
    Limits on how this SharedPaymentToken can be used.
    {% /if %}
    """
    use_stripe_sdk: NotRequired[bool]
    """
    Set to true when using Stripe.js, iOS, or Android client-side SDKs to handle next actions.
    """


class IssuedTokenCreateParamsReferralFeeDetails(TypedDict):
    customer: NotRequired[str]
    """
    The Customer to be invoiced for fees assessed.
    """
    customer_account: NotRequired[str]
    """
    The account with a Customer configuration to be invoiced for fees assessed.
    """
    referral_fee_percent: float
    """
    The percentage of the payment to charge as a referral fee, from 0 through 50 with at most two decimal places.
    """


class IssuedTokenCreateParamsSellerDetails(TypedDict):
    external_id: NotRequired[str]
    """
    A unique id within a network that identifies a logical seller, usually this would be the unique merchant id.
    """
    network_business_profile: NotRequired[str]
    """
    A string that identifies the network that this SharedToken is being created for.
    """


class IssuedTokenCreateParamsUsageLimits(TypedDict):
    currency: str
    """
    Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
    """
    expires_at: NotRequired[int]
    """
    Time at which this SharedPaymentToken expires and can no longer be used to confirm a PaymentIntent.
    """
    max_amount: int
    """
    Max amount that can be captured using this SharedPaymentToken
    """
    recurring: NotRequired["IssuedTokenCreateParamsUsageLimitsRecurring"]
    """
    The recurring schedule for the shared payment token's amount usage restrictions.
    """
    recurring_interval: NotRequired["Literal['month', 'week', 'year']|str"]
    """
    The recurring interval at which the shared payment token's amount usage restrictions reset.
    """


class IssuedTokenCreateParamsUsageLimitsRecurring(TypedDict):
    interval: Union[Literal["day", "hour", "month", "week", "year"], str]
    """
    The interval at which the shared payment token's amount usage restrictions reset.
    """
    interval_count: NotRequired[int]
    """
    The number of intervals between each reset. Defaults to 1.
    """

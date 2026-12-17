# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._expandable_field import ExpandableField
from stripe._list_object import ListObject
from stripe._listable_api_resource import ListableAPIResource
from stripe._stripe_object import StripeObject
from typing import ClassVar, List, Optional, Union
from typing_extensions import Literal, Unpack, TYPE_CHECKING

if TYPE_CHECKING:
    from stripe._payment_method import PaymentMethod
    from stripe.params._mandate_list_params import MandateListParams
    from stripe.params._mandate_retrieve_params import MandateRetrieveParams


class Mandate(ListableAPIResource["Mandate"]):
    """
    A Mandate is a record of the permission that your customer gives you to debit their payment method.
    """

    OBJECT_NAME: ClassVar[Literal["mandate"]] = "mandate"

    class CustomerAcceptance(StripeObject):
        class Offline(StripeObject):
            pass

        class Online(StripeObject):
            ip_address: Optional[str]
            """
            The customer accepts the mandate from this IP address.
            """
            user_agent: Optional[str]
            """
            The customer accepts the mandate using the user agent of the browser.
            """

        accepted_at: Optional[int]
        """
        The time that the customer accepts the mandate.
        """
        offline: Optional[Offline]
        online: Optional[Online]
        type: Union[Literal["offline", "online"], str]
        """
        The mandate includes the type of customer acceptance information, such as: `online` or `offline`.
        """
        _inner_class_types = {"offline": Offline, "online": Online}

    class MultiUse(StripeObject):
        amount: Optional[int]
        """
        The amount of the payment on a multi use mandate.
        """
        currency: Optional[str]
        """
        The currency of the payment on a multi use mandate.
        """

    class PaymentMethodDetails(StripeObject):
        class AcssDebit(StripeObject):
            default_for: Optional[
                List[Union[Literal["invoice", "subscription"], str]]
            ]
            """
            List of Stripe products where this mandate can be selected automatically.
            """
            interval_description: Optional[str]
            """
            Description of the interval. Only required if the 'payment_schedule' parameter is 'interval' or 'combined'.
            """
            payment_schedule: Union[
                Literal["combined", "interval", "sporadic"], str
            ]
            """
            Payment schedule for the mandate.
            """
            transaction_type: Union[Literal["business", "personal"], str]
            """
            Transaction type of the mandate.
            """

        class AeonPay(StripeObject):
            pass

        class AmazonPay(StripeObject):
            pass

        class AuBecsDebit(StripeObject):
            url: str
            """
            The URL of the mandate. This URL generally contains sensitive information about the customer and should be shared with them exclusively.
            """

        class AuPay(StripeObject):
            pass

        class BacsDebit(StripeObject):
            display_name: Optional[str]
            """
            The display name for the account on this mandate.
            """
            network_status: Union[
                Literal["accepted", "pending", "refused", "revoked"], str
            ]
            """
            The status of the mandate on the Bacs network. Can be one of `pending`, `revoked`, `refused`, or `accepted`.
            """
            reference: str
            """
            The unique reference identifying the mandate on the Bacs network.
            """
            revocation_reason: Optional[
                Union[
                    Literal[
                        "account_closed",
                        "bank_account_restricted",
                        "bank_ownership_changed",
                        "could_not_process",
                        "debit_not_authorized",
                    ],
                    str,
                ]
            ]
            """
            When the mandate is revoked on the Bacs network this field displays the reason for the revocation.
            """
            service_user_number: Optional[str]
            """
            The service user number for the account on this mandate.
            """
            url: str
            """
            The URL that will contain the mandate that the customer has signed.
            """

        class Blik(StripeObject):
            expires_at: Optional[int]
            """
            Date at which the mandate expires.
            """
            type: Literal["off_session"]
            """
            Type of the mandate.
            """

        class Card(StripeObject):
            class India(StripeObject):
                amount: Optional[int]
                """
                The registered amount in the smallest currency unit. For a maximum amount mandate, this is the authorized ceiling.
                """
                amount_type: Optional[Union[Literal["fixed", "maximum"], str]]
                """
                Whether the registered amount is fixed or a maximum.
                """
                currency: Optional[str]
                """
                Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://stripe.com/docs/currencies).
                """
                description: Optional[str]
                """
                The stored mandate description, before SIHub registration removes non-alphanumeric characters.
                """
                end_date: Optional[int]
                """
                The registered end date, represented as midnight in India Standard Time, if specified.
                """
                inactive_reason: Optional[
                    Union[
                        Literal[
                            "canceled",
                            "card_not_supported",
                            "currency_not_supported",
                            "expired",
                            "issuer_not_supported",
                            "processing_error",
                            "undetermined",
                        ],
                        str,
                    ]
                ]
                """
                The reason why the mandate has an `inactive` status. This field is only populated if the mandate is inactive.
                """
                interval: Optional[
                    Union[
                        Literal["day", "month", "sporadic", "week", "year"],
                        str,
                    ]
                ]
                """
                The registered payment interval. This can differ from the interval originally requested.
                """
                interval_count: Optional[int]
                """
                The number of intervals between registered payments. Null for sporadic mandates.
                """
                reference: Optional[str]
                """
                The reference registered for this mandate.
                """
                start_date: Optional[int]
                """
                The registered start date, represented as midnight in India Standard Time.
                """

            india: Optional[India]
            _inner_class_types = {"india": India}

        class Cashapp(StripeObject):
            pass

        class Dbarai(StripeObject):
            pass

        class KakaoPay(StripeObject):
            pass

        class Klarna(StripeObject):
            pass

        class KrCard(StripeObject):
            pass

        class Link(StripeObject):
            pass

        class Merpay(StripeObject):
            pass

        class NaverPay(StripeObject):
            pass

        class NzBankAccount(StripeObject):
            pass

        class Paypal(StripeObject):
            billing_agreement_id: Optional[str]
            """
            The PayPal Billing Agreement ID (BAID). This is an ID generated by PayPal which represents the mandate between the merchant and the customer.
            """
            fingerprint: Optional[str]
            """
            Uniquely identifies this particular PayPal account. You can use this attribute to check whether two PayPal accounts are the same.
            """
            payer_id: Optional[str]
            """
            PayPal account PayerID. This identifier uniquely identifies the PayPal customer.
            """
            verified_email: Optional[str]
            """
            Owner's verified email. Values are verified or provided by PayPal directly
            (if supported) at the time of authorization or settlement. They cannot be set or mutated.
            """

        class Payto(StripeObject):
            amount: Optional[int]
            """
            Amount that will be collected. It is required when `amount_type` is `fixed`.
            """
            amount_type: Union[Literal["fixed", "maximum"], str]
            """
            The type of amount that will be collected. The amount charged must be exact or up to the value of `amount` param for `fixed` or `maximum` type respectively. Defaults to `maximum`.
            """
            end_date: Optional[str]
            """
            Date, in YYYY-MM-DD format, after which payments will not be collected. Defaults to no end date.
            """
            payment_schedule: Union[
                Literal[
                    "adhoc",
                    "annual",
                    "daily",
                    "fortnightly",
                    "monthly",
                    "quarterly",
                    "semi_annual",
                    "weekly",
                ],
                str,
            ]
            """
            The periodicity at which payments will be collected. Defaults to `adhoc`.
            """
            payments_per_period: Optional[int]
            """
            The number of payments that will be made during a payment period. Defaults to 1 except for when `payment_schedule` is `adhoc`. In that case, it defaults to no limit.
            """
            purpose: Optional[
                Union[
                    Literal[
                        "dependant_support",
                        "government",
                        "loan",
                        "mortgage",
                        "other",
                        "pension",
                        "personal",
                        "retail",
                        "salary",
                        "tax",
                        "utility",
                    ],
                    str,
                ]
            ]
            """
            The purpose for which payments are made. Has a default value based on your merchant category code.
            """
            start_date: Optional[str]
            """
            Date, in YYYY-MM-DD format, from which payments will be collected. Defaults to confirmation time.
            """

        class Pix(StripeObject):
            amount_includes_iof: Optional[
                Union[Literal["always", "never"], str]
            ]
            """
            Determines if the amount includes the IOF tax.
            """
            amount_type: Optional[Union[Literal["fixed", "maximum"], str]]
            """
            Type of amount.
            """
            end_date: Optional[str]
            """
            Date when the mandate expires and no further payments will be charged, in `YYYY-MM-DD`.
            """
            payment_schedule: Optional[
                Union[
                    Literal[
                        "halfyearly",
                        "monthly",
                        "quarterly",
                        "weekly",
                        "yearly",
                    ],
                    str,
                ]
            ]
            """
            Schedule at which the future payments will be charged.
            """
            reference: Optional[str]
            """
            Subscription name displayed to buyers in their bank app.
            """
            start_date: Optional[str]
            """
            Start date of the mandate, in `YYYY-MM-DD`.
            """

        class RakutenPay(StripeObject):
            pass

        class RevolutPay(StripeObject):
            pass

        class SepaDebit(StripeObject):
            reference: str
            """
            The unique reference of the mandate.
            """
            url: str
            """
            The URL of the mandate. This URL generally contains sensitive information about the customer and should be shared with them exclusively.
            """

        class Swish(StripeObject):
            pass

        class TossPay(StripeObject):
            buyer_id: Optional[str]
            """
            The buyer identifier provided by NICE for this Toss Pay account, when available.
            """

        class Twint(StripeObject):
            pass

        class Upi(StripeObject):
            amount: Optional[int]
            """
            Amount to be charged for future payments.
            """
            amount_type: Optional[Union[Literal["fixed", "maximum"], str]]
            """
            One of `fixed` or `maximum`. If `fixed`, the `amount` param refers to the exact amount to be charged in future payments. If `maximum`, the amount charged can be up to the value passed for the `amount` param.
            """
            description: Optional[str]
            """
            A description of the mandate or subscription that is meant to be displayed to the customer.
            """
            end_date: Optional[int]
            """
            End date of the mandate or subscription.
            """

        class UsBankAccount(StripeObject):
            collection_method: Optional[Literal["paper"]]
            """
            Mandate collection method
            """

        class Vipps(StripeObject):
            management_url: Optional[str]
            """
            HTTPS URL where the customer can manage the agreement.
            """
            product_name: str
            """
            Product name displayed when the customer approved the agreement.
            """

        acss_debit: Optional[AcssDebit]
        aeon_pay: Optional[AeonPay]
        amazon_pay: Optional[AmazonPay]
        au_becs_debit: Optional[AuBecsDebit]
        au_pay: Optional[AuPay]
        bacs_debit: Optional[BacsDebit]
        blik: Optional[Blik]
        card: Optional[Card]
        cashapp: Optional[Cashapp]
        dbarai: Optional[Dbarai]
        kakao_pay: Optional[KakaoPay]
        klarna: Optional[Klarna]
        kr_card: Optional[KrCard]
        link: Optional[Link]
        merpay: Optional[Merpay]
        naver_pay: Optional[NaverPay]
        nz_bank_account: Optional[NzBankAccount]
        paypal: Optional[Paypal]
        payto: Optional[Payto]
        pix: Optional[Pix]
        rakuten_pay: Optional[RakutenPay]
        revolut_pay: Optional[RevolutPay]
        sepa_debit: Optional[SepaDebit]
        swish: Optional[Swish]
        toss_pay: Optional[TossPay]
        twint: Optional[Twint]
        type: str
        """
        This mandate corresponds with a specific payment method type. The `payment_method_details` includes an additional hash with the same name and contains mandate information that's specific to that payment method.
        """
        upi: Optional[Upi]
        us_bank_account: Optional[UsBankAccount]
        vipps: Optional[Vipps]
        _inner_class_types = {
            "acss_debit": AcssDebit,
            "aeon_pay": AeonPay,
            "amazon_pay": AmazonPay,
            "au_becs_debit": AuBecsDebit,
            "au_pay": AuPay,
            "bacs_debit": BacsDebit,
            "blik": Blik,
            "card": Card,
            "cashapp": Cashapp,
            "dbarai": Dbarai,
            "kakao_pay": KakaoPay,
            "klarna": Klarna,
            "kr_card": KrCard,
            "link": Link,
            "merpay": Merpay,
            "naver_pay": NaverPay,
            "nz_bank_account": NzBankAccount,
            "paypal": Paypal,
            "payto": Payto,
            "pix": Pix,
            "rakuten_pay": RakutenPay,
            "revolut_pay": RevolutPay,
            "sepa_debit": SepaDebit,
            "swish": Swish,
            "toss_pay": TossPay,
            "twint": Twint,
            "upi": Upi,
            "us_bank_account": UsBankAccount,
            "vipps": Vipps,
        }

    class SingleUse(StripeObject):
        amount: int
        """
        The amount of the payment on a single use mandate.
        """
        currency: str
        """
        The currency of the payment on a single use mandate.
        """

    customer_acceptance: CustomerAcceptance
    id: str
    """
    Unique identifier for the object.
    """
    livemode: bool
    """
    If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.
    """
    multi_use: Optional[MultiUse]
    object: Literal["mandate"]
    """
    String representing the object's type. Objects of the same type share the same value.
    """
    on_behalf_of: Optional[str]
    """
    The account (if any) that the mandate is intended for.
    """
    payment_method: ExpandableField["PaymentMethod"]
    """
    ID of the payment method associated with this mandate.
    """
    payment_method_details: PaymentMethodDetails
    single_use: Optional[SingleUse]
    status: Union[Literal["active", "inactive", "pending"], str]
    """
    The mandate status indicates whether or not you can use it to initiate a payment.
    """
    type: Union[Literal["multi_use", "single_use"], str]
    """
    The type of the mandate.
    """

    @classmethod
    def list(
        cls, **params: Unpack["MandateListParams"]
    ) -> ListObject["Mandate"]:
        """
        Retrieves a list of Mandates for a given PaymentMethod.
        """
        result = cls._static_request(
            "get",
            cls.class_url(),
            params=params,
        )
        if not isinstance(result, ListObject):
            raise TypeError(
                "Expected list object from API, got %s"
                % (type(result).__name__)
            )

        return result

    @classmethod
    async def list_async(
        cls, **params: Unpack["MandateListParams"]
    ) -> ListObject["Mandate"]:
        """
        Retrieves a list of Mandates for a given PaymentMethod.
        """
        result = await cls._static_request_async(
            "get",
            cls.class_url(),
            params=params,
        )
        if not isinstance(result, ListObject):
            raise TypeError(
                "Expected list object from API, got %s"
                % (type(result).__name__)
            )

        return result

    @classmethod
    def retrieve(
        cls, id: str, **params: Unpack["MandateRetrieveParams"]
    ) -> "Mandate":
        """
        Retrieves a Mandate object.
        """
        instance = cls(id, **params)
        instance.refresh()
        return instance

    @classmethod
    async def retrieve_async(
        cls, id: str, **params: Unpack["MandateRetrieveParams"]
    ) -> "Mandate":
        """
        Retrieves a Mandate object.
        """
        instance = cls(id, **params)
        await instance.refresh_async()
        return instance

    _inner_class_types = {
        "customer_acceptance": CustomerAcceptance,
        "multi_use": MultiUse,
        "payment_method_details": PaymentMethodDetails,
        "single_use": SingleUse,
    }

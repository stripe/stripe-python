# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._request_options import RequestOptions
from stripe._stripe_object import UntypedStripeObject
from typing import Dict, List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class ConfirmationTokenCreateParams(RequestOptions):
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """
    payment_method: NotRequired[str]
    """
    ID of an existing PaymentMethod.
    """
    payment_method_data: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodData"
    ]
    """
    If provided, this hash will be used to create a PaymentMethod.
    """
    payment_method_options: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodOptions"
    ]
    """
    Payment-method-specific configuration for this ConfirmationToken.
    """
    return_url: NotRequired[str]
    """
    Return URL used to confirm the Intent.
    """
    setup_future_usage: NotRequired["Literal['off_session', 'on_session']|str"]
    """
    Indicates that you intend to make future payments with this ConfirmationToken's payment method.

    The presence of this property will [attach the payment method](https://docs.stripe.com/payments/save-during-payment) to the PaymentIntent's Customer, if present, after the PaymentIntent is confirmed and any required actions from the user are complete.
    """
    shipping: NotRequired["ConfirmationTokenCreateParamsShipping"]
    """
    Shipping information for this ConfirmationToken.
    """


class ConfirmationTokenCreateParamsPaymentMethodData(TypedDict):
    acss_debit: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataAcssDebit"
    ]
    """
    If this is an `acss_debit` PaymentMethod, this hash contains details about the ACSS Debit payment method.
    """
    aeon_pay: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataAeonPay"
    ]
    """
    If this is a `aeon_pay` PaymentMethod, this hash contains details about the AEON Pay payment method.
    """
    affirm: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataAffirm"]
    """
    If this is an `affirm` PaymentMethod, this hash contains details about the Affirm payment method.
    """
    afterpay_clearpay: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataAfterpayClearpay"
    ]
    """
    If this is an `AfterpayClearpay` PaymentMethod, this hash contains details about the AfterpayClearpay payment method.
    """
    alipay: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataAlipay"]
    """
    If this is an `Alipay` PaymentMethod, this hash contains details about the Alipay payment method.
    """
    allow_redisplay: NotRequired[
        "Literal['always', 'limited', 'unspecified']|str"
    ]
    """
    This field indicates whether this payment method can be shown again to its customer in a checkout flow. Stripe products such as Checkout and Elements use this field to determine whether a payment method can be shown as a saved payment method in a checkout flow. The field defaults to `unspecified`.
    """
    alma: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataAlma"]
    """
    If this is an Alma PaymentMethod, this hash contains details about the Alma payment method.
    """
    amazon_pay: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataAmazonPay"
    ]
    """
    If this is an AmazonPay PaymentMethod, this hash contains details about the AmazonPay payment method.
    """
    au_becs_debit: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataAuBecsDebit"
    ]
    """
    If this is an `au_becs_debit` PaymentMethod, this hash contains details about the bank account.
    """
    au_pay: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataAuPay"]
    """
    If this is a `au_pay` PaymentMethod, this hash contains details about the au PAY payment method.
    """
    bacs_debit: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataBacsDebit"
    ]
    """
    If this is a `bacs_debit` PaymentMethod, this hash contains details about the Bacs Direct Debit bank account.
    """
    bancontact: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataBancontact"
    ]
    """
    If this is a `bancontact` PaymentMethod, this hash contains details about the Bancontact payment method.
    """
    billie: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataBillie"]
    """
    If this is a `billie` PaymentMethod, this hash contains details about the Billie payment method.
    """
    billing_details: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataBillingDetails"
    ]
    """
    Billing information associated with the PaymentMethod that may be used or required by particular types of payment methods.
    """
    bizum: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataBizum"]
    """
    If this is a `bizum` PaymentMethod, this hash contains details about the Bizum payment method.
    """
    blik: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataBlik"]
    """
    If this is a `blik` PaymentMethod, this hash contains details about the BLIK payment method.
    """
    boleto: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataBoleto"]
    """
    If this is a `boleto` PaymentMethod, this hash contains details about the Boleto payment method.
    """
    carecredit: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataCarecredit"
    ]
    """
    If this is a `carecredit` PaymentMethod, this hash contains details about the CareCredit payment method.
    """
    cashapp: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataCashapp"
    ]
    """
    If this is a `cashapp` PaymentMethod, this hash contains details about the Cash App Pay payment method.
    """
    crypto: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataCrypto"]
    """
    If this is a Crypto PaymentMethod, this hash contains details about the Crypto payment method.
    """
    customer_balance: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataCustomerBalance"
    ]
    """
    If this is a `customer_balance` PaymentMethod, this hash contains details about the CustomerBalance payment method.
    """
    dbarai: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataDbarai"]
    """
    If this is a `dbarai` PaymentMethod, this hash contains details about the d-Barai payment method.
    """
    eps: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataEps"]
    """
    If this is an `eps` PaymentMethod, this hash contains details about the EPS payment method.
    """
    fpx: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataFpx"]
    """
    If this is an `fpx` PaymentMethod, this hash contains details about the FPX payment method.
    """
    getflex: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataGetflex"
    ]
    """
    If this is a `getflex` PaymentMethod, this hash contains details about the GetFlex payment method.
    """
    gift_card: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataGiftCard"
    ]
    """
    If this is a `gift_card` PaymentMethod, this hash contains details about the gift card payment method.
    """
    giropay: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataGiropay"
    ]
    """
    If this is a `giropay` PaymentMethod, this hash contains details about the Giropay payment method.
    """
    gopay: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataGopay"]
    """
    If this is a Gopay PaymentMethod, this hash contains details about the Gopay payment method.
    """
    grabpay: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataGrabpay"
    ]
    """
    If this is a `grabpay` PaymentMethod, this hash contains details about the GrabPay payment method.
    """
    id_bank_transfer: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataIdBankTransfer"
    ]
    """
    If this is an `IdBankTransfer` PaymentMethod, this hash contains details about the IdBankTransfer payment method.
    """
    ideal: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataIdeal"]
    """
    If this is an `ideal` PaymentMethod, this hash contains details about the iDEAL payment method.
    """
    interac_present: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataInteracPresent"
    ]
    """
    If this is an `interac_present` PaymentMethod, this hash contains details about the Interac Present payment method.
    """
    kakao_pay: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataKakaoPay"
    ]
    """
    If this is a `kakao_pay` PaymentMethod, this hash contains details about the Kakao Pay payment method.
    """
    klarna: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataKlarna"]
    """
    If this is a `klarna` PaymentMethod, this hash contains details about the Klarna payment method.
    """
    konbini: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataKonbini"
    ]
    """
    If this is a `konbini` PaymentMethod, this hash contains details about the Konbini payment method.
    """
    kr_card: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataKrCard"
    ]
    """
    If this is a `kr_card` PaymentMethod, this hash contains details about the Korean Card payment method.
    """
    link: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataLink"]
    """
    If this is an `Link` PaymentMethod, this hash contains details about the Link payment method (Link is also known as Onelink in the UK).
    """
    mb_way: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataMbWay"]
    """
    If this is a MB WAY PaymentMethod, this hash contains details about the MB WAY payment method.
    """
    merpay: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataMerpay"]
    """
    If this is a `merpay` PaymentMethod, this hash contains details about the Merpay payment method.
    """
    metadata: NotRequired["Dict[str, str]|UntypedStripeObject[str]"]
    """
    Set of [key-value pairs](https://docs.stripe.com/api/metadata) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.
    """
    mobilepay: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataMobilepay"
    ]
    """
    If this is a `mobilepay` PaymentMethod, this hash contains details about the MobilePay payment method.
    """
    multibanco: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataMultibanco"
    ]
    """
    If this is a `multibanco` PaymentMethod, this hash contains details about the Multibanco payment method.
    """
    naver_pay: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataNaverPay"
    ]
    """
    If this is a `naver_pay` PaymentMethod, this hash contains details about the Naver Pay payment method.
    """
    nz_bank_account: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataNzBankAccount"
    ]
    """
    If this is an nz_bank_account PaymentMethod, this hash contains details about the nz_bank_account payment method.
    """
    oxxo: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataOxxo"]
    """
    If this is an `oxxo` PaymentMethod, this hash contains details about the OXXO payment method.
    """
    p24: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataP24"]
    """
    If this is a `p24` PaymentMethod, this hash contains details about the P24 payment method.
    """
    pay_by_bank: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataPayByBank"
    ]
    """
    If this is a `pay_by_bank` PaymentMethod, this hash contains details about the PayByBank payment method.
    """
    payco: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataPayco"]
    """
    If this is a `payco` PaymentMethod, this hash contains details about the PAYCO payment method.
    """
    paynow: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataPaynow"]
    """
    If this is a `paynow` PaymentMethod, this hash contains details about the PayNow payment method.
    """
    paypal: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataPaypal"]
    """
    If this is a `paypal` PaymentMethod, this hash contains details about the PayPal payment method.
    """
    paypay: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataPaypay"]
    """
    If this is a `paypay` PaymentMethod, this hash contains details about the PayPay payment method.
    """
    payto: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataPayto"]
    """
    If this is a `payto` PaymentMethod, this hash contains details about the PayTo payment method.
    """
    pix: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataPix"]
    """
    If this is a `pix` PaymentMethod, this hash contains details about the Pix payment method.
    """
    promptpay: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataPromptpay"
    ]
    """
    If this is a `promptpay` PaymentMethod, this hash contains details about the PromptPay payment method.
    """
    qris: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataQris"]
    """
    If this is a `qris` PaymentMethod, this hash contains details about the QRIS payment method.
    """
    radar_options: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataRadarOptions"
    ]
    """
    Options to configure Radar. See [Radar Session](https://docs.stripe.com/radar/radar-session) for more information.
    """
    rakuten_pay: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataRakutenPay"
    ]
    """
    If this is a `rakuten_pay` PaymentMethod, this hash contains details about the Rakuten Pay payment method.
    """
    rechnung: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataRechnung"
    ]
    """
    If this is a `rechnung` PaymentMethod, this hash contains details about the Rechnung payment method.
    """
    revolut_pay: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataRevolutPay"
    ]
    """
    If this is a `revolut_pay` PaymentMethod, this hash contains details about the Revolut Pay payment method.
    """
    samsung_pay: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataSamsungPay"
    ]
    """
    If this is a `samsung_pay` PaymentMethod, this hash contains details about the SamsungPay payment method.
    """
    satispay: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataSatispay"
    ]
    """
    If this is a `satispay` PaymentMethod, this hash contains details about the Satispay payment method.
    """
    scalapay: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataScalapay"
    ]
    """
    If this is a Scalapay PaymentMethod, this hash contains details about the Scalapay payment method.
    """
    sepa_debit: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataSepaDebit"
    ]
    """
    If this is a `sepa_debit` PaymentMethod, this hash contains details about the SEPA debit bank account.
    """
    sequra: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataSequra"]
    """
    If this is a SeQura PaymentMethod, this hash contains details about the SeQura payment method.
    """
    sezzle: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataSezzle"]
    """
    If this is a `sezzle` PaymentMethod, this hash contains details about the Sezzle payment method.
    """
    shared_payment_granted_token: NotRequired[str]
    """
    ID of the SharedPaymentGrantedToken used to confirm this PaymentIntent.
    """
    shopeepay: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataShopeepay"
    ]
    """
    If this is a Shopeepay PaymentMethod, this hash contains details about the Shopeepay payment method.
    """
    sofort: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataSofort"]
    """
    If this is a `sofort` PaymentMethod, this hash contains details about the SOFORT payment method.
    """
    stripe_balance: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataStripeBalance"
    ]
    """
    This hash contains details about the Stripe balance payment method.
    """
    sunbit: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataSunbit"]
    """
    If this is a `sunbit` PaymentMethod, this hash contains details about the Sunbit payment method.
    """
    swish: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataSwish"]
    """
    If this is a `swish` PaymentMethod, this hash contains details about the Swish payment method.
    """
    tamara: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataTamara"]
    """
    If this is a `tamara` PaymentMethod, this hash contains details about the Tamara payment method.
    """
    toss_pay: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataTossPay"
    ]
    """
    If this is a `toss_pay` PaymentMethod, this hash contains details about the Toss Pay payment method.
    """
    twint: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataTwint"]
    """
    If this is a TWINT PaymentMethod, this hash contains details about the TWINT payment method.
    """
    type: Union[
        Literal[
            "acss_debit",
            "aeon_pay",
            "affirm",
            "afterpay_clearpay",
            "alipay",
            "alma",
            "amazon_pay",
            "au_becs_debit",
            "au_pay",
            "bacs_debit",
            "bancontact",
            "billie",
            "bizum",
            "blik",
            "boleto",
            "carecredit",
            "cashapp",
            "crypto",
            "customer_balance",
            "dbarai",
            "eps",
            "fpx",
            "getflex",
            "gift_card",
            "giropay",
            "gopay",
            "grabpay",
            "id_bank_transfer",
            "ideal",
            "kakao_pay",
            "klarna",
            "konbini",
            "kr_card",
            "link",
            "mb_way",
            "merpay",
            "mobilepay",
            "multibanco",
            "naver_pay",
            "nz_bank_account",
            "oxxo",
            "p24",
            "pay_by_bank",
            "payco",
            "paynow",
            "paypal",
            "paypay",
            "payto",
            "pix",
            "promptpay",
            "qris",
            "rakuten_pay",
            "rechnung",
            "revolut_pay",
            "samsung_pay",
            "satispay",
            "scalapay",
            "sepa_debit",
            "sequra",
            "sezzle",
            "shopeepay",
            "sofort",
            "stripe_balance",
            "sunbit",
            "swish",
            "tamara",
            "toss_pay",
            "twint",
            "upi",
            "us_bank_account",
            "vipps",
            "wechat_pay",
            "zip",
        ],
        str,
    ]
    """
    The type of the PaymentMethod. An additional hash is included on the PaymentMethod with a name matching this value. It contains additional information specific to the PaymentMethod type.
    """
    upi: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataUpi"]
    """
    If this is a `upi` PaymentMethod, this hash contains details about the UPI payment method.
    """
    us_bank_account: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataUsBankAccount"
    ]
    """
    If this is an `us_bank_account` PaymentMethod, this hash contains details about the US bank account payment method.
    """
    vipps: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataVipps"]
    """
    If this is a `vipps` PaymentMethod, this hash contains details about the Vipps payment method.
    """
    wechat_pay: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataWechatPay"
    ]
    """
    If this is an `wechat_pay` PaymentMethod, this hash contains details about the wechat_pay payment method.
    """
    zip: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataZip"]
    """
    If this is a `zip` PaymentMethod, this hash contains details about the Zip payment method.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataAcssDebit(TypedDict):
    account_number: str
    """
    Customer's bank account number.
    """
    institution_number: str
    """
    Institution number of the customer's bank.
    """
    transit_number: str
    """
    Transit number of the customer's bank.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataAeonPay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataAffirm(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataAfterpayClearpay(
    TypedDict
):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataAlipay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataAlma(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataAmazonPay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataAuBecsDebit(TypedDict):
    account_number: str
    """
    The account number for the bank account.
    """
    bsb_number: str
    """
    Bank-State-Branch number of the bank account.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataAuPay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataBacsDebit(TypedDict):
    account_number: NotRequired[str]
    """
    Account number of the bank account that the funds will be debited from.
    """
    sort_code: NotRequired[str]
    """
    Sort code of the bank account. (e.g., `10-20-30`)
    """


class ConfirmationTokenCreateParamsPaymentMethodDataBancontact(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataBillie(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataBillingDetails(TypedDict):
    address: NotRequired[
        "Literal['']|ConfirmationTokenCreateParamsPaymentMethodDataBillingDetailsAddress"
    ]
    """
    Billing address.
    """
    email: NotRequired["Literal['']|str"]
    """
    Email address.
    """
    name: NotRequired["Literal['']|str"]
    """
    Full name.
    """
    phone: NotRequired["Literal['']|str"]
    """
    Billing phone number (including extension).
    """
    tax_id: NotRequired[str]
    """
    Taxpayer identification number. Used only for transactions between LATAM buyers and non-LATAM sellers.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataBillingDetailsAddress(
    TypedDict,
):
    city: NotRequired[str]
    """
    City, district, suburb, town, or village.
    """
    country: NotRequired[str]
    """
    Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
    """
    line1: NotRequired[str]
    """
    Address line 1, such as the street, PO Box, or company name.
    """
    line2: NotRequired[str]
    """
    Address line 2, such as the apartment, suite, unit, or building.
    """
    postal_code: NotRequired[str]
    """
    ZIP or postal code.
    """
    state: NotRequired[str]
    """
    State, county, province, or region ([ISO 3166-2](https://en.wikipedia.org/wiki/ISO_3166-2)).
    """


class ConfirmationTokenCreateParamsPaymentMethodDataBizum(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataBlik(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataBoleto(TypedDict):
    tax_id: str
    """
    The tax ID of the customer (CPF for individual consumers or CNPJ for businesses consumers)
    """


class ConfirmationTokenCreateParamsPaymentMethodDataCarecredit(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataCashapp(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataCrypto(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataCustomerBalance(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataDbarai(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataEps(TypedDict):
    bank: NotRequired[
        "Literal['arzte_und_apotheker_bank', 'austrian_anadi_bank_ag', 'bank_austria', 'bankhaus_carl_spangler', 'bankhaus_schelhammer_und_schattera_ag', 'bawag_psk_ag', 'bks_bank_ag', 'brull_kallmus_bank_ag', 'btv_vier_lander_bank', 'capital_bank_grawe_gruppe_ag', 'deutsche_bank_ag', 'dolomitenbank', 'easybank_ag', 'erste_bank_und_sparkassen', 'hypo_alpeadriabank_international_ag', 'hypo_bank_burgenland_aktiengesellschaft', 'hypo_noe_lb_fur_niederosterreich_u_wien', 'hypo_oberosterreich_salzburg_steiermark', 'hypo_tirol_bank_ag', 'hypo_vorarlberg_bank_ag', 'marchfelder_bank', 'oberbank_ag', 'raiffeisen_bankengruppe_osterreich', 'schoellerbank_ag', 'sparda_bank_wien', 'volksbank_gruppe', 'volkskreditbank_ag', 'vr_bank_braunau']|str"
    ]
    """
    The customer's bank.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataFpx(TypedDict):
    account_holder_type: NotRequired["Literal['company', 'individual']|str"]
    """
    Account holder type for FPX transaction
    """
    bank: Union[
        Literal[
            "affin_bank",
            "agrobank",
            "alliance_bank",
            "ambank",
            "bank_islam",
            "bank_muamalat",
            "bank_of_china",
            "bank_rakyat",
            "bnp_paribas",
            "bsn",
            "cimb",
            "citibank",
            "deutsche_bank",
            "hong_leong_bank",
            "hsbc",
            "kfh",
            "maybank2e",
            "maybank2u",
            "mbsb_bank",
            "ocbc",
            "pb_enterprise",
            "public_bank",
            "rhb",
            "standard_chartered",
            "uob",
        ],
        str,
    ]
    """
    The customer's bank.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataGetflex(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataGiftCard(TypedDict):
    gift_card: str
    """
    The gift card ID to redeem
    """


class ConfirmationTokenCreateParamsPaymentMethodDataGiropay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataGopay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataGrabpay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataIdBankTransfer(TypedDict):
    bank: NotRequired[
        "Literal['bca', 'bni', 'bri', 'cimb', 'mandiri', 'permata']|str"
    ]
    """
    Bank where the account is held.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataIdeal(TypedDict):
    bank: NotRequired[
        "Literal['abn_amro', 'adyen', 'asn_bank', 'bunq', 'buut', 'finom', 'handelsbanken', 'ing', 'knab', 'mollie', 'moneyou', 'n26', 'nn', 'rabobank', 'regiobank', 'revolut', 'sns_bank', 'triodos_bank', 'van_lanschot', 'yoursafe']|str"
    ]
    """
    The customer's bank. Only use this parameter for existing customers. Don't use it for new customers.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataInteracPresent(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataKakaoPay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataKlarna(TypedDict):
    dob: NotRequired["ConfirmationTokenCreateParamsPaymentMethodDataKlarnaDob"]
    """
    Customer's date of birth
    """


class ConfirmationTokenCreateParamsPaymentMethodDataKlarnaDob(TypedDict):
    day: int
    """
    The day of birth, between 1 and 31.
    """
    month: int
    """
    The month of birth, between 1 and 12.
    """
    year: int
    """
    The four-digit year of birth.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataKonbini(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataKrCard(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataLink(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataMbWay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataMerpay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataMobilepay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataMultibanco(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataNaverPay(TypedDict):
    funding: NotRequired["Literal['card', 'points']|str"]
    """
    Whether to use Naver Pay points or a card to fund this transaction. If not provided, this defaults to `card`.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataNzBankAccount(TypedDict):
    account_holder_name: NotRequired[str]
    """
    The name on the bank account. Only required if the account holder name is different from the name of the authorized signatory collected in the PaymentMethod's billing details.
    """
    account_number: str
    """
    The account number for the bank account.
    """
    bank_code: str
    """
    The numeric code for the bank account's bank.
    """
    branch_code: str
    """
    The numeric code for the bank account's bank branch.
    """
    reference: NotRequired[str]
    suffix: str
    """
    The suffix of the bank account number.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataOxxo(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataP24(TypedDict):
    bank: NotRequired[
        "Literal['alior_bank', 'bank_millennium', 'bank_nowy_bfg_sa', 'bank_pekao_sa', 'banki_spbdzielcze', 'blik', 'bnp_paribas', 'boz', 'citi_handlowy', 'credit_agricole', 'envelobank', 'etransfer_pocztowy24', 'getin_bank', 'ideabank', 'ing', 'inteligo', 'mbank_mtransfer', 'nest_przelew', 'noble_pay', 'pbac_z_ipko', 'plus_bank', 'santander_przelew24', 'tmobile_usbugi_bankowe', 'toyota_bank', 'velobank', 'volkswagen_bank']|str"
    ]
    """
    The customer's bank.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataPayByBank(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataPayco(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataPaynow(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataPaypal(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataPaypay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataPayto(TypedDict):
    account_number: NotRequired[str]
    """
    The account number for the bank account.
    """
    bsb_number: NotRequired[str]
    """
    Bank-State-Branch number of the bank account.
    """
    pay_id: NotRequired[str]
    """
    The PayID alias for the bank account.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataPix(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataPromptpay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataQris(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataRadarOptions(TypedDict):
    session: NotRequired[str]
    """
    A [Radar Session](https://docs.stripe.com/radar/radar-session) is a snapshot of the browser metadata and device details that help Radar make more accurate predictions on your payments.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataRakutenPay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataRechnung(TypedDict):
    dob: "ConfirmationTokenCreateParamsPaymentMethodDataRechnungDob"
    """
    Customer's date of birth
    """


class ConfirmationTokenCreateParamsPaymentMethodDataRechnungDob(TypedDict):
    day: int
    """
    The day of birth, between 1 and 31.
    """
    month: int
    """
    The month of birth, between 1 and 12.
    """
    year: int
    """
    The four-digit year of birth.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataRevolutPay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataSamsungPay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataSatispay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataScalapay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataSepaDebit(TypedDict):
    iban: str
    """
    IBAN of the bank account.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataSequra(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataSezzle(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataShopeepay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataSofort(TypedDict):
    country: Union[Literal["AT", "BE", "DE", "ES", "IT", "NL"], str]
    """
    Two-letter ISO code representing the country the bank account is located in.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataStripeBalance(TypedDict):
    account: NotRequired[str]
    """
    The connected account ID whose Stripe balance to use as the source of payment
    """


class ConfirmationTokenCreateParamsPaymentMethodDataSunbit(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataSwish(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataTamara(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataTossPay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataTwint(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataUpi(TypedDict):
    mandate_options: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataUpiMandateOptions"
    ]
    """
    Configuration options for setting up an eMandate
    """


class ConfirmationTokenCreateParamsPaymentMethodDataUpiMandateOptions(
    TypedDict,
):
    amount: NotRequired[int]
    """
    Amount to be charged for future payments.
    """
    amount_type: NotRequired["Literal['fixed', 'maximum']|str"]
    """
    One of `fixed` or `maximum`. If `fixed`, the `amount` param refers to the exact amount to be charged in future payments. If `maximum`, the amount charged can be up to the value passed for the `amount` param.
    """
    description: NotRequired[str]
    """
    A description of the mandate or subscription that is meant to be displayed to the customer.
    """
    end_date: NotRequired[int]
    """
    End date of the mandate or subscription.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataUsBankAccount(TypedDict):
    account_holder_type: NotRequired["Literal['company', 'individual']|str"]
    """
    Account holder type: individual or company.
    """
    account_number: NotRequired[str]
    """
    Account number of the bank account.
    """
    account_type: NotRequired["Literal['checking', 'savings']|str"]
    """
    Account type: checkings or savings. Defaults to checking if omitted.
    """
    external_token: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodDataUsBankAccountExternalToken"
    ]
    """
    An external token used to create a payment method.
    """
    financial_connections_account: NotRequired[str]
    """
    The ID of a Financial Connections Account to use as a payment method.
    """
    routing_number: NotRequired[str]
    """
    Routing number of the bank account.
    """
    token: NotRequired[str]
    """
    The ID of a bank account [Token](https://docs.stripe.com/api/tokens/object) to use as a payment method.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataUsBankAccountExternalToken(
    TypedDict,
):
    plaid_processor_token: NotRequired[str]
    """
    The Plaid processor token to use for this bank account.
    """
    type: Union[Literal["plaid_processor_token"], str]
    """
    The type of external token.
    """


class ConfirmationTokenCreateParamsPaymentMethodDataVipps(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataWechatPay(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodDataZip(TypedDict):
    pass


class ConfirmationTokenCreateParamsPaymentMethodOptions(TypedDict):
    card: NotRequired["ConfirmationTokenCreateParamsPaymentMethodOptionsCard"]
    """
    Configuration for any card payments confirmed using this ConfirmationToken.
    """


class ConfirmationTokenCreateParamsPaymentMethodOptionsCard(TypedDict):
    installments: NotRequired[
        "ConfirmationTokenCreateParamsPaymentMethodOptionsCardInstallments"
    ]
    """
    Installment configuration for payments confirmed using this ConfirmationToken.
    """


class ConfirmationTokenCreateParamsPaymentMethodOptionsCardInstallments(
    TypedDict,
):
    plan: (
        "ConfirmationTokenCreateParamsPaymentMethodOptionsCardInstallmentsPlan"
    )
    """
    The selected installment plan to use for this payment attempt.
    This parameter can only be provided during confirmation.
    """


class ConfirmationTokenCreateParamsPaymentMethodOptionsCardInstallmentsPlan(
    TypedDict,
):
    count: NotRequired[int]
    """
    For `fixed_count` installment plans, this is required. It represents the number of installment payments your customer will make to their credit card.
    """
    interval: NotRequired[Literal["month"]]
    """
    For `fixed_count` installment plans, this is required. It represents the interval between installment payments your customer will make to their credit card.
    One of `month`.
    """
    type: Union[Literal["bonus", "fixed_count", "revolving"], str]
    """
    Type of installment plan, one of `fixed_count`, `bonus`, or `revolving`.
    """


class ConfirmationTokenCreateParamsShipping(TypedDict):
    address: "ConfirmationTokenCreateParamsShippingAddress"
    """
    Shipping address
    """
    name: str
    """
    Recipient name.
    """
    phone: NotRequired["Literal['']|str"]
    """
    Recipient phone (including extension)
    """


class ConfirmationTokenCreateParamsShippingAddress(TypedDict):
    city: NotRequired[str]
    """
    City, district, suburb, town, or village.
    """
    country: NotRequired[str]
    """
    Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
    """
    line1: NotRequired[str]
    """
    Address line 1, such as the street, PO Box, or company name.
    """
    line2: NotRequired[str]
    """
    Address line 2, such as the apartment, suite, unit, or building.
    """
    postal_code: NotRequired[str]
    """
    ZIP or postal code.
    """
    state: NotRequired[str]
    """
    State, county, province, or region ([ISO 3166-2](https://en.wikipedia.org/wiki/ISO_3166-2)).
    """

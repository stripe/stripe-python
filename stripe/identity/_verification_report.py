# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._expandable_field import ExpandableField
from stripe._list_object import ListObject
from stripe._listable_api_resource import ListableAPIResource
from stripe._stripe_object import StripeObject
from typing import ClassVar, List, Optional, Union
from typing_extensions import Literal, Unpack, TYPE_CHECKING

if TYPE_CHECKING:
    from stripe.identity._blocklist_entry import BlocklistEntry
    from stripe.params.identity._verification_report_list_params import (
        VerificationReportListParams,
    )
    from stripe.params.identity._verification_report_retrieve_params import (
        VerificationReportRetrieveParams,
    )


class VerificationReport(ListableAPIResource["VerificationReport"]):
    """
    A VerificationReport is the result of an attempt to collect and verify data from a user.
    The collection of verification checks performed is determined from the `type` and `options`
    parameters used. You can find the result of each verification check performed in the
    appropriate sub-resource: `document`, `id_number`, `selfie`.

    Each VerificationReport contains a copy of any data collected by the user as well as
    reference IDs which can be used to access collected images through the [FileUpload](https://docs.stripe.com/api/files)
    API. To configure and create VerificationReports, use the
    [VerificationSession](https://docs.stripe.com/api/identity/verification_sessions) API.

    Related guide: [Accessing verification results](https://docs.stripe.com/identity/verification-sessions#results).
    """

    OBJECT_NAME: ClassVar[Literal["identity.verification_report"]] = (
        "identity.verification_report"
    )

    class Document(StripeObject):
        class Address(StripeObject):
            city: Optional[str]
            """
            City, district, suburb, town, or village.
            """
            country: Optional[str]
            """
            Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
            """
            line1: Optional[str]
            """
            Address line 1, such as the street, PO Box, or company name.
            """
            line2: Optional[str]
            """
            Address line 2, such as the apartment, suite, unit, or building.
            """
            postal_code: Optional[str]
            """
            ZIP or postal code.
            """
            state: Optional[str]
            """
            State, county, province, or region ([ISO 3166-2](https://en.wikipedia.org/wiki/ISO_3166-2)).
            """

        class Dob(StripeObject):
            day: Optional[int]
            """
            Numerical day between 1 and 31.
            """
            month: Optional[int]
            """
            Numerical month between 1 and 12.
            """
            year: Optional[int]
            """
            The four-digit year.
            """

        class Error(StripeObject):
            code: Optional[
                Union[
                    Literal[
                        "document_expired",
                        "document_type_not_supported",
                        "document_unverified_other",
                    ],
                    str,
                ]
            ]
            """
            A short machine-readable string giving the reason for the verification failure.
            """
            reason: Optional[str]
            """
            A human-readable message giving the reason for the failure. These messages can be shown to your users.
            """

        class ExpirationDate(StripeObject):
            day: Optional[int]
            """
            Numerical day between 1 and 31.
            """
            month: Optional[int]
            """
            Numerical month between 1 and 12.
            """
            year: Optional[int]
            """
            The four-digit year.
            """

        class IssuedDate(StripeObject):
            day: Optional[int]
            """
            Numerical day between 1 and 31.
            """
            month: Optional[int]
            """
            Numerical month between 1 and 12.
            """
            year: Optional[int]
            """
            The four-digit year.
            """

        address: Optional[Address]
        """
        Address as it appears in the document.
        """
        blocked_by_entry: Optional[ExpandableField["BlocklistEntry"]]
        """
        If document was not verified due to extracted data being on the blocklist, this is the token of the BlocklistEntry that blocked it
        """
        dob: Optional[Dob]
        """
        Date of birth as it appears in the document.
        """
        error: Optional[Error]
        """
        Details on the verification error. Present when status is `unverified`.
        """
        expiration_date: Optional[ExpirationDate]
        """
        Expiration date of the document.
        """
        files: Optional[List[str]]
        """
        Array of [File](https://docs.stripe.com/api/files) ids containing images for this document.
        """
        first_name: Optional[str]
        """
        First name as it appears in the document.
        """
        issued_date: Optional[IssuedDate]
        """
        Issued date of the document.
        """
        issuing_country: Optional[str]
        """
        Issuing country of the document.
        """
        last_name: Optional[str]
        """
        Last name as it appears in the document.
        """
        number: Optional[str]
        """
        Document ID number.
        """
        sex: Optional[
            Union[Literal["[redacted]", "female", "male", "unknown"], str]
        ]
        """
        Sex of the person in the document.
        """
        status: Union[Literal["unverified", "verified"], str]
        """
        Status of this `document` check.
        """
        type: Optional[
            Union[Literal["driving_license", "id_card", "passport"], str]
        ]
        """
        Type of the document.
        """
        unparsed_place_of_birth: Optional[str]
        """
        Place of birth as it appears in the document.
        """
        unparsed_sex: Optional[str]
        """
        Sex as it appears in the document.
        """
        _inner_class_types = {
            "address": Address,
            "dob": Dob,
            "error": Error,
            "expiration_date": ExpirationDate,
            "issued_date": IssuedDate,
        }

    class Email(StripeObject):
        class Error(StripeObject):
            code: Optional[
                Union[
                    Literal[
                        "email_address_mismatch",
                        "email_name_mismatch",
                        "email_ownership_unverified",
                        "email_phone_mismatch",
                        "email_short_tenure",
                        "email_unverified_other",
                        "email_verification_declined",
                    ],
                    str,
                ]
            ]
            """
            A short machine-readable string giving the reason for the verification failure.
            """
            reason: Optional[str]
            """
            A human-readable message giving the reason for the failure. These messages can be shown to your users.
            """

        address_match_confidence: Optional[
            Union[Literal["highest", "low", "normal", "unknown"], str]
        ]
        """
        Confidence that the provided address matches the email records.
        """
        domain_country: Optional[str]
        """
        Two-letter country code of the email domain's country.
        """
        email: Optional[str]
        """
        Email to be verified.
        """
        email_exists_confidence: Optional[
            Union[Literal["highest", "low", "normal", "unknown"], str]
        ]
        """
        Confidence that the email address exists.
        """
        error: Optional[Error]
        """
        Details on the verification error. Present when status is `unverified`.
        """
        name_match_confidence: Optional[
            Union[Literal["highest", "low", "normal", "unknown"], str]
        ]
        """
        Confidence that the provided name matches the email records.
        """
        observed_domain_tenure_days: Optional[float]
        """
        The observed number of days the email domain has existed.
        """
        observed_email_tenure_days: Optional[float]
        """
        The observed number of days the email address has existed.
        """
        ownership_verified: Optional[bool]
        """
        Whether ownership of the email address has been verified.
        """
        phone_match_confidence: Optional[
            Union[Literal["highest", "low", "normal", "unknown"], str]
        ]
        """
        Confidence that the provided phone matches the email records.
        """
        status: Union[Literal["unverified", "verified"], str]
        """
        Status of this `email` check.
        """
        _inner_class_types = {"error": Error}

    class IdNumber(StripeObject):
        class Dob(StripeObject):
            day: Optional[int]
            """
            Numerical day between 1 and 31.
            """
            month: Optional[int]
            """
            Numerical month between 1 and 12.
            """
            year: Optional[int]
            """
            The four-digit year.
            """

        class Error(StripeObject):
            code: Optional[
                Union[
                    Literal[
                        "id_number_insufficient_document_data",
                        "id_number_mismatch",
                        "id_number_unverified_other",
                    ],
                    str,
                ]
            ]
            """
            A short machine-readable string giving the reason for the verification failure.
            """
            reason: Optional[str]
            """
            A human-readable message giving the reason for the failure. These messages can be shown to your users.
            """

        dob: Optional[Dob]
        """
        Date of birth.
        """
        error: Optional[Error]
        """
        Details on the verification error. Present when status is `unverified`.
        """
        first_name: Optional[str]
        """
        First name.
        """
        id_number: Optional[str]
        """
        ID number. When `id_number_type` is `us_ssn`, only the last 4 digits are present.
        """
        id_number_type: Optional[
            Union[Literal["br_cpf", "sg_nric", "us_ssn"], str]
        ]
        """
        Type of ID number.
        """
        last_name: Optional[str]
        """
        Last name.
        """
        status: Union[Literal["unverified", "verified"], str]
        """
        Status of this `id_number` check.
        """
        _inner_class_types = {"dob": Dob, "error": Error}

    class Options(StripeObject):
        class Document(StripeObject):
            allowed_types: Optional[
                List[
                    Union[
                        Literal["driving_license", "id_card", "passport"], str
                    ]
                ]
            ]
            """
            Array of strings of allowed identity document types. If the provided identity document isn't one of the allowed types, the verification check will fail with a document_type_not_allowed error code.
            """
            require_id_number: Optional[bool]
            """
            Collect an ID number and perform an [ID number check](https://docs.stripe.com/identity/verification-checks?type=id-number) with the document's extracted name and date of birth.
            """
            require_live_capture: Optional[bool]
            """
            Disable image uploads, identity document images have to be captured using the device's camera.
            """
            require_matching_selfie: Optional[bool]
            """
            Capture a face image and perform a [selfie check](https://docs.stripe.com/identity/verification-checks?type=selfie) comparing a photo ID and a picture of your user's face. [Learn more](https://docs.stripe.com/identity/selfie).
            """

        class IdNumber(StripeObject):
            pass

        document: Optional[Document]
        id_number: Optional[IdNumber]
        _inner_class_types = {"document": Document, "id_number": IdNumber}

    class Phone(StripeObject):
        class Error(StripeObject):
            code: Optional[
                Union[
                    Literal[
                        "phone_address_mismatch",
                        "phone_invalid",
                        "phone_invalid_line_type",
                        "phone_name_mismatch",
                        "phone_ownership_unverified",
                        "phone_short_tenure",
                        "phone_unsupported_country",
                        "phone_unverified_other",
                        "phone_verification_declined",
                    ],
                    str,
                ]
            ]
            """
            A short machine-readable string giving the reason for the verification failure.
            """
            reason: Optional[str]
            """
            A human-readable message giving the reason for the failure. These messages can be shown to your users.
            """

        address_match_confidence: Optional[
            Union[Literal["highest", "low", "normal", "unknown"], str]
        ]
        """
        Confidence that the provided address matches the phone records.
        """
        carrier: Optional[str]
        """
        The phone carrier.
        """
        error: Optional[Error]
        """
        Details on the verification error. Present when status is `unverified`.
        """
        line_type: Optional[Union[Literal["landline", "mobile", "voip"], str]]
        """
        The type of phone line.
        """
        name_match_confidence: Optional[
            Union[Literal["highest", "low", "normal", "unknown"], str]
        ]
        """
        Confidence that the provided name matches the phone records.
        """
        observed_phone_tenure_days: Optional[float]
        """
        The observed number of days the person has owned the phone number.
        """
        ownership_verified: Optional[bool]
        """
        Whether ownership of the phone number has been verified.
        """
        phone: Optional[str]
        """
        Phone to be verified.
        """
        status: Union[Literal["unverified", "verified"], str]
        """
        Status of this `phone` check.
        """
        _inner_class_types = {"error": Error}

    class Selfie(StripeObject):
        class Error(StripeObject):
            code: Optional[
                Union[
                    Literal[
                        "selfie_document_missing_photo",
                        "selfie_face_mismatch",
                        "selfie_manipulated",
                        "selfie_unverified_other",
                    ],
                    str,
                ]
            ]
            """
            A short machine-readable string giving the reason for the verification failure.
            """
            reason: Optional[str]
            """
            A human-readable message giving the reason for the failure. These messages can be shown to your users.
            """

        blocked_by_entry: Optional[ExpandableField["BlocklistEntry"]]
        """
        If selfie was not verified due to being on the blocklist, this is the token of the BlocklistEntry that blocked it
        """
        document: Optional[str]
        """
        ID of the [File](https://docs.stripe.com/api/files) holding the image of the identity document used in this check.
        """
        error: Optional[Error]
        """
        Details on the verification error. Present when status is `unverified`.
        """
        selfie: Optional[str]
        """
        ID of the [File](https://docs.stripe.com/api/files) holding the image of the selfie used in this check.
        """
        status: Union[Literal["unverified", "verified"], str]
        """
        Status of this `selfie` check.
        """
        _inner_class_types = {"error": Error}

    class Signals(StripeObject):
        class FraudulentDocument(StripeObject):
            class Indicator(StripeObject):
                explanation: str
                """
                A brief explanation of how this indicator contributed to the risk level.
                """
                impact: Union[
                    Literal[
                        "decrease",
                        "neutral",
                        "slight_increase",
                        "strong_increase",
                    ],
                    str,
                ]
                """
                The effect this indicator had on the overall risk level.
                """
                indicator: Union[
                    Literal[
                        "dob_mismatch",
                        "forged_document",
                        "name_mismatch",
                        "other",
                        "presentation_attack",
                    ],
                    str,
                ]
                """
                The name of the specific indicator used in the risk assessment.
                """

            indicators: List[Indicator]
            """
            Array of objects representing individual factors that contributed to the calculated risk level.
            """
            risk_level: Union[
                Literal[
                    "elevated",
                    "highest",
                    "low",
                    "normal",
                    "not_assessed",
                    "unknown",
                ],
                str,
            ]
            """
            Categorical assessment of the document risk.
            """
            _inner_class_types = {"indicators": Indicator}

        class FraudulentEmail(StripeObject):
            class Indicator(StripeObject):
                explanation: str
                """
                A brief explanation of how this indicator contributed to the risk level
                """
                impact: Union[
                    Literal[
                        "decrease",
                        "neutral",
                        "slight_increase",
                        "strong_increase",
                    ],
                    str,
                ]
                """
                The effect this indicator had on the overall risk level.
                """
                indicator: Union[
                    Literal[
                        "address_mismatch",
                        "domain_reputation",
                        "domain_tenure",
                        "email_reputation",
                        "email_tenure",
                        "gibberish_email",
                        "invalid_email",
                        "name_mismatch",
                        "other",
                        "phone_mismatch",
                    ],
                    str,
                ]
                """
                The name of the specific indicator used in the risk assessment.
                """

            indicators: List[Indicator]
            """
            Array of objects representing individual factors that contributed to the calculated risk level.
            """
            risk_level: Union[
                Literal[
                    "elevated",
                    "highest",
                    "low",
                    "normal",
                    "not_assessed",
                    "unknown",
                ],
                str,
            ]
            """
            Categorical assessment of the email risk.
            """
            _inner_class_types = {"indicators": Indicator}

        class FraudulentPerson(StripeObject):
            class Indicator(StripeObject):
                explanation: str
                """
                A brief explanation of how this indicator contributed to the risk level
                """
                impact: Union[
                    Literal[
                        "decrease",
                        "neutral",
                        "slight_increase",
                        "strong_increase",
                    ],
                    str,
                ]
                """
                The effect this indicator had on the overall risk level.
                """
                indicator: Union[
                    Literal[
                        "fraudulent_person_match",
                        "no_transaction_match",
                        "other",
                    ],
                    str,
                ]
                """
                The name of the specific indicator used in the risk assessment.
                """

            indicators: List[Indicator]
            """
            Array of objects representing individual factors that contributed to the calculated risk level.
            """
            risk_level: Union[
                Literal[
                    "elevated",
                    "highest",
                    "low",
                    "normal",
                    "not_assessed",
                    "unknown",
                ],
                str,
            ]
            """
            Categorical assessment of the fraudulent person risk.
            """
            _inner_class_types = {"indicators": Indicator}

        class FraudulentPhone(StripeObject):
            class Indicator(StripeObject):
                explanation: str
                """
                A brief explanation of how this indicator contributed to the risk level
                """
                impact: Union[
                    Literal[
                        "decrease",
                        "neutral",
                        "slight_increase",
                        "strong_increase",
                    ],
                    str,
                ]
                """
                The effect this indicator had on the overall risk level.
                """
                indicator: Union[
                    Literal[
                        "address_mismatch",
                        "carrier_reputation",
                        "line_type",
                        "name_mismatch",
                        "other",
                        "phone_reputation",
                        "phone_tenure",
                        "phone_velocity",
                    ],
                    str,
                ]
                """
                The name of the specific indicator used in the risk assessment.
                """

            indicators: List[Indicator]
            """
            Array of objects representing individual factors that contributed to the calculated risk level.
            """
            risk_level: Union[
                Literal[
                    "elevated",
                    "highest",
                    "low",
                    "normal",
                    "not_assessed",
                    "unknown",
                ],
                str,
            ]
            """
            Categorical assessment of the phone risk.
            """
            _inner_class_types = {"indicators": Indicator}

        class FraudulentSelfie(StripeObject):
            class Indicator(StripeObject):
                explanation: str
                """
                A brief explanation of how this indicator contributed to the risk level.
                """
                impact: Union[
                    Literal[
                        "decrease",
                        "neutral",
                        "slight_increase",
                        "strong_increase",
                    ],
                    str,
                ]
                """
                The effect this indicator had on the overall risk level.
                """
                indicator: Union[
                    Literal[
                        "duplicate_selfie",
                        "duplicate_selfie_mismatched_data",
                        "face_mismatch",
                        "other",
                        "presentation_attack",
                    ],
                    str,
                ]
                """
                The name of the specific indicator used in the risk assessment.
                """

            indicators: List[Indicator]
            """
            Array of objects representing individual factors that contributed to the calculated risk level.
            """
            risk_level: Union[
                Literal[
                    "elevated",
                    "highest",
                    "low",
                    "normal",
                    "not_assessed",
                    "unknown",
                ],
                str,
            ]
            """
            Categorical assessment of the selfie risk.
            """
            _inner_class_types = {"indicators": Indicator}

        class SuspiciousBehavior(StripeObject):
            class Indicator(StripeObject):
                explanation: str
                """
                A brief explanation of how this indicator contributed to the risk level.
                """
                impact: Union[
                    Literal[
                        "decrease",
                        "neutral",
                        "slight_increase",
                        "strong_increase",
                    ],
                    str,
                ]
                """
                The effect this indicator had on the overall risk level.
                """
                indicator: Union[Literal["geolocation", "other"], str]
                """
                The name of the specific indicator used in the risk assessment.
                """

            indicators: List[Indicator]
            """
            Array of objects representing individual factors that contributed to the calculated risk level.
            """
            risk_level: Union[
                Literal[
                    "elevated",
                    "highest",
                    "low",
                    "normal",
                    "not_assessed",
                    "unknown",
                ],
                str,
            ]
            """
            Categorical assessment of the behavior risk.
            """
            _inner_class_types = {"indicators": Indicator}

        fraudulent_document: Optional[FraudulentDocument]
        fraudulent_email: Optional[FraudulentEmail]
        fraudulent_person: Optional[FraudulentPerson]
        fraudulent_phone: Optional[FraudulentPhone]
        fraudulent_selfie: Optional[FraudulentSelfie]
        suspicious_behavior: Optional[SuspiciousBehavior]
        _inner_class_types = {
            "fraudulent_document": FraudulentDocument,
            "fraudulent_email": FraudulentEmail,
            "fraudulent_person": FraudulentPerson,
            "fraudulent_phone": FraudulentPhone,
            "fraudulent_selfie": FraudulentSelfie,
            "suspicious_behavior": SuspiciousBehavior,
        }

    client_reference_id: Optional[str]
    """
    A string to reference this user. This can be a customer ID, a session ID, or similar, and can be used to reconcile this verification with your internal systems.
    """
    created: int
    """
    Time at which the object was created. Measured in seconds since the Unix epoch.
    """
    document: Optional[Document]
    """
    Result from a document check
    """
    email: Optional[Email]
    """
    Result from a email check
    """
    id: str
    """
    Unique identifier for the object.
    """
    id_number: Optional[IdNumber]
    """
    Result from an id_number check
    """
    livemode: bool
    """
    If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.
    """
    object: Literal["identity.verification_report"]
    """
    String representing the object's type. Objects of the same type share the same value.
    """
    options: Optional[Options]
    phone: Optional[Phone]
    """
    Result from a phone check
    """
    selfie: Optional[Selfie]
    """
    Result from a selfie check
    """
    signals: Optional[Signals]
    type: Union[Literal["document", "id_number", "verification_flow"], str]
    """
    Type of report.
    """
    verification_flow: Optional[str]
    """
    The configuration token of a verification flow from the dashboard.
    """
    verification_session: Optional[str]
    """
    ID of the VerificationSession that created this report.
    """

    @classmethod
    def list(
        cls, **params: Unpack["VerificationReportListParams"]
    ) -> ListObject["VerificationReport"]:
        """
        List all verification reports.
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
        cls, **params: Unpack["VerificationReportListParams"]
    ) -> ListObject["VerificationReport"]:
        """
        List all verification reports.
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
        cls, id: str, **params: Unpack["VerificationReportRetrieveParams"]
    ) -> "VerificationReport":
        """
        Retrieves an existing VerificationReport
        """
        instance = cls(id, **params)
        instance.refresh()
        return instance

    @classmethod
    async def retrieve_async(
        cls, id: str, **params: Unpack["VerificationReportRetrieveParams"]
    ) -> "VerificationReport":
        """
        Retrieves an existing VerificationReport
        """
        instance = cls(id, **params)
        await instance.refresh_async()
        return instance

    _inner_class_types = {
        "document": Document,
        "email": Email,
        "id_number": IdNumber,
        "options": Options,
        "phone": Phone,
        "selfie": Selfie,
        "signals": Signals,
    }

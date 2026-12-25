import functools
import hmac
import logging
import sys
import os
import re

from stripe._api_mode import ApiMode

from urllib.parse import quote_plus, unquote, urlsplit, urlunsplit

from typing_extensions import Type, TYPE_CHECKING
from typing import (
    TypeVar,
    Union,
    overload,
    Dict,
    List,
    cast,
    Any,
    Optional,
    Mapping,
)


# Used for global variables
import stripe  # noqa: IMP101

if TYPE_CHECKING:
    from stripe._stripe_response import StripeResponse
    from stripe._stripe_object import StripeObject
    from stripe._api_requestor import _APIRequestor

STRIPE_LOG = os.environ.get("STRIPE_LOG")

logger: logging.Logger = logging.getLogger("stripe")


def is_appengine_dev():
    return "APPENGINE_RUNTIME" in os.environ and "Dev" in os.environ.get(
        "SERVER_SOFTWARE", ""
    )


def _console_log_level():
    if stripe.log in ["debug", "info"]:
        return stripe.log
    elif STRIPE_LOG in ["debug", "info"]:
        return STRIPE_LOG
    else:
        return None


def get_header(headers: Mapping[str, str], name: str) -> Optional[str]:
    """
    Looks up a response header whatever case its name is stored in. Some
    HTTP clients return case-insensitive mappings, while others return plain
    dicts with lower-cased names.
    """
    for key in (name, name.lower()):
        if key in headers:
            return headers[key]
    return None


def log_debug(message, **params):
    msg = logfmt(dict(message=message, **params))
    if _console_log_level() == "debug":
        print(msg, file=sys.stderr)
    logger.debug(msg)


def log_info(message, **params):
    msg = logfmt(dict(message=message, **params))
    if _console_log_level() in ["debug", "info"]:
        print(msg, file=sys.stderr)
    logger.info(msg)


def url_without_query(url: str) -> str:
    """
    Returns the URL without its query string or fragment, for logging. GET
    params, which can include credentials such as a PaymentIntent's
    client_secret, are sent in the query string.
    """
    scheme, netloc, path, _, _ = urlsplit(url)
    return urlunsplit((scheme, netloc, path, "", ""))


def _test_or_live_environment():
    if stripe.api_key is None:
        return
    match = re.match(r"sk_(live|test)_", stripe.api_key)
    if match is None:
        return
    return match.groups()[0]


def dashboard_link(request_id):
    return "https://dashboard.stripe.com/{env}/logs/{reqid}".format(
        env=_test_or_live_environment() or "test", reqid=request_id
    )


def logfmt(props):
    def fmt(key, val):
        # Handle case where val is a bytes or bytesarray
        if hasattr(val, "decode"):
            val = val.decode("utf-8")
        # Check if val is already a string to avoid re-encoding into
        # ascii. Since the code is sent through 2to3, we can't just
        # use unicode(val, encoding='utf8') since it will be
        # translated incorrectly.
        if not isinstance(val, str):
            val = str(val)
        if re.search(r"\s", val):
            val = repr(val)
        # key should already be a string
        if re.search(r"\s", key):
            key = repr(key)
        return "{key}={val}".format(key=key, val=val)

    return " ".join([fmt(key, val) for key, val in sorted(props.items())])


# Borrowed from Django's source code
if hasattr(hmac, "compare_digest"):
    # Prefer the stdlib implementation, when available.
    def secure_compare(val1, val2):
        try:
            return hmac.compare_digest(val1, val2)
        except TypeError:
            if isinstance(val1, str) and isinstance(val2, str):
                return hmac.compare_digest(
                    val1.encode("utf-8", "surrogatepass"),
                    val2.encode("utf-8", "surrogatepass"),
                )
            raise

else:

    def secure_compare(val1, val2):
        """
        Returns True if the two strings are equal, False otherwise.
        The time taken is independent of the number of characters that match.
        For the sake of simplicity, this function executes in constant time
        only when the two strings have the same length. It short-circuits when
        they have different lengths.
        """
        if len(val1) != len(val2):
            return False
        result = 0
        if isinstance(val1, bytes) and isinstance(val2, bytes):
            for x, y in zip(val1, val2):
                result |= x ^ y
        else:
            for x, y in zip(val1, val2):
                result |= ord(cast(str, x)) ^ ord(cast(str, y))
        return result == 0


Resp = Union["StripeResponse", Dict[str, Any], List["Resp"]]


@overload
def convert_to_stripe_object(
    resp: Union["StripeResponse", Dict[str, Any]],
    api_key: Optional[str] = None,
    stripe_version: Optional[str] = None,
    stripe_account: Optional[str] = None,
    params: Optional[Mapping[str, Any]] = None,
    klass_: Optional[Type["StripeObject"]] = None,
    *,
    api_mode: ApiMode = "V1",
) -> "StripeObject": ...


@overload
def convert_to_stripe_object(
    resp: List[Resp],
    api_key: Optional[str] = None,
    stripe_version: Optional[str] = None,
    stripe_account: Optional[str] = None,
    params: Optional[Mapping[str, Any]] = None,
    klass_: Optional[Type["StripeObject"]] = None,
    *,
    api_mode: ApiMode = "V1",
) -> List["StripeObject"]: ...


def convert_to_stripe_object(
    resp: Resp,
    api_key: Optional[str] = None,
    stripe_version: Optional[str] = None,
    stripe_account: Optional[str] = None,
    params: Optional[Mapping[str, Any]] = None,
    klass_: Optional[Type["StripeObject"]] = None,
    *,
    api_mode: ApiMode = "V1",
) -> Union["StripeObject", List["StripeObject"]]:
    from stripe._api_requestor import _APIRequestor

    return _convert_to_stripe_object(
        resp=resp,
        params=params,
        klass_=klass_,
        requestor=_APIRequestor._global_with_options(
            api_key=api_key,
            stripe_version=stripe_version,
            stripe_account=stripe_account,
        ),
        api_mode=api_mode,
    )


@overload
def _convert_to_stripe_object(
    *,
    resp: Union["StripeResponse", Dict[str, Any]],
    params: Optional[Mapping[str, Any]] = None,
    klass_: Optional[Type["StripeObject"]] = None,
    requestor: "_APIRequestor",
    api_mode: ApiMode,
    is_v2_deleted_object: bool = False,
) -> "StripeObject": ...


@overload
def _convert_to_stripe_object(
    *,
    resp: List[Resp],
    params: Optional[Mapping[str, Any]] = None,
    klass_: Optional[Type["StripeObject"]] = None,
    requestor: "_APIRequestor",
    api_mode: ApiMode,
    is_v2_deleted_object: bool = False,
) -> List["StripeObject"]: ...


def _convert_to_stripe_object(
    *,
    resp: Resp,
    params: Optional[Mapping[str, Any]] = None,
    klass_: Optional[Type["StripeObject"]] = None,
    requestor: "_APIRequestor",
    api_mode: ApiMode,
    # if true, we should ignore the `object` field for finding the class name. This is set by the API requestor
    is_v2_deleted_object: bool = False,
) -> Union["StripeObject", List["StripeObject"]]:
    # If we get a StripeResponse, we'll want to return a
    # StripeObject with the last_response field filled out with
    # the raw API response information
    stripe_response = None

    # Imports here at runtime to avoid circular dependencies
    from stripe._stripe_response import StripeResponse
    from stripe._stripe_object import StripeObject

    if isinstance(resp, StripeResponse):
        stripe_response = resp
        resp = cast(Resp, stripe_response.data)

    if isinstance(resp, list):
        return [
            _convert_to_stripe_object(
                resp=cast("Union[StripeResponse, Dict[str, Any]]", i),
                requestor=requestor,
                api_mode=api_mode,
                klass_=klass_,
            )
            for i in resp
        ]
    elif isinstance(resp, dict):
        resp = resp.copy()
        klass_name = resp.get("object")
        requestor_uses_response_context = False
        if isinstance(klass_name, str):
            if is_v2_deleted_object:
                # circular import
                from stripe.v2._deleted_object import DeletedObject

                klass = DeletedObject
            elif api_mode == "V2" and klass_name == "v2.core.event":
                from stripe.events._event_classes import get_v2_event_class

                event_type = resp.get("type", "")
                klass = get_v2_event_class(event_type)
                requestor_uses_response_context = True
            else:
                from stripe._object_classes import get_object_class

                klass = get_object_class(api_mode, klass_name)
        # TODO: this is a horrible hack. The API needs
        # to return something for `object` here.
        #
        # Gated on V2: this runs recursively over every nested value, so without
        # the mode check any nested map in a v1 payload carrying `data` and
        # `next_page_url` becomes an auto-paginating v2 collection. A malicious webhook
        # could potentially choose the host of a subsequent authenticated request.
        elif api_mode == "V2" and "data" in resp and "next_page_url" in resp:
            klass = stripe.v2.ListObject
        elif klass_ is not None:
            klass = klass_
        else:
            klass = StripeObject

        obj = klass._construct_from(
            values=resp,
            last_response=stripe_response,
            requestor=requestor,
            api_mode=api_mode,
        )

        if requestor_uses_response_context:
            # A directly-retrieved object carries the requestor of whatever
            # account fetched it (e.g. a platform account), but its `context`
            # field is the self-contained auth context for its own account.
            # Rescope the requestor the same way EventNotification.__init__
            # scopes its client so fetch_related_object() uses the correct
            # headers.
            obj._requestor = obj._requestor.with_stripe_context(
                getattr(obj, "context", None)
            )

        # We only need to update _retrieve_params when special params were
        # actually passed. Otherwise, leave it as is as the list / search result
        # constructors will instantiate their own params.
        if (
            params is not None
            and hasattr(obj, "object")
            and (
                (getattr(obj, "object") == "list")
                or (getattr(obj, "object") == "search_result")
                or (getattr(obj, "object") == "v2.search_result")
            )
        ):
            obj._retrieve_params = params

        return obj
    else:
        return cast("StripeObject", resp)


def convert_to_dict(obj):
    """Converts a StripeObject back to a regular dict.

    Nested StripeObjects are also converted back to regular dicts.

    :param obj: The StripeObject to convert.

    :returns: The StripeObject as a dict.
    """
    from stripe._stripe_object import StripeObject

    if isinstance(obj, list):
        return [convert_to_dict(i) for i in obj]
    elif isinstance(obj, StripeObject):
        return {k: convert_to_dict(v) for k, v in obj._data.items()}
    elif isinstance(obj, dict):
        return {k: convert_to_dict(v) for k, v in obj.items()}
    else:
        return obj


@overload
def populate_headers(
    idempotency_key: str,
) -> Dict[str, str]: ...


@overload
def populate_headers(idempotency_key: None) -> None: ...


def populate_headers(
    idempotency_key: Union[str, None],
) -> Union[Dict[str, str], None]:
    if idempotency_key is not None:
        return {"Idempotency-Key": idempotency_key}
    return None


T = TypeVar("T")


def merge_dicts(x, y):
    z = x.copy()
    z.update(y)
    return z


def sanitize_id(id):
    quotedId = quote_plus(id)
    return quotedId


def validate_path(path: str) -> None:
    """
    Assert that a request path is origin-relative: that it begins with a single
    "/" and carries no scheme, authority or userinfo.

    The absolute URL is built by concatenating a base address onto this path, and
    no base address ends in a slash. A path like "@evil.example/v1/x" or
    ".evil.example/v1/x" would modify the resulting host and direct the request
    (including the API key) to a non-Stripe host.

    Because some relative urls arrive from potentially untrusted sources (like
    webhook bodies), we have to be a little defensive.

    So, we require that a path starts with a leading slash and that urlsplit
    finds no scheme or authority in it.

    We also reject "." and ".." path segments. HTTP clients such as httpx,
    requests and aiohttp remove them before sending, so an ID of "." or ".."
    changes which endpoint is called: retrieving "." from
    /v1/checkout/sessions/{session} lists every session instead. IDs are
    escaped with quote_plus, which leaves dots alone, and some clients decode
    "%2E" back to "." before removing it, so we check the decoded segment. An
    encoded slash ("%2F") also counts as a separator for this check, because a
    proxy that decodes the path before normalizing it (nginx's proxy_pass, for
    example) turns it into a real one.
    """
    if not path.startswith("/") or path.startswith("//"):
        raise ValueError(
            f'Request path must be a string beginning with a single "/", got: {path!r}'
        )

    parts = urlsplit(path)
    if parts.scheme or parts.netloc:
        raise ValueError(
            f"Request path may not contain a scheme or authority, got: {path!r}"
        )

    for segment in re.split(r"/|%2[fF]", parts.path):
        if unquote(segment) in (".", ".."):
            # The message leaves out the query string, which can carry
            # secrets such as a client_secret.
            raise ValueError(
                f'Request path may not contain a "." or ".." segment, got: {parts.path!r}'
            )


def get_api_mode(url: str) -> ApiMode:
    if url.startswith("/v2"):
        return "V2"

    # if urls aren't explicitly marked as v1, they're assumed to be v1
    else:
        return "V1"


class class_method_variant(object):
    def __init__(self, class_method_name):
        self.class_method_name = class_method_name

    T = TypeVar("T")

    method: Any

    def __call__(self, method: T) -> T:
        self.method = method
        return cast(T, self)

    def __get__(self, obj, objtype: Optional[Type[Any]] = None):
        @functools.wraps(self.method)
        def _wrapper(*args, **kwargs):
            if obj is not None:
                # Method was called as an instance method, e.g.
                # instance.method(...)
                return self.method(obj, *args, **kwargs)
            elif (
                len(args) > 0
                and objtype is not None
                and isinstance(args[0], objtype)
            ):
                # Method was called as a class method with the instance as the
                # first argument, e.g. Class.method(instance, ...) which in
                # Python is the same thing as calling an instance method
                return self.method(args[0], *args[1:], **kwargs)
            else:
                # Method was called as a class method, e.g. Class.method(...)
                class_method = getattr(objtype, self.class_method_name)
                return class_method(*args, **kwargs)

        return _wrapper


# If we detect environment variables that indicate we're running in a Claude Code
# session, emit a hint to the parent process so it can load the plugin.
# https://code.claude.com/docs/en/plugin-hints
def claude_code_hint_line() -> str:
    return '<claude-code-hint v="1" type="plugin" value="stripe@claude-plugins-official" />\n'


def _emit_claude_code_hint() -> None:
    try:
        if os.environ.get("CLAUDECODE") or os.environ.get(
            "CLAUDE_CODE_CHILD_SESSION"
        ):
            sys.stderr.write(claude_code_hint_line())
    except Exception:
        pass

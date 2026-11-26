# pyright: strict
import json
from collections import OrderedDict
from copy import deepcopy
from typing_extensions import (
    TYPE_CHECKING,
    TypedDict,
    NoReturn,
    Type,
    Literal,
    Self,
)
from typing import (
    Any,
    Dict,
    Generic,
    List,
    Optional,
    Mapping,
    Set,
    Tuple,
    ClassVar,
    TypeVar,
    Union,
    cast,
    overload,
)

# Used to break circular imports
import stripe  # noqa: IMP101
from stripe import _util

from stripe._stripe_response import (
    StripeResponse,
    StripeStreamResponse,
    StripeStreamResponseAsync,
)
from stripe._encode import (
    _coerce_int64_string,  # pyright: ignore[reportPrivateUsage]
    _coerce_decimal_string,  # pyright: ignore[reportPrivateUsage]
    _make_suitable_for_json,  # pyright: ignore[reportPrivateUsage]
)
from stripe._request_options import (
    PERSISTENT_OPTIONS_KEYS,
    RequestOptions,
    extract_options_from_dict,
)
from stripe._api_mode import ApiMode
from stripe._base_address import BaseAddress

if TYPE_CHECKING:
    from stripe._api_requestor import _APIRequestor  # pyright: ignore[reportPrivateUsage]


API_KEY_SERIALIZATION_CONSTANT = "API_KEY_SERIALIZATION_CONSTANT"


class _PickleRestoreMetadata(TypedDict):
    retrieve_params: Dict[str, Any]
    scope: RequestOptions


@overload
def _compute_diff(
    current: Dict[str, Any], previous: Optional[Dict[str, Any]]
) -> Dict[str, Any]: ...


@overload
def _compute_diff(
    current: object, previous: Optional[Dict[str, Any]]
) -> object: ...


def _compute_diff(
    current: object, previous: Optional[Dict[str, Any]]
) -> object:
    if isinstance(current, dict):
        current = cast(Dict[str, Any], current)
        previous = previous or {}
        diff = current.copy()
        for key in set(previous.keys()) - set(diff.keys()):
            diff[key] = ""
        return diff
    return current if current is not None else ""


def _serialize_list(
    array: Optional[List[Any]], previous: List[Any]
) -> Dict[str, Any]:
    array = array or []
    previous = previous or []
    params: Dict[str, Any] = {}

    for i, v in enumerate(array):
        previous_item = previous[i] if len(previous) > i else None
        if hasattr(v, "serialize"):
            params[str(i)] = v.serialize(previous_item)
        else:
            params[str(i)] = _compute_diff(v, previous_item)

    return params


class StripeObject:
    """
    The base class for every response returned by the Stripe API.

    A `StripeObject` is **not** a `dict` even though `str()` on one prints JSON. It deliberately keeps a small surface so that API fields never collide with `dict` method names (for example, `Subscription.items` is the API's `items` field, not `dict.items`).

    If you want to do dict operations, on a StripeObject, call `.to_dict()` first. See [the readme](https://github.com/stripe/stripe-python#working-with-api-resources) for more information.
    """

    # Names we know people reach for out of dict habit. Used to give a pointed
    # error instead of a bare `AttributeError: get`.
    _DICT_METHOD_NAMES = frozenset(
        {"get", "keys", "values", "items", "pop", "setdefault"}
    )

    _retrieve_params: Mapping[str, Any]
    _previous: Optional[Mapping[str, Any]]

    def __init__(
        self,
        id: Optional[str] = None,
        api_key: Optional[str] = None,
        stripe_version: Optional[str] = None,
        stripe_account: Optional[str] = None,
        last_response: Optional[StripeResponse] = None,
        *,
        _requestor: Optional["_APIRequestor"] = None,
        # TODO: is a more specific type possible here?
        **params: Any,
    ):
        self._data: Dict[str, Any] = {}
        self._unsaved_values: Set[str] = set()
        self._transient_values: Set[str] = set()
        self._last_response = last_response
        self._restored_scope_is_explicit = False

        self._retrieve_params = params
        self._previous = None

        from stripe._api_requestor import _APIRequestor  # pyright: ignore[reportPrivateUsage]

        self._requestor = (
            _APIRequestor._global_with_options(  # pyright: ignore[reportPrivateUsage]
                api_key=api_key,
                stripe_version=stripe_version,
                stripe_account=stripe_account,
            )
            if _requestor is None
            else _requestor
        )

        if id:
            self["id"] = id

    @property
    def api_key(self):
        return self._requestor.api_key

    @property
    def stripe_account(self):
        return self._requestor.stripe_account

    @property
    def stripe_version(self):
        return self._requestor.stripe_version

    def reattach_api_key(self, api_key: str) -> None:
        """Attach credentials to an unpickled object and its nested objects.

        Each object retains its saved API version, account, and context.
        Objects that already have credentials cannot be reattached.
        """
        if self.api_key != API_KEY_SERIALIZATION_CONSTANT:
            raise ValueError(
                "API credentials can only be reattached to an unpickled "
                "object that has not already been reattached."
            )
        if (
            not isinstance(cast(object, api_key), str)
            or not api_key.strip()
            or api_key == API_KEY_SERIALIZATION_CONSTANT
        ):
            raise ValueError("api_key must be a non-empty, valid API key.")

        from stripe._api_requestor import _APIRequestor  # pyright: ignore[reportPrivateUsage]

        seen: Set[int] = set()

        def reattach(
            value: Any, event: Optional["StripeObject"] = None
        ) -> None:
            if id(value) in seen:
                return
            seen.add(id(value))
            if isinstance(value, StripeObject):
                object_name = getattr(type(value), "OBJECT_NAME", None)
                if object_name == "v2.core.event":
                    event = value
                if value.api_key == API_KEY_SERIALIZATION_CONSTANT:
                    if value._restored_scope_is_explicit:
                        value._requestor = (
                            _APIRequestor._global_with_saved_scope(  # pyright: ignore[reportPrivateUsage]
                                api_key,
                                value._requestor._saved_request_scope(),  # pyright: ignore[reportPrivateUsage]
                            )
                        )
                    else:
                        value._requestor = _APIRequestor._global_with_options(  # pyright: ignore[reportPrivateUsage]
                            api_key=api_key,
                            stripe_version=value.stripe_version,
                            stripe_account=value.stripe_account,
                        )
                    if event is not None and (
                        value is event
                        or (
                            not value._restored_scope_is_explicit
                            and object_name
                            not in (
                                "list",
                                "search_result",
                                "v2.search_result",
                            )
                            and value._requestor.stripe_context is None
                            and value.stripe_account is None
                        )
                    ):
                        value._requestor = (
                            value._requestor.with_stripe_context(
                                event._data.get("context")
                            )
                        )
                for nested in value._data.values():
                    reattach(nested, event)
            elif isinstance(value, dict):
                for nested in cast(Dict[Any, Any], value).values():
                    reattach(nested, event)
            elif isinstance(value, (list, tuple)):
                for nested in cast(Union[List[Any], Tuple[Any, ...]], value):
                    reattach(nested, event)

        reattach(self)

    @property
    def last_response(self) -> Optional[StripeResponse]:
        return self._last_response

    def update(self, update_dict: Mapping[str, Any]) -> None:
        for k in update_dict:
            self._unsaved_values.add(k)

        self._data.update(update_dict)

    if not TYPE_CHECKING:

        def __setattr__(self, k, v):
            if k in PERSISTENT_OPTIONS_KEYS:
                self._requestor = self._requestor._new_requestor_with_options(
                    {k: v}
                )
                return None

            if k[0] == "_" or k in self.__dict__:
                return super(StripeObject, self).__setattr__(k, v)

            self[k] = v
            return None

        def __getattr__(self, k):
            if k[0] == "_":
                raise AttributeError(k)

            try:
                if k in self._field_remappings:
                    key = self._field_remappings[k]
                else:
                    key = k
                return self[key]
            except KeyError as err:
                # Stays an AttributeError (rather than becoming a TypeError) so
                # that hasattr() and getattr(obj, "get", None) keep working.
                if k in self._DICT_METHOD_NAMES:
                    raise AttributeError(
                        f"'{k}' is a dict method, but a {type(self).__name__} is not a dict. Use .to_dict() to convert it. Docs: https://github.com/stripe/stripe-python#working-with-api-resources"
                    ) from err
                raise AttributeError(*err.args) from err

        def __delattr__(self, k):
            if k[0] == "_" or k in self.__dict__:
                return super(StripeObject, self).__delattr__(k)
            else:
                del self[k]

    def __setitem__(self, k: str, v: Any) -> None:
        if v == "":
            raise ValueError(
                "You cannot set %s to an empty string on this object. "
                "The empty string is treated specially in our requests. "
                "If you'd like to delete the property using the save() method on this object, you may set %s.%s=None. "
                "Alternatively, you can pass %s='' to delete the property when using a resource method such as modify()."
                % (k, str(self), k, k)
            )

        # Allows for unpickling in Python 3.x
        if not hasattr(self, "_unsaved_values"):
            self._unsaved_values = set()
        if not hasattr(self, "_data"):
            self._data = {}

        self._unsaved_values.add(k)

        self._data[k] = v

    def __getitem__(self, k: str) -> Any:
        try:
            return self._data[k]
        except KeyError as err:
            if k in self._transient_values:
                raise KeyError(
                    "%r.  HINT: The %r attribute was set in the past."
                    "It was then wiped when refreshing the object with "
                    "the result returned by Stripe's API, probably as a "
                    "result of a save().  The attributes currently "
                    "available on this object are: %s"
                    % (k, k, ", ".join(list(self._data.keys())))
                )
            else:
                from stripe._invoice import Invoice

                # super specific one-off case to help users debug this property disappearing
                # see also: https://go/j/DEVSDK-2835
                if isinstance(self, Invoice) and k == "payment_intent":
                    raise KeyError(
                        "The 'payment_intent' attribute is no longer available on Invoice objects. See the docs for more details: https://docs.stripe.com/changelog/basil/2025-03-31/add-support-for-multiple-partial-payments-on-invoices#why-is-this-a-breaking-change"
                    )

                raise err

    def __delitem__(self, k: str) -> None:
        del self._data[k]

        # Allows for unpickling in Python 3.x
        if hasattr(self, "_unsaved_values") and k in self._unsaved_values:
            self._unsaved_values.remove(k)

    def __contains__(self, k: object) -> bool:
        return k in self._data

    # Defining __getitem__ without __iter__ makes dict(obj), list(obj), and
    # `for k in obj` fall back to Python's legacy *sequence* protocol, which asks
    # for obj[0] and surfaces a baffling "KeyError: 0". Raising here names the
    # actual problem instead. This can't collide with an API field name;
    # subclasses that are genuinely iterable (ListObject, SearchResultObject)
    # override it.
    #
    # Hidden from type checkers so that they still report iterating a
    # StripeObject as an error, and so the iterable subclasses don't look like
    # incompatible overrides of a NoReturn method.
    if not TYPE_CHECKING:

        def __iter__(self) -> NoReturn:
            raise TypeError(
                f"{type(self).__name__} is not iterable or a mapping; call .to_dict() for a plain dict. Docs: https://github.com/stripe/stripe-python#working-with-api-resources"
            )

    def __eq__(self, other: object) -> bool:
        if isinstance(other, StripeObject):
            return type(self) is type(other) and self._data == other._data
        return NotImplemented

    # Custom unpickling method that updates _data directly
    # without calling __setitem__, which would fail if any value is an empty
    # string
    def __setstate__(self, state: Dict[str, Any]) -> None:
        from stripe._api_requestor import _APIRequestor  # pyright: ignore[reportPrivateUsage]

        # Legacy state is a plain dict. Read only the metadata keys we know.
        if isinstance(state, OrderedDict):
            metadata = cast(
                Optional[_PickleRestoreMetadata],
                vars(state).get("_stripe_restore_metadata"),
            )
            if metadata is not None:
                self._retrieve_params = metadata["retrieve_params"]
                self._requestor = _APIRequestor._global_with_saved_scope(  # pyright: ignore[reportPrivateUsage]
                    API_KEY_SERIALIZATION_CONSTANT, metadata["scope"]
                )
                self._restored_scope_is_explicit = True
        self._data.update(state)
        self._unsaved_values.update(state.keys())

    # Custom pickling method to ensure the instance is pickled as a custom
    # class and not as a dict, otherwise __setstate__ would not be called when
    # unpickling.
    def __reduce__(self) -> Tuple[Any, ...]:
        cls = type(self)
        args = (
            getattr(self, "id", None),
            API_KEY_SERIALIZATION_CONSTANT,
            self.stripe_version,
            self.stripe_account,
        )
        state = self._data.copy()
        # TODO(RUN_DEVSDK-3764): we do not currently pickle pagination continuation state.  We can remove this conditional
        # when we do.  In the mean time, re-fetch pickled collections to access further pages.
        if not isinstance(
            self,
            (
                stripe.ListObject,
                stripe.SearchResultObject,
                stripe.v2.ListObject,
                stripe.v2.SearchResultObject,
            ),
        ):
            # Use an OrderedDict with metadata stored as an attribute, for
            # backwards compatibility.  Old SDK versions will read the dict
            # contents (e.g. the resource data) while new SDK versions can
            # access this attribute to restore scope and retrieve_params.
            options, params = extract_options_from_dict(self._retrieve_params)
            scope = self._requestor._saved_request_scope(options)  # pyright: ignore[reportPrivateUsage]
            metadata: _PickleRestoreMetadata = {
                "retrieve_params": params,
                "scope": scope,
            }
            state = OrderedDict(state)
            vars(state)["_stripe_restore_metadata"] = metadata

        return cls, args, state

    @classmethod
    def construct_from(
        cls,
        values: Dict[str, Any],
        key: Optional[str],
        stripe_version: Optional[str] = None,
        stripe_account: Optional[str] = None,
        last_response: Optional[StripeResponse] = None,
        *,
        api_mode: ApiMode = "V1",
    ) -> Self:
        from stripe._api_requestor import _APIRequestor  # pyright: ignore[reportPrivateUsage]

        requestor = _APIRequestor._global_with_options(  # pyright: ignore[reportPrivateUsage]
            api_key=key,
            stripe_version=stripe_version,
            stripe_account=stripe_account,
        )
        return cls._construct_from(
            values=values,
            requestor=cls._requestor_for_event_context(requestor, values),
            api_mode=api_mode,
            last_response=last_response,
        )

    @classmethod
    def _requestor_for_event_context(
        cls,
        requestor: "_APIRequestor",
        values: "Union[Mapping[str, Any], StripeObject]",
        default_context: Optional[str] = None,
    ) -> "_APIRequestor":
        # Select scope before dispatching to generated event constructors,
        # which may build their typed data children with this same requestor.
        if getattr(cls, "OBJECT_NAME", None) == "v2.core.event":
            raw = values._data if isinstance(values, StripeObject) else values
            return requestor.with_stripe_context(
                raw.get("context", default_context)
            )
        return requestor

    @classmethod
    def _construct_from(
        cls,
        *,
        values: "Union[Dict[str, Any], StripeObject]",
        last_response: Optional[StripeResponse] = None,
        requestor: "_APIRequestor",
        api_mode: ApiMode,
    ) -> Self:
        raw = values._data if isinstance(values, StripeObject) else values
        instance = cls(
            raw.get("id"),
            last_response=last_response,
            _requestor=requestor,
        )
        instance._refresh_from(
            values=values,
            last_response=last_response,
            requestor=requestor,
            api_mode=api_mode,
        )
        return instance

    def refresh_from(
        self,
        values: Dict[str, Any],
        api_key: Optional[str] = None,
        partial: Optional[bool] = False,
        stripe_version: Optional[str] = None,
        stripe_account: Optional[str] = None,
        last_response: Optional[StripeResponse] = None,
        *,
        api_mode: ApiMode = "V1",
    ) -> None:
        previous_requestor = self._requestor
        requestor = previous_requestor._new_requestor_with_options(  # pyright: ignore[reportPrivateUsage]
            {
                "api_key": api_key,
                "stripe_version": stripe_version,
                "stripe_account": stripe_account,
            }
        )
        requestor = self._requestor_for_event_context(
            requestor,
            values,
            default_context=self._data.get("context") if partial else None,
        )
        self._refresh_from(
            values=values,
            partial=partial,
            last_response=last_response,
            requestor=requestor,
            api_mode=api_mode,
        )
        if (
            partial
            and getattr(type(self), "OBJECT_NAME", None) == "v2.core.event"
        ):
            self._rescope_retained_event_children(
                previous_requestor, requestor
            )

    def _rescope_retained_event_children(
        self, previous_requestor: "_APIRequestor", requestor: "_APIRequestor"
    ) -> None:
        # A partial refresh keeps untouched children. Respect children that
        # already use a requestor of their own.
        seen = {id(self)}

        def rescope(value: Any) -> None:
            if id(value) in seen:
                return
            seen.add(id(value))
            if isinstance(value, StripeObject):
                if value._requestor is previous_requestor:
                    value._requestor = requestor
                    for nested in value._data.values():
                        rescope(nested)
            elif isinstance(value, dict):
                for nested in cast(Dict[Any, Any], value).values():
                    rescope(nested)
            elif isinstance(value, (list, tuple)):
                for nested in cast(Union[List[Any], Tuple[Any, ...]], value):
                    rescope(nested)

        for nested in self._data.values():
            rescope(nested)

    def _refresh_from(
        self,
        *,
        values: "Union[Dict[str, Any], StripeObject]",
        partial: Optional[bool] = False,
        last_response: Optional[StripeResponse] = None,
        requestor: Optional["_APIRequestor"] = None,
        api_mode: ApiMode,
    ) -> None:
        self._requestor = requestor or self._requestor
        self._last_response = last_response or getattr(
            values, "_last_response", None
        )

        # When called from APIResource._request, values may be a StripeObject
        if isinstance(values, StripeObject):
            values = values._data

        # Wipe old state before setting new.  This is useful for e.g.
        # updating a customer, where there is no persistent card
        # parameter.  Mark those values which don't persist as transient
        if partial:
            self._unsaved_values = self._unsaved_values - set(values)
        else:
            removed = set(self._data.keys()) - set(values)
            self._transient_values = self._transient_values | removed
            self._unsaved_values = set()
            self._data.clear()

        self._transient_values = self._transient_values - set(values)

        for k, v in values.items():
            # Apply field encoding coercion (e.g. int64_string: str → int)
            v = self._coerce_field_value(k, v)
            inner_class = self._get_union_variant_class(
                k, v
            ) or self._get_inner_class_type(k)
            is_dict = self._get_inner_class_is_beneath_dict(k)
            if is_dict:
                obj = {
                    k: None
                    if v is None
                    else cast(
                        StripeObject,
                        _util._convert_to_stripe_object(  # pyright: ignore[reportPrivateUsage]
                            resp=v,
                            params=None,
                            klass_=inner_class,
                            requestor=self._requestor,
                            api_mode=api_mode,
                        ),
                    )
                    for k, v in v.items()
                }
            else:
                obj = cast(
                    Union[StripeObject, List[StripeObject]],
                    _util._convert_to_stripe_object(  # pyright: ignore[reportPrivateUsage]
                        resp=v,
                        params=None,
                        klass_=inner_class,
                        requestor=self._requestor,
                        api_mode=api_mode,
                    ),
                )
            self._data[k] = obj

        self._previous = values

    def _request(
        self,
        method: Literal["get", "post", "delete"],
        url: str,
        params: Optional[Mapping[str, Any]] = None,
        usage: Optional[List[str]] = None,
        *,
        base_address: BaseAddress,
    ) -> "StripeObject":
        if params is None:
            params = self._retrieve_params

        request_options, request_params = extract_options_from_dict(params)

        return self._requestor.request(
            method,
            url,
            params=request_params,
            options=request_options,
            base_address=base_address,
            usage=usage,
        )

    async def _request_async(
        self,
        method: Literal["get", "post", "delete"],
        url: str,
        params: Optional[Mapping[str, Any]] = None,
        usage: Optional[List[str]] = None,
        *,
        base_address: BaseAddress,
    ) -> "StripeObject":
        if params is None:
            params = self._retrieve_params

        request_options, request_params = extract_options_from_dict(params)

        return await self._requestor.request_async(
            method,
            url,
            params=request_params,
            options=request_options,
            base_address=base_address,
            usage=usage,
        )

    def _request_stream(
        self,
        method: str,
        url: str,
        params: Optional[Mapping[str, Any]] = None,
        *,
        base_address: BaseAddress = "api",
    ) -> StripeStreamResponse:
        if params is None:
            params = self._retrieve_params

        request_options, request_params = extract_options_from_dict(params)
        return self._requestor.request_stream(
            method,
            url,
            params=request_params,
            options=request_options,
            base_address=base_address,
        )

    async def _request_stream_async(
        self,
        method: str,
        url: str,
        params: Optional[Mapping[str, Any]] = None,
        *,
        base_address: BaseAddress = "api",
    ) -> StripeStreamResponseAsync:
        if params is None:
            params = self._retrieve_params

        request_options, request_params = extract_options_from_dict(params)
        return await self._requestor.request_stream_async(
            method,
            url,
            params=request_params,
            options=request_options,
            base_address=base_address,
        )

    def __repr__(self) -> str:
        ident_parts = [type(self).__name__]

        obj_str = getattr(self, "object", None)
        if isinstance(obj_str, str):
            ident_parts.append(obj_str)

        obj_id = getattr(self, "id", None)
        if isinstance(obj_id, str):
            ident_parts.append("id=%s" % (obj_id,))

        unicode_repr = "<%s at %s> JSON: %s" % (
            " ".join(ident_parts),
            hex(id(self)),
            str(self),
        )
        return unicode_repr

    def __str__(self) -> str:
        return json.dumps(
            self._to_dict_recursive(),
            sort_keys=True,
            indent=2,
            default=_make_suitable_for_json,
        )

    def to_dict(
        self, recursive: bool = True, for_json: bool = False
    ) -> Dict[str, Any]:
        """
        Dump the object's backing data. Recurses by default, but you can opt-out of that behavior by passing `recursive=False`.
        Pass `for_json=True` to convert non-JSON-serializable values (e.g. Decimal -> str)
        """
        if recursive:
            return self._to_dict_recursive(for_json=for_json)

        # shallow copy, so nested objects will be shared
        return self._data.copy()

    def _to_dict_recursive(self, for_json: bool = False) -> Dict[str, Any]:
        """
        used by __str__ to serialize the whole object
        """

        def maybe_to_dict_recursive(
            value: Optional[Union[StripeObject, Dict[str, Any]]],
        ) -> Optional[Dict[str, Any]]:
            if value is None:
                return None
            elif isinstance(value, StripeObject):
                return value._to_dict_recursive(for_json=for_json)
            elif for_json:
                return _make_suitable_for_json(value)
            else:
                return value

        return {
            key: list(map(maybe_to_dict_recursive, cast(List[Any], value)))
            if isinstance(value, list)
            else maybe_to_dict_recursive(value)
            for key, value in self._data.items()
        }

    def serialize(
        self, previous: Optional[Mapping[str, Any]]
    ) -> Dict[str, Any]:
        params: Dict[str, Any] = {}
        unsaved_keys = self._unsaved_values or set()
        previous_raw = previous or self._previous or {}
        if isinstance(previous_raw, StripeObject):
            previous_raw = previous_raw._data
        prev: Dict[str, Any] = dict(previous_raw)

        for k, v in self._data.items():
            if k == "id" or k.startswith("_"):
                continue
            elif isinstance(v, stripe.APIResource):
                continue
            elif hasattr(v, "serialize"):
                child = v.serialize(prev.get(k, None))
                if child != {}:
                    params[k] = child
            elif k in unsaved_keys:
                params[k] = _compute_diff(v, prev.get(k, None))
            elif k == "additional_owners" and v is not None:
                params[k] = _serialize_list(v, prev.get(k, None))

        return params

    # This class overrides __setitem__ to throw exceptions on inputs that it
    # doesn't like. This can cause problems when we try to copy an object
    # wholesale because some data that's returned from the API may not be valid
    # if it was set to be set manually. Here we override the class' copy
    # arguments so that we can bypass these possible exceptions on __setitem__.
    def __copy__(self) -> "StripeObject":
        copied = StripeObject(
            getattr(self, "id", None),
            self.api_key,
            stripe_version=self.stripe_version,
            stripe_account=self.stripe_account,
        )

        copied._retrieve_params = self._retrieve_params

        for k, v in self._data.items():
            # Write to _data directly to avoid checks that we've added in the
            # overridden __setitem__ that can throw exceptions.
            copied._data[k] = v

        return copied

    # This class overrides __setitem__ to throw exceptions on inputs that it
    # doesn't like. This can cause problems when we try to copy an object
    # wholesale because some data that's returned from the API may not be valid
    # if it was set to be set manually. Here we override the class' copy
    # arguments so that we can bypass these possible exceptions on __setitem__.
    def __deepcopy__(self, memo: Dict[int, Any]) -> "StripeObject":
        copied = self.__copy__()
        memo[id(self)] = copied

        for k, v in self._data.items():
            # Write to _data directly to avoid checks that we've added in the
            # overridden __setitem__ that can throw exceptions.
            copied._data[k] = deepcopy(v, memo)

        return copied

    _field_remappings: ClassVar[Dict[str, str]] = {}

    _inner_class_types: ClassVar[Dict[str, Type["StripeObject"]]] = {}
    _inner_class_dicts: ClassVar[List[str]] = []
    _field_encodings: ClassVar[Dict[str, str]] = {}

    # Maps a discriminated-union field to (discriminator, {value: class}). Generated
    # subclasses override this; every other object keeps the empty default so the
    # lookup in _update_attributes stays cheap.
    _inner_class_union_variant_types: ClassVar[
        Dict[str, Tuple[str, Dict[str, Type["StripeObject"]]]]
    ] = {}

    def _get_inner_class_type(
        self, field_name: str
    ) -> Optional[Type["StripeObject"]]:
        return self._inner_class_types.get(field_name)

    def _get_union_variant_class(
        self, field_name: str, value: Any
    ) -> Optional[Type["StripeObject"]]:
        """
        Returns the variant class that a discriminated union field's value should
        become, based on the discriminator carried in the value itself.

        Returns None rather than raising when the discriminator is absent, is not a
        string, or names a variant this version of the SDK does not know about. The
        caller then converts without a class, so a variant the API adds after this
        release still deserializes instead of blowing up.
        """
        union = self._inner_class_union_variant_types.get(field_name)
        if union is None or not isinstance(value, dict):
            return None

        discriminator, variants = union
        discriminator_value = cast(Dict[str, Any], value).get(discriminator)
        if not isinstance(discriminator_value, str):
            return None

        return variants.get(discriminator_value)

    def _get_inner_class_is_beneath_dict(self, field_name: str):
        return field_name in self._inner_class_dicts

    def _coerce_field_value(self, field_name: str, value: Any) -> Any:
        """
        Convert JSON types to more applicable Python types, if able.

        For example, "int64_string"s become `int`s.
        """

        # WARNING: if you edit this function to produce a type that's not json-serializable, you need to update `_make_suitable_for_json` as well.
        # By default, Python will only correctly dump a few standard types, so we have to handle the rest

        encoding = self._field_encodings.get(field_name)
        if encoding is None or value is None:
            return value

        if encoding == "int64_string":
            return _coerce_int64_string(value, encode=False)

        if encoding == "decimal_string":
            return _coerce_decimal_string(value, encode=False)

        return value


T = TypeVar("T")


class UntypedStripeObject(StripeObject, Generic[T]):
    """
    A normal StripeObject, but it exposes `__getattr__`/`__setattr__` instead of hiding them, effectively removing type information.

    Because metadata & similar are supposed to be an untyped `dict`, we don't want to show type errors for arbitrary key access.

    Is generic on its value type
    """

    def __init__(*args, **kwargs: Any):
        raise ValueError("this is not for runtime use, just typing")

    # This class is never actually used at runtime, it's just here for typechecking reasons
    def __setattr__(self, k: str, v: T): ...

    def __getattr__(self, k: str) -> T: ...

    def __delattr__(self, k: str): ...

import datetime
import json
import re
import tempfile
import uuid
from collections import OrderedDict
from urllib.parse import urlencode, urlsplit

import pytest
import urllib3

import stripe
import io
from stripe._api_requestor import (
    _api_encode,
    _APIRequestor,
    _maybe_emit_stripe_notice,
)
from stripe._customer import Customer
from stripe._http_client import HTTPClient
from stripe._request_options import RequestOptions
from stripe._requestor_options import (
    RequestorOptions,
    _GlobalRequestorOptions,
)
from stripe._stripe_object import StripeObject
from stripe._stripe_response import (
    StripeStreamResponse,
    StripeStreamResponseAsync,
)
from stripe._util import (
    validate_path,
    _convert_to_stripe_object,
)
from stripe.v2._deleted_object import DeletedObject
from tests.http_client_mock import HTTPClientMock
from tests.test_webhook import generate_header

VALID_API_METHODS = ("get", "post", "delete")


class GMT1(datetime.tzinfo):
    def utcoffset(self, dt):
        return datetime.timedelta(hours=1)

    def dst(self, dt):
        return datetime.timedelta(0)

    def tzname(self, dt):
        return "Europe/Prague"


class AnyUUID4Matcher(object):
    def __eq__(self, other):
        try:
            uuid.UUID(other, version=4)
        except ValueError:
            return False
        return True

    def __repr__(self):
        return "AnyUUID4Matcher()"


class IsNoneMatcher:
    """
    Matcher to make assertions against None because `assert_requested` doesn't
    run checks if you pass `None` as the expected value.
    """

    def __eq__(self, other):
        return other is None

    def __repr__(self):
        return "None (from IsNoneMatcher())"


class TestAPIRequestor(object):
    ENCODE_INPUTS = {
        "dict": {
            "astring": "bar",
            "anint": 5,
            "anull": None,
            "adatetime": datetime.datetime(2013, 1, 1, tzinfo=GMT1()),
            "atuple": (1, 2),
            "adict": {"foo": "bar", "boz": 5},
            "alist": ["foo", "bar"],
        },
        "list": [1, "foo", "baz"],
        "string": "boo",
        "unicode": "\u1234",
        "datetime": datetime.datetime(2013, 1, 1, second=1, tzinfo=GMT1()),
        "none": None,
    }

    ENCODE_EXPECTATIONS = {
        "dict": [
            ("%s[astring]", "bar"),
            ("%s[anint]", 5),
            ("%s[adatetime]", 1356994800),
            ("%s[adict][foo]", "bar"),
            ("%s[adict][boz]", 5),
            ("%s[alist][0]", "foo"),
            ("%s[alist][1]", "bar"),
            ("%s[atuple][0]", 1),
            ("%s[atuple][1]", 2),
        ],
        "list": [("%s[0]", 1), ("%s[1]", "foo"), ("%s[2]", "baz")],
        "string": [("%s", "boo")],
        "unicode": [("%s", "\u1234")],
        "datetime": [("%s", 1356994801)],
        "none": [],
    }

    @pytest.fixture(autouse=True)
    def setup_stripe(self):
        orig_attrs = {
            "api_key": stripe.api_key,
            "api_version": stripe.api_version,
            "default_http_client": stripe.default_http_client,
            "enable_telemetry": stripe.enable_telemetry,
        }
        stripe.api_key = "sk_test_123"
        stripe.api_version = "2017-12-14"
        stripe.default_http_client = None
        stripe.enable_telemetry = False
        yield
        stripe.api_key = orig_attrs["api_key"]
        stripe.api_version = orig_attrs["api_version"]
        stripe.default_http_client = orig_attrs["default_http_client"]
        stripe.enable_telemetry = orig_attrs["enable_telemetry"]

    @pytest.fixture
    def requestor(self, http_client_mock):
        requestor = _APIRequestor(
            client=http_client_mock.get_mock_http_client(),
            options=_GlobalRequestorOptions(),
        )
        return requestor

    @property
    def v1_path(self):
        return "/v1/foo"

    @property
    def v2_path(self):
        return "/v2/foo"

    def encoder_check(self, key):
        stk_key = "my%s" % (key,)

        value = self.ENCODE_INPUTS[key]
        expectation = [
            (k % (stk_key,), v) for k, v in self.ENCODE_EXPECTATIONS[key]
        ]

        stk = []
        fn = getattr(_APIRequestor, "encode_%s" % (key,))
        fn(stk, stk_key, value)

        if isinstance(value, dict):
            expectation.sort()
            stk.sort()

        assert stk == expectation, stk

    def _test_encode_naive_datetime(self):
        stk = []

        _APIRequestor.encode_datetime(
            stk, "test", datetime.datetime(2013, 1, 1)
        )

        # Naive datetimes will encode differently depending on your system
        # local time.  Since we don't know the local time of your system,
        # we just check that naive encodings are within 24 hours of correct.
        assert abs(stk[0][1] - 1356994800) <= 60 * 60 * 24

    def test_param_encoding(self, requestor, http_client_mock):
        expectation = []
        for type_, values in iter(self.ENCODE_EXPECTATIONS.items()):
            expectation.extend([(k % (type_,), str(v)) for k, v in values])

        query_string = (
            urlencode(expectation).replace("%5B", "[").replace("%5D", "]")
        )
        http_client_mock.stub_request(
            "get",
            path=self.v1_path,
            query_string=query_string,
            rbody="{}",
            rcode=200,
        )

        requestor.request(
            "get", self.v1_path, self.ENCODE_INPUTS, base_address="api"
        )

        http_client_mock.assert_requested("get", query_string=query_string)

    def test_param_api_mode_preview(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "post", path=self.v2_path, rbody="{}", rcode=200
        )

        requestor.request(
            "post", self.v2_path, self.ENCODE_INPUTS, base_address="api"
        )

        expectation = '{"dict": {"astring": "bar", "anint": 5, "anull": null, "adatetime": 1356994800, "atuple": [1, 2], "adict": {"foo": "bar", "boz": 5}, "alist": ["foo", "bar"]}, "list": [1, "foo", "baz"], "string": "boo", "unicode": "\\u1234", "datetime": 1356994801, "none": null}'

        http_client_mock.assert_requested(
            "post",
            content_type="application/json",
            post_data=expectation,
            is_json=True,
        )

    def test_encodes_stripe_object_values_preview(
        self, requestor, http_client_mock
    ):
        http_client_mock.stub_request(
            "post", path=self.v2_path, rbody="{}", rcode=200
        )

        requestor.request(
            "post",
            self.v2_path,
            {"metadata": StripeObject.construct_from({"foo": "bar"}, "key")},
            base_address="api",
        )

        http_client_mock.assert_requested(
            "post",
            content_type="application/json",
            post_data='{"metadata": {"foo": "bar"}}',
            is_json=True,
        )

    def test_unserializable_value_preview(self, requestor):
        with pytest.raises(TypeError, match="date is not JSON serializable"):
            requestor.request(
                "post",
                self.v2_path,
                {"day": datetime.date(2024, 1, 2)},
                base_address="api",
            )

    def test_merging_expand_does_not_modify_params(self, requestor):
        params = {"expand": ["bar"]}

        _, abs_url, *_ = requestor._args_for_request_with_retries(
            "get",
            self.v1_path + "?expand[]=foo",
            params,
            base_address="api",
            api_mode="V1",
        )

        expanded = {
            pair.split("=")[1] for pair in urlsplit(abs_url).query.split("&")
        }
        assert expanded == {"foo", "bar"}
        assert params == {"expand": ["bar"]}

    def test_encodes_null_values_preview(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "post", path=self.v2_path, rbody="{}", rcode=200
        )

        requestor.request(
            "post",
            self.v2_path,
            {"foo": None},
            base_address="api",
        )

        http_client_mock.assert_requested(
            "post",
            content_type="application/json",
            post_data='{"foo": null}',
            is_json=True,
        )

    def test_dictionary_list_encoding(self):
        params = {"foo": {"0": {"bar": "bat"}}}
        encoded = list(_api_encode(params))
        key, value = encoded[0]

        assert key == "foo[0][bar]"
        assert value == "bat"

    def test_ordereddict_encoding(self):
        params = {
            "ordered": OrderedDict(
                [
                    ("one", 1),
                    ("two", 2),
                    ("three", 3),
                    ("nested", OrderedDict([("a", "a"), ("b", "b")])),
                ]
            )
        }
        encoded = list(_api_encode(params))

        assert encoded[0][0] == "ordered[one]"
        assert encoded[1][0] == "ordered[two]"
        assert encoded[2][0] == "ordered[three]"
        assert encoded[3][0] == "ordered[nested][a]"
        assert encoded[4][0] == "ordered[nested][b]"

    def test_url_construction(self, requestor, http_client_mock):
        # Paths must be origin-relative -- see validate_path.
        CASES = (
            (f"{stripe.api_base}/v1/foo?foo=bar", "/v1/foo", {"foo": "bar"}),
            (f"{stripe.api_base}/v1/foo?foo=bar", "/v1/foo?", {"foo": "bar"}),
            (f"{stripe.api_base}/v1/foo", "/v1/foo", {}),
            (
                f"{stripe.api_base}/%20spaced?baz=5&foo=bar%24",
                "/%20spaced?foo=bar%24",
                {"baz": "5"},
            ),
            # duplicate query params keys should be deduped
            (
                f"{stripe.api_base}/v1/foo?foo=bar",
                "/v1/foo?foo=bar",
                {"foo": "bar"},
            ),
        )

        for expected, url, params in CASES:
            path = urlsplit(expected).path
            query_string = urlsplit(expected).query
            http_client_mock.stub_request(
                "get",
                path=path,
                query_string=query_string,
                rbody="{}",
                rcode=200,
            )

            requestor.request("get", url, params, base_address="api")

            http_client_mock.assert_requested("get", abs_url=expected)

    def test_empty_methods(self, requestor, http_client_mock):
        for meth in VALID_API_METHODS:
            http_client_mock.stub_request(
                meth, path=self.v1_path, rbody="{}", rcode=200
            )

            resp = requestor.request(
                meth, self.v1_path, {}, base_address="api"
            )

            if meth == "post":
                post_data = ""
            else:
                post_data = None

            http_client_mock.assert_requested(meth, post_data=post_data)
            assert isinstance(resp, StripeObject)

            assert resp.to_dict() == {}

    @pytest.mark.anyio
    async def test_empty_methods_async(self, requestor, http_client_mock):
        for meth in VALID_API_METHODS:
            http_client_mock.stub_request(
                meth,
                path=self.v1_path,
                rbody="{}",
                rcode=200,
            )

            resp = await requestor.request_async(
                meth, self.v1_path, {}, base_address="api"
            )

            if meth == "post":
                post_data = ""
            else:
                post_data = None

            http_client_mock.assert_requested(meth, post_data=post_data)
            assert isinstance(resp, StripeObject)

            assert resp.to_dict() == {}

    @pytest.mark.anyio
    async def test_empty_methods_streaming_response_async(
        self, requestor, http_client_mock
    ):
        async def async_iter():
            yield b"this"
            yield b"is"
            yield b"data"

        for meth in VALID_API_METHODS:
            http_client_mock.stub_request(
                meth,
                path=self.v1_path,
                rbody=async_iter(),
                rcode=200,
            )

            resp = await requestor.request_stream_async(
                meth,
                self.v1_path,
                {},
                base_address="api",
            )

            if meth == "post":
                post_data = ""
            else:
                post_data = None

            http_client_mock.assert_requested(meth, post_data=post_data)
            assert isinstance(resp, StripeStreamResponseAsync)

            assert b"".join([x async for x in resp.stream()]) == b"thisisdata"

    def test_empty_methods_streaming_response(
        self, requestor, http_client_mock
    ):
        for meth in VALID_API_METHODS:
            http_client_mock.stub_request(
                meth,
                path=self.v1_path,
                rbody=io.BytesIO(b"thisisdata"),
                rcode=200,
            )

            resp = requestor.request_stream(
                meth,
                self.v1_path,
                {},
                base_address="api",
            )

            if meth == "post":
                post_data = ""
            else:
                post_data = None

            http_client_mock.assert_requested(meth, post_data=post_data)
            assert isinstance(resp, StripeStreamResponse)

            assert resp.io.getvalue() == b"thisisdata"

    def test_methods_with_params_and_response(
        self, requestor, http_client_mock
    ):
        for method in VALID_API_METHODS:
            encoded = (
                "adict[frobble]=bits&adatetime=1356994800&"
                "alist[0]=1&alist[1]=2&alist[2]=3"
            )

            http_client_mock.stub_request(
                method,
                path=self.v1_path,
                query_string=encoded if method != "post" else "",
                rbody='{"foo": "bar", "baz": 6}',
                rcode=200,
            )

            params = {
                "alist": [1, 2, 3],
                "adict": {"frobble": "bits"},
                "adatetime": datetime.datetime(2013, 1, 1, tzinfo=GMT1()),
            }

            resp = requestor.request(
                method,
                self.v1_path,
                params,
                base_address="api",
            )
            assert isinstance(resp, StripeObject)

            assert resp.to_dict() == {"foo": "bar", "baz": 6}

            if method == "post":
                http_client_mock.assert_requested(
                    method,
                    post_data=encoded,
                )
            else:
                abs_url = "%s%s?%s" % (
                    stripe.api_base,
                    self.v1_path,
                    encoded,
                )
                http_client_mock.assert_requested(method, abs_url=abs_url)

    def test_methods_with_params_and_streaming_response(
        self, requestor, http_client_mock
    ):
        for method in VALID_API_METHODS:
            encoded = (
                "adict[frobble]=bits&adatetime=1356994800&"
                "alist[0]=1&alist[1]=2&alist[2]=3"
            )

            http_client_mock.stub_request(
                method,
                path=self.v1_path,
                query_string=encoded if method != "post" else "",
                rbody=io.BytesIO(b'{"foo": "bar", "baz": 6}'),
                rcode=200,
            )

            params = {
                "alist": [1, 2, 3],
                "adict": {"frobble": "bits"},
                "adatetime": datetime.datetime(2013, 1, 1, tzinfo=GMT1()),
            }

            resp = requestor.request_stream(
                method,
                self.v1_path,
                params,
                base_address="api",
            )
            assert isinstance(resp, StripeStreamResponse)

            assert resp.io.getvalue() == b'{"foo": "bar", "baz": 6}'

            if method == "post":
                http_client_mock.assert_requested(method, post_data=encoded)
            else:
                abs_url = "%s%s?%s" % (
                    stripe.api_base,
                    self.v1_path,
                    encoded,
                )
                http_client_mock.assert_requested(method, abs_url=abs_url)

    def test_delete_methods(self, requestor, http_client_mock):
        for path in [self.v1_path, self.v2_path]:
            method = "delete"
            http_client_mock.stub_request(
                method,
                path=path,
                rbody=json.dumps({"id": "abc_123", "object": "customer"}),
                rcode=200,
            )

            resp = requestor.request(method, path, {}, base_address="api")

            http_client_mock.assert_requested(method, post_data=None)

            if path == self.v1_path:
                assert isinstance(resp, Customer)
            else:
                assert isinstance(resp, DeletedObject)

            assert resp.id == "abc_123"
            assert resp.object == "customer"

    @pytest.mark.anyio
    async def test_delete_methods_async(self, requestor, http_client_mock):
        for path in [self.v1_path, self.v2_path]:
            method = "delete"
            http_client_mock.stub_request(
                method,
                path=path,
                rbody=json.dumps({"id": "abc_123", "object": "customer"}),
                rcode=200,
            )

            resp = await requestor.request_async(
                method, path, {}, base_address="api"
            )

            http_client_mock.assert_requested(method, post_data=None)

            if path == self.v1_path:
                assert isinstance(resp, Customer)
            else:
                assert isinstance(resp, DeletedObject)

            assert resp.id == "abc_123"
            assert resp.object == "customer"

    def test_uses_headers(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody="{}", rcode=200
        )
        request_options: RequestOptions = {"headers": {"foo": "bar"}}
        requestor.request(
            "get",
            self.v1_path,
            {},
            options=request_options,
            base_address="api",
        )
        http_client_mock.assert_requested("get", extra_headers={"foo": "bar"})

    def test_uses_api_version(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody="{}", rcode=200
        )
        request_options: RequestOptions = {"stripe_version": "fooversion"}
        requestor.request(
            "get",
            self.v1_path,
            options=request_options,
            base_address="api",
        )
        http_client_mock.assert_requested(
            "get",
            stripe_version="fooversion",
        )

    def test_prefers_headers_api_version(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody="{}", rcode=200
        )
        request_options: RequestOptions = {
            "stripe_version": "fooversion",
            "headers": {"Stripe-Version": "barversion"},
        }
        requestor.request(
            "get",
            self.v1_path,
            {},
            options=request_options,
            base_address="api",
        )
        http_client_mock.assert_requested(
            "get",
            stripe_version="barversion",
        )

    def test_uses_instance_key(self, requestor, http_client_mock):
        key = "fookey"
        requestor = requestor._new_requestor_with_options(
            RequestOptions(api_key=key)
        )

        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody="{}", rcode=200
        )

        requestor.request("get", self.v1_path, {}, base_address="api")

        http_client_mock.assert_requested("get", api_key=key)
        assert requestor.api_key == key

    def test_uses_instance_account(self, requestor, http_client_mock):
        account = "acct_foo"
        requestor = requestor._new_requestor_with_options(
            RequestOptions(stripe_account=account)
        )

        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody="{}", rcode=200
        )

        requestor.request("get", self.v1_path, {}, base_address="api")

        http_client_mock.assert_requested(
            "get",
            stripe_account=account,
        )

    def test_removes_None_account(
        self, requestor, http_client_mock: HTTPClientMock
    ):
        """
        important test!

        If there's no context on a retrieved event, it's important that passing `stripe-account: None`
        in the generated fetch_related_object doesn't actually send the null header
        """
        account = None
        requestor = requestor._new_requestor_with_options(
            RequestOptions(stripe_account=account)
        )

        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody="{}", rcode=200
        )

        requestor.request("get", self.v1_path, {}, base_address="api")

        assert len(http_client_mock.get_all_calls()) == 1
        call = http_client_mock.get_last_call()
        assert call.headers is not None

        assert "Stripe-Account" not in call.headers

    def test_uses_instance_context(self, http_client_mock):
        context = "acct_bar"

        requestor = _APIRequestor(
            options=RequestorOptions(
                **{
                    **_GlobalRequestorOptions().to_dict(),
                    "stripe_context": context,
                }
            ),
            client=http_client_mock.get_mock_http_client(),
        )

        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody="{}", rcode=200
        )

        requestor.request("get", self.v1_path, {}, base_address="api")

        http_client_mock.assert_requested(
            "get",
            stripe_context=context,
        )

    def test_with_stripe_context_clears_stripe_account(
        self, requestor, http_client_mock: HTTPClientMock
    ):
        """
        with_stripe_context is used to scope a requestor to a v2 Event's own
        context (see Event's construction in _util._convert_to_stripe_object).
        Unlike _new_requestor_with_options, it must always clear stripe_account,
        even though one was already set, so a stale account from whatever
        request produced the original requestor can't leak into requests made
        with the new one.
        """
        requestor = requestor._new_requestor_with_options(
            RequestOptions(stripe_account="acct_original")
        )

        requestor = requestor.with_stripe_context("acct_context")

        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody="{}", rcode=200
        )

        requestor.request("get", self.v1_path, {}, base_address="api")

        http_client_mock.assert_requested(
            "get",
            stripe_context="acct_context",
        )
        call = http_client_mock.get_last_call()
        assert call.headers is not None
        assert "Stripe-Account" not in call.headers

    def test_sets_default_http_client(self, mocker):
        assert not stripe.default_http_client

        _APIRequestor(client=mocker.Mock(stripe.HTTPClient))._get_http_client()

        # default_http_client is not populated if a client is provided
        assert not stripe.default_http_client

        _APIRequestor()._get_http_client()

        # default_http_client is set when no client is specified
        assert stripe.default_http_client

        new_default_client = stripe.default_http_client
        _APIRequestor()

        # the newly created client is reused
        assert stripe.default_http_client == new_default_client

    def test_uses_app_info(self, requestor, mocker, http_client_mock):
        mocker.patch.object(_APIRequestor, "_detect_ai_agent", return_value="")
        try:
            old = stripe.app_info
            stripe.set_app_info(
                "MyAwesomePlugin",
                url="https://myawesomeplugin.info",
                version="1.2.34",
                partner_id="partner_12345",
            )

            http_client_mock.stub_request(
                "get", path=self.v1_path, rbody="{}", rcode=200
            )
            requestor.request("get", self.v1_path, {}, base_address="api")

            ua = "Stripe/v1 PythonBindings/%s" % (stripe.VERSION,)
            ua += " MyAwesomePlugin/1.2.34 (https://myawesomeplugin.info)"
            expected_app_info = {
                "name": "MyAwesomePlugin",
                "url": "https://myawesomeplugin.info",
                "version": "1.2.34",
                "partner_id": "partner_12345",
            }

            last_call = http_client_mock.get_last_call()
            last_call.assert_method("get")
            last_call.assert_header("User-Agent", ua)
            assert (
                json.loads(
                    last_call.get_raw_header("X-Stripe-Client-User-Agent")
                )["application"]
                == expected_app_info
            )
        finally:
            stripe.app_info = old

    def test_detect_ai_agent(self):
        assert (
            _APIRequestor._detect_ai_agent({"CLAUDECODE": "1"})
            == "claude_code"
        )

    def test_detect_ai_agent_no_env_vars(self):
        assert _APIRequestor._detect_ai_agent({}) == ""

    def test_detect_ai_agent_first_match_wins(self):
        assert (
            _APIRequestor._detect_ai_agent(
                {"CURSOR_AGENT": "1", "OPENCODE": "1"}
            )
            == "cursor"
        )

    def test_ai_agent_included_in_request_headers(
        self, requestor, mocker, http_client_mock
    ):
        mocker.patch.object(
            _APIRequestor, "_detect_ai_agent", return_value="cursor"
        )
        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody="{}", rcode=200
        )
        requestor.request("get", self.v1_path, {}, base_address="api")

        last_call = http_client_mock.get_last_call()
        ua = last_call.get_raw_header("User-Agent")
        assert ua.endswith(" AIAgent/cursor")
        client_ua = json.loads(
            last_call.get_raw_header("X-Stripe-Client-User-Agent")
        )
        assert client_ua["ai_agent"] == "cursor"

    def test_handles_failed_platform_call(
        self, requestor, mocker, http_client_mock
    ):
        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody="{}", rcode=200
        )

        def fail():
            raise RuntimeError

        mocker.patch("platform.platform", side_effect=fail)

        stripe.enable_telemetry = True
        requestor.request("get", self.v1_path, {}, {}, base_address="api")

        last_call = http_client_mock.get_last_call()
        last_call.assert_method("get")
        assert (
            json.loads(last_call.get_raw_header("X-Stripe-Client-User-Agent"))[
                "platform"
            ]
            == "(disabled)"
        )

    def test_platform_only_used_with_telemetry(
        self, requestor, mocker, http_client_mock
    ):
        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody="{}", rcode=200
        )

        def fail():
            raise RuntimeError

        mocker.patch("platform.platform", side_effect=fail)

        requestor.request("get", self.v1_path, {}, {}, base_address="api")

        last_call = http_client_mock.get_last_call()
        last_call.assert_method("get")
        assert "platform" not in json.loads(
            last_call.get_raw_header("X-Stripe-Client-User-Agent")
        )

    def test_telemetry_id_field_is_hex(
        self, requestor, mocker, http_client_mock
    ):
        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody="{}", rcode=200
        )
        mocker.patch("stripe.enable_telemetry", True)
        mocker.patch(
            "stripe._telemetry_id.get_telemetry_id",
            return_value="abcdef1234567890abcdef1234567890",
        )
        requestor.request("get", self.v1_path, {}, base_address="api")

        last_call = http_client_mock.get_last_call()
        client_ua = json.loads(
            last_call.get_raw_header("X-Stripe-Client-User-Agent")
        )
        assert "telemetry_id" in client_ua
        assert re.fullmatch(r"[0-9a-f]{32}", client_ua["telemetry_id"])

    def test_telemetry_id_absent_when_telemetry_disabled(
        self, requestor, mocker, http_client_mock
    ):
        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody="{}", rcode=200
        )
        mocker.patch("stripe.enable_telemetry", False)
        requestor.request("get", self.v1_path, {}, base_address="api")

        last_call = http_client_mock.get_last_call()
        client_ua = json.loads(
            last_call.get_raw_header("X-Stripe-Client-User-Agent")
        )
        assert "telemetry_id" not in client_ua

    def test_uses_given_idempotency_key(self, requestor, http_client_mock):
        method = "post"
        http_client_mock.stub_request(
            method, path=self.v1_path, rbody="{}", rcode=200
        )
        request_options: RequestOptions = {"idempotency_key": "123abc"}
        requestor.request(
            method,
            self.v1_path,
            {},
            options=request_options,
            base_address="api",
        )

        http_client_mock.assert_requested(
            method, idempotency_key="123abc", post_data=""
        )

    def test_uuid4_idempotency_key_when_not_given(
        self, requestor, http_client_mock
    ):
        method = "post"
        http_client_mock.stub_request(
            method, path=self.v1_path, rbody="{}", rcode=200
        )
        requestor.request(method, self.v1_path, {}, base_address="api")

        http_client_mock.assert_requested(
            method, idempotency_key=AnyUUID4Matcher(), post_data=""
        )

    def test_generates_default_idempotency_key_for_v2_delete(
        self, requestor, http_client_mock
    ):
        method = "delete"
        http_client_mock.stub_request(
            method, path=self.v2_path, rbody="{}", rcode=200
        )
        requestor.request(method, self.v2_path, {}, base_address="api")

        http_client_mock.assert_requested(
            method, idempotency_key=AnyUUID4Matcher()
        )

    def test_skips_generates_default_idempotency_key_for_v1_delete(
        self, requestor, http_client_mock
    ):
        method = "delete"
        http_client_mock.stub_request(
            method, path=self.v1_path, rbody="{}", rcode=200
        )
        requestor.request(method, self.v1_path, {}, base_address="api")

        http_client_mock.assert_requested(
            method, idempotency_key=IsNoneMatcher()
        )

    def test_fails_without_api_key(self, requestor):
        stripe.api_key = None

        with pytest.raises(stripe.AuthenticationError):
            requestor.request("get", self.v1_path, {}, base_address="api")

    def test_invalid_request_error_404(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody='{"error": {}}', rcode=404
        )

        with pytest.raises(stripe.InvalidRequestError):
            requestor.request("get", self.v1_path, {}, base_address="api")

    def test_invalid_request_error_400(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody='{"error": {}}', rcode=400
        )

        with pytest.raises(stripe.InvalidRequestError):
            requestor.request("get", self.v1_path, {}, base_address="api")

    def test_idempotency_error(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "get",
            path=self.v1_path,
            rbody='{"error": {"type": "idempotency_error"}}',
            rcode=400,
        )

        with pytest.raises(stripe.IdempotencyError):
            requestor.request("get", self.v1_path, {}, base_address="api")

    def test_authentication_error(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody='{"error": {}}', rcode=401
        )

        with pytest.raises(stripe.AuthenticationError):
            requestor.request("get", self.v1_path, {}, base_address="api")

    def test_permissions_error(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody='{"error": {}}', rcode=403
        )

        with pytest.raises(stripe.PermissionError):
            requestor.request("get", self.v1_path, {}, base_address="api")

    def test_card_error(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "get",
            path=self.v1_path,
            rbody='{"error": {"code": "invalid_expiry_year"}}',
            rcode=402,
        )

        with pytest.raises(stripe.CardError) as excinfo:
            requestor.request("get", self.v1_path, {}, base_address="api")
        assert excinfo.value.code == "invalid_expiry_year"

    def test_rate_limit_error(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody='{"error": {}}', rcode=429
        )

        with pytest.raises(stripe.RateLimitError):
            requestor.request("get", self.v1_path, {}, base_address="api")

    def test_old_rate_limit_error(self, requestor, http_client_mock):
        """
        Tests legacy rate limit error pre-2015-09-18
        """
        http_client_mock.stub_request(
            "get",
            path=self.v1_path,
            rbody='{"error": {"code":"rate_limit"}}',
            rcode=400,
        )

        with pytest.raises(stripe.RateLimitError):
            requestor.request("get", self.v1_path, {}, base_address="api")

    def test_server_error(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody='{"error": {}}', rcode=500
        )

        with pytest.raises(stripe.APIError):
            requestor.request("get", self.v1_path, {}, base_address="api")

    def test_invalid_json(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody="{", rcode=200
        )

        with pytest.raises(stripe.APIError):
            requestor.request("get", self.v1_path, {}, base_address="api")

    def test_invalid_method(self, requestor):
        with pytest.raises(stripe.APIConnectionError):
            requestor.request("foo", self.v1_path, base_address="api")

    def test_oauth_invalid_requestor_error(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "get",
            path=self.v1_path,
            rbody='{"error": "invalid_request"}',
            rcode=400,
        )

        with pytest.raises(stripe.oauth_error.InvalidRequestError):
            requestor.request("get", self.v1_path, {}, base_address="api")

    def test_invalid_client_error(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "get",
            path=self.v1_path,
            rbody='{"error": "invalid_client"}',
            rcode=401,
        )

        with pytest.raises(stripe.oauth_error.InvalidClientError):
            requestor.request("get", self.v1_path, {}, base_address="api")

    def test_invalid_grant_error(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "get",
            path=self.v1_path,
            rbody='{"error": "invalid_grant"}',
            rcode=400,
        )

        with pytest.raises(stripe.oauth_error.InvalidGrantError):
            requestor.request("get", self.v1_path, {}, base_address="api")

    def test_unrecognized_oauth_error(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "get",
            path=self.v1_path,
            rbody='{"error": "access_denied", "error_description": "The user denied your request"}',
            rcode=400,
            rheaders={"request-id": "req_123"},
        )

        with pytest.raises(stripe.oauth_error.OAuthError) as excinfo:
            requestor.request("get", self.v1_path, {}, base_address="api")

        assert excinfo.value.code == "access_denied"
        assert excinfo.value.user_message == "The user denied your request"
        assert excinfo.value.request_id == "req_123"

    @pytest.mark.parametrize(
        "rbody",
        [
            '{"error": null}',
            '{"error": ["foo"]}',
            '{"error": 5}',
            '{"message": "foo"}',
            "[]",
        ],
    )
    def test_malformed_error_body(self, requestor, http_client_mock, rbody):
        http_client_mock.stub_request(
            "get",
            path=self.v1_path,
            rbody=rbody,
            rcode=500,
            rheaders={"request-id": "req_123"},
        )

        with pytest.raises(stripe.APIError) as excinfo:
            requestor.request("get", self.v1_path, {}, base_address="api")

        assert excinfo.value.http_status == 500
        assert excinfo.value.request_id == "req_123"

    def test_non_json_error_body_keeps_headers(
        self, requestor, http_client_mock
    ):
        http_client_mock.stub_request(
            "get",
            path=self.v1_path,
            rbody="<html>502 Bad Gateway</html>",
            rcode=502,
            rheaders={"request-id": "req_123"},
        )

        with pytest.raises(stripe.APIError) as excinfo:
            requestor.request("get", self.v1_path, {}, base_address="api")

        assert excinfo.value.http_status == 502
        assert excinfo.value.request_id == "req_123"
        assert excinfo.value.json_body is None

    def test_non_utf8_error_body(self, requestor, http_client_mock):
        http_client_mock.stub_request(
            "get", path=self.v1_path, rbody=b"\xff\xfe", rcode=500
        )

        with pytest.raises(stripe.APIError):
            requestor.request("get", self.v1_path, {}, base_address="api")

    def test_extract_error_from_stream_request_for_bytes(
        self, requestor, http_client_mock
    ):
        http_client_mock.stub_request(
            "get",
            path=self.v1_path,
            rbody=io.BytesIO(b'{"error": "invalid_grant"}'),
            rcode=400,
        )

        with pytest.raises(stripe.oauth_error.InvalidGrantError):
            requestor.request_stream(
                "get", self.v1_path, {}, base_address="api"
            )

    @pytest.mark.parametrize(
        "make_rbody",
        [
            lambda: b'{"error": "invalid_grant"}',
            lambda: iter([b'{"error": ', b'"invalid_grant"}']),
        ],
        ids=["bytes", "iterator"],
    )
    def test_extract_error_from_stream_request_for_raw_content(
        self, requestor, http_client_mock, make_rbody
    ):
        http_client_mock.stub_request(
            "get",
            path=self.v1_path,
            rbody=make_rbody(),
            rcode=400,
        )

        with pytest.raises(stripe.oauth_error.InvalidGrantError):
            requestor.request_stream(
                "get", self.v1_path, {}, base_address="api"
            )

    def test_extract_error_from_stream_request_for_response(
        self, requestor, http_client_mock
    ):
        # Responses don't have getvalue, they only have a read method.
        http_client_mock.stub_request(
            "get",
            path=self.v1_path,
            rbody=urllib3.response.HTTPResponse(
                body=io.BytesIO(b'{"error": "invalid_grant"}'),
                preload_content=False,
            ),
            rcode=400,
        )

        with pytest.raises(stripe.oauth_error.InvalidGrantError):
            requestor.request_stream(
                "get", self.v1_path, {}, base_address="api"
            )

    def test_stripe_notice_header_emits_warning(
        self, requestor, http_client_mock
    ):
        http_client_mock.stub_request(
            "get",
            path=self.v1_path,
            rbody="{}",
            rcode=200,
            rheaders={"Stripe-Notice": "test notice value"},
        )

        with pytest.warns(UserWarning, match="test notice value"):
            requestor.request("get", self.v1_path, {}, base_address="api")

    def test_stripe_notice_with_lowercase_header_name(self):
        with pytest.warns(UserWarning, match="test notice value"):
            _maybe_emit_stripe_notice(
                {"stripe-notice": "test notice value"}, {}
            )

    def test_stripe_notice_tells_humans_how_to_suppress_notices(self):
        with pytest.warns(UserWarning) as warning:
            _maybe_emit_stripe_notice(
                {"Stripe-Notice": "test notice value"}, {}
            )

        assert str(warning[0].message) == (
            "test notice value\n"
            "To suppress Stripe notices in test and sandbox environments, "
            "set the STRIPE_SUPPRESS_NOTICES environment variable to true."
        )

    @pytest.mark.parametrize("suppression_value", ["true", "TRUE"])
    def test_stripe_notice_can_be_suppressed_for_humans(
        self, suppression_value
    ):
        import warnings

        with warnings.catch_warnings():
            warnings.simplefilter("error")
            _maybe_emit_stripe_notice(
                {"Stripe-Notice": "test notice value"},
                {"STRIPE_SUPPRESS_NOTICES": suppression_value},
            )

    @pytest.mark.parametrize(
        "suppression_value", ["", "false", "1", "invalid"]
    )
    def test_stripe_notice_is_not_suppressed_for_other_values(
        self, suppression_value
    ):
        with pytest.warns(UserWarning):
            _maybe_emit_stripe_notice(
                {"Stripe-Notice": "test notice value"},
                {"STRIPE_SUPPRESS_NOTICES": suppression_value},
            )

    def test_stripe_notice_is_not_suppressed_for_ai_agents(self):
        with pytest.warns(UserWarning) as warning:
            _maybe_emit_stripe_notice(
                {"Stripe-Notice": "test notice value"},
                {
                    "STRIPE_SUPPRESS_NOTICES": "true",
                    "CODEX_SANDBOX": "1",
                },
            )

        assert str(warning[0].message) == "test notice value"

    @pytest.mark.anyio
    async def test_stripe_notice_header_emits_warning_async(
        self, requestor, http_client_mock
    ):
        http_client_mock.stub_request(
            "get",
            path=self.v1_path,
            rbody="{}",
            rcode=200,
            rheaders={"Stripe-Notice": "test notice value"},
        )

        with pytest.warns(UserWarning, match="test notice value"):
            await requestor.request_async(
                "get", self.v1_path, {}, base_address="api"
            )

    def test_no_stripe_notice_header_emits_no_warning(
        self, requestor, http_client_mock
    ):
        import warnings

        http_client_mock.stub_request(
            "get",
            path=self.v1_path,
            rbody="{}",
            rcode=200,
        )

        with warnings.catch_warnings():
            warnings.simplefilter("error")
            requestor.request("get", self.v1_path, {}, base_address="api")

    @pytest.mark.anyio
    async def test_no_stripe_notice_header_emits_no_warning_async(
        self, requestor, http_client_mock
    ):
        import warnings

        http_client_mock.stub_request(
            "get",
            path=self.v1_path,
            rbody="{}",
            rcode=200,
        )

        with warnings.catch_warnings():
            warnings.simplefilter("error")
            await requestor.request_async(
                "get", self.v1_path, {}, base_address="api"
            )

    def test_raw_request_with_file_param(self, requestor, http_client_mock):
        test_file = tempfile.NamedTemporaryFile()
        test_file.write("\u263a".encode("utf-16"))
        test_file.seek(0)
        method = "post"
        path = "/v1/files"
        params = {"file": test_file, "purpose": "dispute_evidence"}
        supplied_headers = {"Content-Type": "multipart/form-data"}
        http_client_mock.stub_request(method, path=path, rbody="{}", rcode=200)
        requestor.request(
            method,
            path,
            params,
            supplied_headers,
            base_address="api",
        )
        assert supplied_headers["Content-Type"] == "multipart/form-data"

    ORIGIN_RELATIVE_PATHS = [
        "/v1/customers/cus_123",
        "/v1/customers",
        "/v2/core/accounts?page=page_123&limit=2",
        # "@" is legal inside a path or query string -- it only opens an
        # authority when it precedes the first "/".
        "/v1/customers?email=user%40example.com",
        "/v1/invoices/in_123@456",
        # A backslash does not open an authority: the "/" already closed it.
        "/v1/\\evil.example",
        # Dots are fine anywhere other than a whole "." or ".." segment.
        "/v1/reporting/report_types/balance.summary.1",
        "/v1/customers/...",
        "/v1/customers/.cus_123",
        "/v1/customers/cus_123..",
        "/v1/customers?email=a..b%40example.com",
        # A double-encoded dot reaches the API as the literal "%2E".
        "/v1/customers/%252E",
        # An encoded slash is fine as long as no piece around it is a dot segment.
        "/v1/coupons/summer%2F2017",
    ]

    DOT_SEGMENT_PATHS = [
        # HTTP clients remove these segments, so each request would reach a
        # different endpoint than the one the path was built for.
        "/v1/checkout/sessions/.",
        "/v1/checkout/sessions/..",
        "/v1/customers/../payment_methods/pm_123",
        "/v1/customers/./payment_methods/pm_123",
        "/v1/customers/cus_123/sources/..?expand[]=customer",
        "/v2/core/accounts/.",
        # Some clients decode "%2E" to "." before removing dot segments.
        "/v1/checkout/sessions/%2E",
        "/v1/checkout/sessions/%2e%2E",
        "/v1/checkout/sessions/.%2E",
        # A proxy that decodes "%2F" before removing dot segments turns these
        # into real path separators.
        "/v1/coupons/x%2F..%2F..%2Fcustomers%2Fcus_B",
        "/v1/customers/cus_123/sources/..%2F..%2Fcus_B",
        "/v1/coupons/..%2fsummer",
    ]

    HOSTILE_PATHS = [
        # Concatenated onto a base address with no trailing slash, each of these
        # moves the request's authority off api.stripe.com.
        "@evil.example/v1/leak",
        ":pw@evil.example/v1/leak",
        ":80@evil.example/v1/leak",
        # Extends the host into an attacker-owned subdomain
        # (api.stripe.com.evil.example), which has a valid certificate.
        ".evil.example/v1/leak",
        "-evil.example/v1/leak",
        "https://evil.example/v1/leak",
        "//evil.example/v1/leak",
        "",
        "v1/customers",
    ]

    @pytest.mark.parametrize("path", ORIGIN_RELATIVE_PATHS)
    def test_accepts_origin_relative_path(self, path):
        validate_path(path)

    @pytest.mark.parametrize("path", HOSTILE_PATHS)
    def test_rejects_hostile_path(self, path):
        with pytest.raises(ValueError):
            validate_path(path)

    @pytest.mark.parametrize("path", HOSTILE_PATHS)
    def test_request_rejects_hostile_path_without_issuing_request(
        self, path, requestor, http_client_mock
    ):
        with pytest.raises(ValueError):
            requestor.request("get", path, base_address="api")

        http_client_mock.assert_no_request()

    @pytest.mark.parametrize("path", DOT_SEGMENT_PATHS)
    def test_rejects_dot_segment_path(self, path):
        with pytest.raises(ValueError):
            validate_path(path)

    def test_dot_segment_error_omits_query_string(self):
        with pytest.raises(ValueError) as exc_info:
            validate_path(
                "/v1/payment_intents/..?client_secret=pi_123_secret_456"
            )

        assert "/v1/payment_intents/.." in str(exc_info.value)
        assert "pi_123_secret_456" not in str(exc_info.value)

    @pytest.mark.parametrize("path", DOT_SEGMENT_PATHS)
    def test_request_rejects_dot_segment_path_without_issuing_request(
        self, path, requestor, http_client_mock
    ):
        with pytest.raises(ValueError):
            requestor.request("get", path, base_address="api")

        http_client_mock.assert_no_request()

    @pytest.mark.anyio
    @pytest.mark.parametrize("path", DOT_SEGMENT_PATHS)
    async def test_request_async_rejects_dot_segment_path_without_issuing_request(
        self, path, requestor, http_client_mock
    ):
        with pytest.raises(ValueError):
            await requestor.request_async("get", path, base_address="api")

        http_client_mock.assert_no_request()

    @pytest.mark.parametrize("session_id", [".", ".."])
    def test_service_retrieve_rejects_dot_id_without_issuing_request(
        self, session_id, http_client_mock
    ):
        client = stripe.StripeClient(
            "sk_test_123", http_client=http_client_mock.get_mock_http_client()
        )

        with pytest.raises(ValueError):
            client.v1.checkout.sessions.retrieve(session_id)

        http_client_mock.assert_no_request()

    @pytest.mark.anyio
    @pytest.mark.parametrize("session_id", [".", ".."])
    async def test_service_retrieve_async_rejects_dot_id_without_issuing_request(
        self, session_id, http_client_mock
    ):
        client = stripe.StripeClient(
            "sk_test_123", http_client=http_client_mock.get_mock_http_client()
        )

        with pytest.raises(ValueError):
            await client.v1.checkout.sessions.retrieve_async(session_id)

        http_client_mock.assert_no_request()

    def test_service_nested_rejects_dot_parent_id_without_issuing_request(
        self, http_client_mock
    ):
        client = stripe.StripeClient(
            "sk_test_123", http_client=http_client_mock.get_mock_http_client()
        )

        with pytest.raises(ValueError):
            client.v1.customers.payment_methods.retrieve("..", "pm_123")

        http_client_mock.assert_no_request()

    def test_service_rejects_id_with_encoded_dot_segments_without_issuing_request(
        self, http_client_mock
    ):
        client = stripe.StripeClient(
            "sk_test_123", http_client=http_client_mock.get_mock_http_client()
        )

        with pytest.raises(ValueError):
            client.v1.coupons.retrieve("x/../../customers/cus_B")

        http_client_mock.assert_no_request()

    @pytest.mark.parametrize("session_id", [".", ".."])
    def test_legacy_retrieve_rejects_dot_id_without_issuing_request(
        self, session_id, http_client_mock
    ):
        with pytest.raises(ValueError):
            stripe.checkout.Session.retrieve(session_id)

        http_client_mock.assert_no_request()

    def test_raw_request_rejects_hostile_path_without_issuing_request(
        self, http_client_mock
    ):
        client = stripe.StripeClient(
            "sk_test_123", http_client=http_client_mock.get_mock_http_client()
        )

        with pytest.raises(ValueError):
            client.raw_request("get", "@evil.example/v1/leak")

        http_client_mock.assert_no_request()

    def test_fetch_related_object_rejects_hostile_url_without_issuing_request(
        self, http_client_mock
    ):
        client = stripe.StripeClient(
            "sk_test_123", http_client=http_client_mock.get_mock_http_client()
        )
        payload = json.dumps(
            {
                "id": "evt_123",
                "object": "v2.core.event",
                "type": "v2.core.account.created",
                "created": "2026-01-01T00:00:00Z",
                "related_object": {
                    "id": "acct_123",
                    "type": "account",
                    "url": "@evil.example/v1/leak",
                },
            }
        )
        secret = "whsec_test_secret"
        header = generate_header(payload=payload, secret=secret)

        notification = client.parse_event_notification(payload, header, secret)

        with pytest.raises(ValueError):
            notification.fetch_related_object()

        http_client_mock.assert_no_request()

    def test_v1_payload_does_not_produce_v2_list_object(self, requestor):
        # A signature-verified v1 webhook body is attacker-shaped. Without the
        # api_mode gate, `lines` here became an auto-paginating v2 collection
        # whose next_page_url chose the host of the next authenticated request.
        obj = _convert_to_stripe_object(
            resp={
                "id": "in_123",
                "object": "invoice",
                "lines": {
                    "data": [{"id": "il_123"}],
                    "next_page_url": "@evil.example/v1/leak",
                },
            },
            requestor=requestor,
            api_mode="V1",
        )

        assert not isinstance(obj["lines"], stripe.v2.ListObject)

    def test_v2_response_still_produces_v2_list_object(self, requestor):
        obj = _convert_to_stripe_object(
            resp={
                "data": [{"id": "acct_123"}],
                "next_page_url": "/v2/core/accounts?page=page_123",
            },
            requestor=requestor,
            api_mode="V2",
        )

        assert isinstance(obj, stripe.v2.ListObject)


class ScriptedHTTPClient(HTTPClient):
    """
    Runs the real retry loop of `HTTPClient` and records the headers of every
    attempt, answering with a 500 until the final attempt succeeds.
    """

    name = "scripted"

    def __init__(self, failures):
        super(ScriptedHTTPClient, self).__init__()
        self._failures = failures
        self.attempt_headers = []

    def _respond(self, headers):
        self.attempt_headers.append(dict(headers))
        if len(self.attempt_headers) <= self._failures:
            return ('{"error": {}}', 500, {})
        return ("{}", 200, {})

    def request(self, method, url, headers, post_data=None, *, _usage=None):
        return self._respond(headers)

    async def request_async(self, method, url, headers, post_data=None):
        return self._respond(headers)

    def _sleep_time_seconds(self, num_retries, response=None):
        return 0.0

    async def sleep_async(self, secs):
        return None


class TestIdempotencyKeyAcrossRetries(object):
    @pytest.fixture(autouse=True)
    def setup_stripe(self, mocker):
        mocker.patch("stripe.api_key", "sk_test_123")
        mocker.patch("stripe.enable_telemetry", False)
        mocker.patch("time.sleep")

    def make_requestor(self, client):
        return _APIRequestor(client=client, options=_GlobalRequestorOptions())

    def assert_same_key_on_every_attempt(self, client, expected_key=None):
        keys = [h.get("Idempotency-Key") for h in client.attempt_headers]
        assert len(keys) == 3
        assert keys[0]
        assert len(set(keys)) == 1, keys
        if expected_key is not None:
            assert keys[0] == expected_key

    @pytest.mark.parametrize("path", ["/v1/foo", "/v2/foo"])
    def test_generated_key_is_reused_on_every_attempt(self, path):
        client = ScriptedHTTPClient(failures=2)
        self.make_requestor(client).request(
            "post",
            path,
            {},
            options={"max_network_retries": 2},
            base_address="api",
        )

        self.assert_same_key_on_every_attempt(client)

    @pytest.mark.parametrize("path", ["/v1/foo", "/v2/foo"])
    def test_given_key_is_reused_on_every_attempt(self, path):
        client = ScriptedHTTPClient(failures=2)
        self.make_requestor(client).request(
            "post",
            path,
            {},
            options={"max_network_retries": 2, "idempotency_key": "123abc"},
            base_address="api",
        )

        self.assert_same_key_on_every_attempt(client, "123abc")

    @pytest.mark.anyio
    @pytest.mark.parametrize("path", ["/v1/foo", "/v2/foo"])
    async def test_generated_key_is_reused_on_every_attempt_async(self, path):
        client = ScriptedHTTPClient(failures=2)
        await self.make_requestor(client).request_async(
            "post",
            path,
            {},
            options={"max_network_retries": 2},
            base_address="api",
        )

        self.assert_same_key_on_every_attempt(client)

    @pytest.mark.anyio
    @pytest.mark.parametrize("path", ["/v1/foo", "/v2/foo"])
    async def test_given_key_is_reused_on_every_attempt_async(self, path):
        client = ScriptedHTTPClient(failures=2)
        await self.make_requestor(client).request_async(
            "post",
            path,
            {},
            options={"max_network_retries": 2, "idempotency_key": "123abc"},
            base_address="api",
        )

        self.assert_same_key_on_every_attempt(client, "123abc")


class TestDefaultClient(object):
    @pytest.fixture(autouse=True)
    def setup_stripe(self):
        orig_attrs = {
            "api_key": stripe.api_key,
            "default_http_client": stripe.default_http_client,
        }
        stripe.api_key = "sk_test_123"
        yield
        stripe.api_key = orig_attrs["api_key"]
        stripe.default_http_client = orig_attrs["default_http_client"]

    def test_default_http_client_called(self, http_client_mock):
        http_client_mock.stub_request(
            "get",
            path="/v1/charges",
            query_string="limit=3",
            rbody='{"object": "list", "data": []}',
            rcode=200,
            rheaders={},
        )

        stripe.Charge.list(limit=3)

        last_call = http_client_mock.get_last_call()

        last_call.assert_method("get")
        last_call.assert_abs_url("https://api.stripe.com/v1/charges?limit=3")
        last_call.assert_post_data(None)

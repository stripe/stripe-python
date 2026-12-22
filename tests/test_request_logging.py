import json
import logging
from urllib.parse import urlencode

import pytest

import stripe
from stripe._api_requestor import _APIRequestor
from stripe._requestor_options import _GlobalRequestorOptions


class TestRequestLogging:
    CLIENT_SECRET = "pi_123_secret_log_canary"
    CODE = "ac_log_canary"
    REFRESH_TOKEN = "rt_log_canary_request"
    ACCESS_TOKEN = "sk_test_log_canary_access"
    NEW_REFRESH_TOKEN = "rt_log_canary_response"

    @pytest.fixture(autouse=True)
    def setup_stripe(self):
        orig_attrs = {
            "api_key": stripe.api_key,
            "enable_telemetry": stripe.enable_telemetry,
        }
        stripe.api_key = "sk_test_123"
        stripe.enable_telemetry = False
        yield
        stripe.api_key = orig_attrs["api_key"]
        stripe.enable_telemetry = orig_attrs["enable_telemetry"]

    @pytest.fixture
    def requestor(self, http_client_mock):
        return _APIRequestor(
            client=http_client_mock.get_mock_http_client(),
            options=_GlobalRequestorOptions(),
        )

    @pytest.fixture
    def logs(self, caplog):
        caplog.set_level(logging.DEBUG, logger="stripe")

        def _logs(level):
            return [
                record.getMessage()
                for record in caplog.records
                if record.name == "stripe" and record.levelno == level
            ]

        return _logs

    @pytest.fixture
    def stub_retrieve(self, http_client_mock):
        http_client_mock.stub_request(
            "get",
            path="/v1/payment_intents/pi_123",
            query_string=urlencode({"client_secret": self.CLIENT_SECRET}),
            rbody='{"id": "pi_123", "object": "payment_intent"}',
        )

    @pytest.fixture
    def oauth_params(self):
        return {
            "grant_type": "refresh_token",
            "code": self.CODE,
            "refresh_token": self.REFRESH_TOKEN,
        }

    @pytest.fixture
    def stub_oauth_token(self, http_client_mock):
        http_client_mock.stub_request(
            "post",
            path="/oauth/token",
            rbody=json.dumps(
                {
                    "access_token": self.ACCESS_TOKEN,
                    "refresh_token": self.NEW_REFRESH_TOKEN,
                    "stripe_user_id": "acct_123",
                    "livemode": False,
                }
            ),
        )

    def assert_info_logs_omit_query(self, logs, http_client_mock):
        http_client_mock.assert_requested(
            "get",
            path="/v1/payment_intents/pi_123",
            query_string=urlencode({"client_secret": self.CLIENT_SECRET}),
        )
        info = logs(logging.INFO)
        assert len(info) == 2
        for message in info:
            assert self.CLIENT_SECRET not in message
            assert "/v1/payment_intents/pi_123" in message

    def assert_oauth_credentials_redacted(
        self, logs, http_client_mock, oauth_params, resp
    ):
        http_client_mock.assert_requested(
            "post", path="/oauth/token", post_data=urlencode(oauth_params)
        )
        assert resp.access_token == self.ACCESS_TOKEN
        assert resp.refresh_token == self.NEW_REFRESH_TOKEN

        debug = "\n".join(logs(logging.DEBUG))
        for secret in (
            self.CODE,
            self.REFRESH_TOKEN,
            self.ACCESS_TOKEN,
            self.NEW_REFRESH_TOKEN,
        ):
            assert secret not in debug
        assert "grant_type=refresh_token" in debug
        assert "code=[redacted]" in debug
        assert "refresh_token=[redacted]" in debug
        assert '"access_token": "[redacted]"' in debug
        assert '"refresh_token": "[redacted]"' in debug
        assert '"stripe_user_id": "acct_123"' in debug

    def test_info_logs_omit_query(
        self, requestor, http_client_mock, logs, stub_retrieve
    ):
        requestor.request(
            "get",
            "/v1/payment_intents/pi_123",
            {"client_secret": self.CLIENT_SECRET},
            base_address="api",
        )

        self.assert_info_logs_omit_query(logs, http_client_mock)

    @pytest.mark.anyio
    async def test_info_logs_omit_query_async(
        self, requestor, http_client_mock, logs, stub_retrieve
    ):
        await requestor.request_async(
            "get",
            "/v1/payment_intents/pi_123",
            {"client_secret": self.CLIENT_SECRET},
            base_address="api",
        )

        self.assert_info_logs_omit_query(logs, http_client_mock)

    def test_debug_logs_redact_oauth_token_credentials(
        self, requestor, http_client_mock, logs, oauth_params, stub_oauth_token
    ):
        resp = requestor.request(
            "post", "/oauth/token", oauth_params, base_address="connect"
        )

        self.assert_oauth_credentials_redacted(
            logs, http_client_mock, oauth_params, resp
        )

    @pytest.mark.anyio
    async def test_debug_logs_redact_oauth_token_credentials_async(
        self, requestor, http_client_mock, logs, oauth_params, stub_oauth_token
    ):
        resp = await requestor.request_async(
            "post", "/oauth/token", oauth_params, base_address="connect"
        )

        self.assert_oauth_credentials_redacted(
            logs, http_client_mock, oauth_params, resp
        )

    def test_debug_logs_keep_other_requests_unchanged(
        self, requestor, http_client_mock, logs
    ):
        http_client_mock.stub_request(
            "post",
            path="/v1/foo",
            rbody='{"object": "foo", "refresh_token": "rt_not_oauth"}',
        )

        requestor.request(
            "post", "/v1/foo", {"code": "not_oauth"}, base_address="api"
        )

        debug = "\n".join(logs(logging.DEBUG))
        assert "code=not_oauth" in debug
        assert "rt_not_oauth" in debug

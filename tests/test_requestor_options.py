import json
import pickle

from fastapi.encoders import jsonable_encoder

import stripe
from stripe._requestor_options import (
    RequestorOptions,
    _GlobalRequestorOptions,
)


class TestRequestorOptions(object):
    def test_fastapi_json_omits_api_key(self):
        api_key = "sk_test_options_json"
        requestor = RequestorOptions(
            api_key=api_key,
            stripe_account="acct_123",
        )

        encoded = jsonable_encoder(requestor)
        assert "api_key" not in encoded
        assert encoded["stripe_account"] == "acct_123"
        assert requestor.api_key == api_key
        assert requestor.to_dict()["api_key"] == api_key

    def test_fastapi_json_omits_client_and_event_api_key(self):
        api_key = "sk_test_client_json"
        # An explicit transport with serializable state lets the encoder
        # traverse the client without failing on RequestsClient internals.
        client = stripe.StripeClient(api_key, http_client=stripe.HTTPClient())
        event = client.parse_event_notification_without_verification(
            json.dumps(
                {
                    "id": "evt_123",
                    "object": "v2.core.event",
                    "type": "v1.billing.meter.error_report_triggered",
                    "created": "2026-12-01T00:00:00Z",
                    "context": "acct_123",
                    "related_object": {
                        "id": "mtr_123",
                        "type": "billing.meter",
                        "url": "/v1/billing/meters/mtr_123",
                    },
                }
            )
        )

        assert api_key not in json.dumps(jsonable_encoder(client))
        encoded = jsonable_encoder(event)
        assert encoded["id"] == "evt_123"
        assert api_key not in json.dumps(encoded)

    def test_legacy_pickle_state_restores_key_outside_instance_dict(self):
        state = RequestorOptions(
            api_key="sk_test_legacy_options",
            stripe_account="acct_123",
        ).to_dict()

        class LegacyOptionsPickle:
            def __reduce__(self):
                return RequestorOptions, (), state

        restored = pickle.loads(pickle.dumps(LegacyOptionsPickle()))

        assert restored.to_dict() == state
        assert "api_key" not in jsonable_encoder(restored)

    def test_pickle_round_trip_keeps_configuration(self):
        requestor = RequestorOptions(api_key="sk_test_pickle_options")
        global_options = _GlobalRequestorOptions()

        restored = pickle.loads(pickle.dumps(requestor))
        restored_global = pickle.loads(pickle.dumps(global_options))

        assert restored.to_dict() == requestor.to_dict()
        assert restored_global.to_dict() == global_options.to_dict()
        assert "api_key" not in jsonable_encoder(restored_global)

    def test_to_dict(self):
        requestor = RequestorOptions(
            api_key="sk_test_123",
            stripe_account="acct_123",
            stripe_context="wksp_123",
            stripe_version="2019-12-03",
            base_addresses={
                "api": "https://api.example.com",
                "connect": "https://connect.example.com",
                "files": "https://files.example.com",
            },
            max_network_retries=3,
        )
        assert requestor.to_dict() == {
            "api_key": "sk_test_123",
            "stripe_account": "acct_123",
            "stripe_context": "wksp_123",
            "stripe_version": "2019-12-03",
            "base_addresses": {
                "api": "https://api.example.com",
                "connect": "https://connect.example.com",
                "files": "https://files.example.com",
            },
            "max_network_retries": 3,
        }

    def test_global_options_get_updated(
        self,
    ):
        global_options = _GlobalRequestorOptions()
        orig_api_key = stripe.api_key
        orig_api_base = stripe.api_base
        orig_connect_base = stripe.connect_api_base
        orig_upload_base = stripe.upload_api_base
        orig_meter_events_base = stripe.meter_events_api_base
        orig_max_network_retries = stripe.max_network_retries
        assert global_options.api_key == orig_api_key
        assert global_options.base_addresses["api"] == orig_api_base
        assert global_options.base_addresses["connect"] == orig_connect_base
        assert global_options.base_addresses["files"] == orig_upload_base
        assert (
            global_options.base_addresses["meter_events"]
            == orig_meter_events_base
        )
        assert global_options.stripe_account is None
        stripe.api_key = "sk_test_555555555"
        stripe.api_base = "https://api.example.com"
        stripe.connect_api_base = "https://connect.example.com"
        stripe.upload_api_base = "https://upload.example.com"
        stripe.meter_events_api_base = "https://meter-events.example.com"
        stripe.max_network_retries = 3
        assert global_options.api_key == "sk_test_555555555"
        assert (
            global_options.base_addresses["api"] == "https://api.example.com"
        )
        assert (
            global_options.base_addresses["connect"]
            == "https://connect.example.com"
        )
        assert (
            global_options.base_addresses["files"]
            == "https://upload.example.com"
        )
        assert (
            global_options.base_addresses["meter_events"]
            == "https://meter-events.example.com"
        )
        assert global_options.stripe_account is None
        assert global_options.max_network_retries == 3
        stripe.api_key = orig_api_key
        stripe.api_base = orig_api_base
        stripe.connect_api_base = orig_connect_base
        stripe.upload_api_base = orig_upload_base
        stripe.meter_events_api_base = orig_meter_events_base
        stripe.max_network_retries = orig_max_network_retries

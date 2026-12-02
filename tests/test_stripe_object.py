import datetime
from decimal import Decimal
import json
import pickle
from copy import copy, deepcopy

import pytest

import stripe
from stripe._invoice import Invoice
from stripe._stripe_object import API_KEY_SERIALIZATION_CONSTANT, StripeObject

# We use this because it has a map, "restriction.currency_options" from string -> CurrencyOptions nested class.
SAMPLE_PROMOTION_CODE = json.loads(
    """{
  "id": "promo_1NzO4FIFdHa3DensTcbAA0mz",
  "object": "promotion_code",
  "restrictions": {
    "currency_options": {
      "gbp": {
        "minimum_amount": 10
      },
      "usd": {
        "minimum_amount": 5
      }
    }
  }
}
"""
)

SAMPLE_INVOICE = json.loads(
    """{
  "id": "in_xyz",
  "object": "invoice",
  "automatic_tax": {
    "enabled": false,
    "status": null
  },
  "created": 1694725031,
  "lines": {
    "object": "list",
    "data": [
      {
        "id": "sli_xyz",
        "object": "line_item",
        "period": {
          "end": 1697316491,
          "start": 1694724491
        },
        "plan": {
          "id": "price_xyz",
          "object": "plan"
        },
        "price": {
          "id": "price_xyz",
          "object": "price",
          "billing_scheme": "per_unit",
          "recurring": {
            "aggregate_usage": null,
            "interval": "month",
            "interval_count": 1,
            "trial_period_days": null,
            "usage_type": "licensed"
          }
        }
      }
    ],
    "has_more": false,
    "total_count": 1,
    "url": "/v1/invoices/in_1NqMb5IFdHa3DenshEllwgEX/lines"
  },
  "livemode": false,
  "next_payment_attempt": null,
  "shipping_cost": {
    "taxes": [{"amount": 10, "rate": {"id": "rate_xyz", "object": "tax_rate", "active": false}}]
  }
}
"""
)


class TestStripeObject(object):
    def test_initializes_with_parameters(self):
        obj = StripeObject("foo", "bar", myparam=5, yourparam="boo")

        assert obj.id == "foo"
        assert obj.api_key == "bar"

    def test_access(self):
        obj = StripeObject("myid", "mykey", myparam=5)

        # Empty
        with pytest.raises(AttributeError):
            obj.myattr
        with pytest.raises(KeyError):
            obj["myattr"]
        assert getattr(obj, "myattr", "def") == "def"
        assert "myattr" not in obj

        # Setters
        obj.myattr = "myval"
        obj["myitem"] = "itval"
        obj.mydef = getattr(obj, "mydef", "sdef")
        assert obj.mydef == "sdef"

        # Getters
        assert obj.myattr == "myval"
        assert obj["myattr"] == "myval"

        assert sorted(obj.to_dict().keys()) == [
            "id",
            "myattr",
            "mydef",
            "myitem",
        ]

        assert sorted(obj.to_dict().values()) == [
            "itval",
            "myid",
            "myval",
            "sdef",
        ]

        # Illegal operations
        with pytest.raises(ValueError):
            obj.foo = ""

    def test_access_request_field(self):
        obj = StripeObject.construct_from(
            {"request": {"id": "req_123"}}, "mykey"
        )

        assert obj.request.id == "req_123"

    def test_refresh_from(self, mocker):
        obj = StripeObject.construct_from(
            {"foo": "bar", "trans": "me"}, "mykey"
        )

        assert obj.api_key == "mykey"
        assert obj.foo == "bar"
        assert obj["trans"] == "me"
        assert obj.stripe_version is stripe.api_version
        assert obj.stripe_account is None
        assert obj.last_response is None

        last_response = mocker.Mock()
        obj.refresh_from(
            {"foo": "baz", "johnny": 5},
            "key2",
            stripe_version="2017-08-15",
            stripe_account="acct_foo",
            last_response=last_response,
        )

        assert obj.johnny == 5
        assert obj.foo == "baz"
        with pytest.raises(AttributeError):
            obj.trans
        assert obj.api_key == "key2"
        assert obj.stripe_version == "2017-08-15"
        assert obj.stripe_account == "acct_foo"
        assert obj.last_response == last_response

        obj.refresh_from(
            {"trans": 4, "metadata": {"amount": 42}}, "key2", True
        )

        assert obj.foo == "baz"
        assert obj.trans == 4

    def test_passing_nested_refresh(self):
        obj = StripeObject.construct_from(
            {"foos": {"type": "list", "data": [{"id": "nested"}]}},
            "key",
            stripe_account="acct_foo",
        )

        nested = obj.foos.data[0]

        assert obj.api_key == "key"
        assert nested.id == "nested"
        assert nested.api_key == "key"
        assert nested.stripe_account == "acct_foo"

    def test_refresh_from_nested_object(self):
        obj = stripe.Invoice.construct_from(SAMPLE_INVOICE, "key")

        assert len(obj.lines) == 1
        # Does a list get deserialized to the correct class?
        assert isinstance(obj.lines, stripe.ListObject)
        # Do items within a list get deserialized to the correct class?
        assert isinstance(obj.lines.data[0], stripe.InvoiceLineItem)
        # Do references to other top-level resources get deserialized to the correct class?
        assert isinstance(obj.lines.data[0].price, stripe.Price)
        assert obj.lines.data[0].price.billing_scheme == "per_unit"
        # Do inner classes on referenced top-level resources get deserialized to the correct inner class.
        assert isinstance(
            obj.lines.data[0].price.recurring, stripe.Price.Recurring
        )
        assert isinstance(
            obj.lines.data[0].price.recurring, stripe.Price.Recurring
        )

        # Test: do nested objects get deserialized to the correct inner class?
        assert isinstance(obj.automatic_tax, stripe.Invoice.AutomaticTax)
        assert isinstance(obj.shipping_cost, stripe.Invoice.ShippingCost)
        # Test: do nested objects inside lists get deserialized to the correct inner class?
        assert isinstance(
            obj.shipping_cost.taxes[0], stripe.Invoice.ShippingCost.Tax
        )

    def test_refresh_from_nested_object_can_be_paged(self):
        obj = stripe.Invoice.construct_from(SAMPLE_INVOICE, "key")

        assert len(obj.lines) == 1
        assert isinstance(obj.lines, stripe.ListObject)
        seen = [item["id"] for item in obj.lines.auto_paging_iter()]

        assert seen == ["sli_xyz"]

        assert isinstance(obj.lines.data[0], stripe.InvoiceLineItem)
        assert isinstance(obj.lines.data[0].price, StripeObject)
        assert isinstance(obj.lines.data[0].price, stripe.Price)
        assert obj.lines.data[0].price.billing_scheme == "per_unit"

    def test_refresh_on_map_to_nested_object(self):
        obj = stripe.PromotionCode.construct_from(SAMPLE_PROMOTION_CODE, "key")

        assert isinstance(
            obj.restrictions.currency_options,
            dict,
        )
        assert not isinstance(
            obj.restrictions.currency_options,
            StripeObject,
        )
        assert isinstance(
            obj.restrictions.currency_options["gbp"],
            stripe.PromotionCode.Restrictions.CurrencyOptions,
        )

    def test_map_to_nested_object_is_serializable(self):
        obj = stripe.PromotionCode.construct_from(SAMPLE_PROMOTION_CODE, "key")

        assert json.loads(str(obj)) == SAMPLE_PROMOTION_CODE
        assert json.loads(json.dumps(obj.to_dict())) == SAMPLE_PROMOTION_CODE
        assert (
            type(obj.to_dict()["restrictions"]["currency_options"]["gbp"])
            is dict
        )

    def test_refresh_on_null_map_to_nested_object(self):
        obj = stripe.PromotionCode.construct_from(
            {
                "id": "promo_123",
                "object": "promotion_code",
                "restrictions": {"currency_options": None},
            },
            "key",
        )

        assert obj.restrictions.currency_options is None

    def test_to_json(self):
        obj = StripeObject.construct_from(SAMPLE_INVOICE, "key")

        self.check_invoice_data(json.loads(str(obj)))

    def check_invoice_data(self, data):
        # Check rough structure
        assert len(list(data.keys())) == 8
        assert len(list(data["lines"]["data"][0].keys())) == 5
        assert len(data["lines"]["data"]) == 1

        # Check various data types
        assert data["created"] == 1694725031
        assert data["next_payment_attempt"] is None
        assert data["livemode"] is False
        assert (
            data["lines"]["data"][0]["price"]["billing_scheme"] == "per_unit"
        )

    def test_repr(self):
        obj = StripeObject("foo", "bar", myparam=5)

        obj["object"] = "\u4e00boo\u1f00"
        obj.date = datetime.datetime.fromtimestamp(1511136000)
        obj.dec = Decimal("1.23")

        res = repr(obj)

        assert "<StripeObject \u4e00boo\u1f00" in res
        assert "id=foo" in res
        assert '"date": 1511136000' in res
        assert '"dec": "1.23"' in res

    @pytest.mark.parametrize("protocol", range(pickle.HIGHEST_PROTOCOL + 1))
    @pytest.mark.parametrize(
        "destination_key", [None, "destination-key-sentinel"]
    )
    def test_pickling(self, protocol, destination_key, monkeypatch):
        obj = stripe.Customer.construct_from(
            {
                "id": "resource",
                "object": "customer",
                "description": "example",
                "metadata": {"emptystring": ""},
            },
            "producer-key-sentinel",
            stripe_version="2017-08-15",
            stripe_account="example-account",
        )
        obj.metadata.api_key = "nested-key-sentinel"
        nested = stripe.Customer.construct_from(
            {"id": "nested-resource", "object": "customer"},
            "nested-key-sentinel",
            stripe_version="2018-02-28",
            stripe_account="nested-example-account",
        )
        obj.containers = [{"nested": nested}]
        original_requestor = obj._requestor
        payload = obj.to_dict()

        for value in (obj.metadata, obj):
            assert value.__reduce__()[1][1] == API_KEY_SERIALIZATION_CONSTANT
            pickled = pickle.dumps(value, protocol=protocol)
            assert b"producer-key-sentinel" not in pickled
            assert b"nested-key-sentinel" not in pickled

        monkeypatch.setattr(stripe, "api_key", destination_key)
        restored = pickle.loads(pickled)

        assert type(restored) is stripe.Customer
        assert restored.to_dict() == payload
        for value in (restored, restored.metadata):
            assert value.api_key == API_KEY_SERIALIZATION_CONSTANT
            assert value.stripe_version == "2017-08-15"
            assert value.stripe_account == "example-account"
        assert obj.api_key == "producer-key-sentinel"
        assert obj.metadata.api_key == "nested-key-sentinel"
        assert obj._requestor is original_requestor
        assert obj.to_dict() == payload

        restored_nested = restored.containers[0]["nested"]
        assert restored_nested.api_key == API_KEY_SERIALIZATION_CONSTANT
        assert restored_nested.stripe_account == "nested-example-account"
        assert restored_nested.stripe_version == "2018-02-28"

        restored.reattach_api_key("reattached-key-sentinel")
        for value in (restored, restored.metadata, restored_nested):
            assert value.api_key == "reattached-key-sentinel"
        assert restored_nested.stripe_account == "nested-example-account"
        assert restored_nested.stripe_version == "2018-02-28"
        assert stripe.api_key == destination_key

        pickled = pickle.dumps(restored, protocol=protocol)
        for key in (
            b"producer-key-sentinel",
            b"nested-key-sentinel",
            b"destination-key-sentinel",
            b"reattached-key-sentinel",
        ):
            assert key not in pickled

    def test_pickling_verified_webhook(self, monkeypatch):
        payload = json.dumps(
            {
                "object": "event",
                "data": {
                    "object": {"object": "customer", "metadata": {"empty": ""}}
                },
            }
        )
        monkeypatch.setattr(stripe, "api_key", "producer-key-sentinel")
        signature = stripe.WebhookSignature.generate_signature_header(
            payload, "webhook-test-secret"
        )
        event = stripe.Webhook.construct_event(
            payload, signature, "webhook-test-secret"
        )
        pickled = pickle.dumps(event)
        assert b"producer-key-sentinel" not in pickled
        monkeypatch.setattr(stripe, "api_key", "destination-key-sentinel")
        restored = pickle.loads(pickled)

        assert type(restored) is stripe.Event
        assert type(restored.data.object) is stripe.Customer
        assert restored.to_dict() == event.to_dict()
        for value in (
            restored,
            restored.data,
            restored.data.object,
            restored.data.object.metadata,
        ):
            assert value.api_key == API_KEY_SERIALIZATION_CONSTANT
        assert event.api_key == "producer-key-sentinel"

    @pytest.fixture
    def restored_customer(self, monkeypatch):
        obj = stripe.Customer.construct_from(
            {"id": "resource", "object": "customer"},
            "producer-key-sentinel",
            stripe_account="example-account",
        )
        monkeypatch.setattr(stripe, "api_key", None)
        return pickle.loads(pickle.dumps(obj))

    @pytest.mark.parametrize("global_key", [None, "global-key-sentinel"])
    @pytest.mark.parametrize("per_call_key", [None, "per-call-key-sentinel"])
    def test_restored_delete_requires_reattachment(
        self,
        http_client_mock,
        restored_customer,
        monkeypatch,
        global_key,
        per_call_key,
    ):
        monkeypatch.setattr(stripe, "api_key", global_key)
        with pytest.raises(
            stripe.AuthenticationError, match="reattach_api_key"
        ):
            restored_customer.delete(api_key=per_call_key)
        http_client_mock.assert_no_request()

    def test_reattach_api_key(self, http_client_mock, restored_customer):
        restored_customer.reattach_api_key("worker-key-sentinel")
        http_client_mock.stub_request(
            "get",
            path="/v1/customers/resource",
            rbody='{"id": "resource", "object": "customer"}',
        )
        restored_customer.refresh()
        http_client_mock.assert_requested(
            "get",
            path="/v1/customers/resource",
            api_key="worker-key-sentinel",
            stripe_account="example-account",
        )
        assert (
            pickle.loads(pickle.dumps(restored_customer)).api_key
            == API_KEY_SERIALIZATION_CONSTANT
        )

    @pytest.mark.parametrize(
        "key", [None, "", " ", 123, API_KEY_SERIALIZATION_CONSTANT]
    )
    def test_reattach_api_key_rejects_invalid_keys(
        self, restored_customer, key
    ):
        with pytest.raises(ValueError, match="api_key"):
            restored_customer.reattach_api_key(key)
        assert restored_customer.api_key == API_KEY_SERIALIZATION_CONSTANT

    def test_reattach_api_key_rejects_attached_objects(
        self, restored_customer
    ):
        with pytest.raises(ValueError, match="only be reattached"):
            stripe.Customer("cus_123").reattach_api_key("key")
        restored_customer.reattach_api_key("key")
        with pytest.raises(ValueError, match="only be reattached"):
            restored_customer.reattach_api_key("other-key")
        assert restored_customer.api_key == "key"

    def test_reattach_api_key_handles_cycles_and_attached_children(
        self, restored_customer
    ):
        attached = StripeObject(api_key="child-key")
        restored_customer._data["nested"] = [
            restored_customer,
            {"attached": attached},
        ]
        restored_customer.reattach_api_key("key")
        assert restored_customer.api_key == "key"
        assert attached.api_key == "child-key"

    @pytest.mark.parametrize("copy_method", [copy, deepcopy])
    def test_copy_detached_object(
        self, restored_customer, monkeypatch, copy_method
    ):
        monkeypatch.setattr(stripe, "api_key", "global-key")
        copied = copy_method(restored_customer)
        assert copied.api_key == API_KEY_SERIALIZATION_CONSTANT
        assert copied.stripe_account == "example-account"
        with pytest.raises(
            stripe.AuthenticationError, match="reattach_api_key"
        ):
            copied._request(
                "get", "/v1/customers/resource", base_address="api"
            )

    @pytest.mark.parametrize("method", ["_request", "_request_stream"])
    @pytest.mark.parametrize("per_call_key", [None, "per-call-key-sentinel"])
    def test_detached_request_guard(
        self, restored_customer, method, http_client_mock, per_call_key
    ):
        with pytest.raises(
            stripe.AuthenticationError, match="reattach_api_key"
        ):
            getattr(restored_customer, method)(
                "get",
                "/v1/customers/resource",
                params={"api_key": per_call_key},
            )
        http_client_mock.assert_no_request()

    @pytest.mark.anyio
    @pytest.mark.parametrize(
        "method", ["_request_async", "_request_stream_async"]
    )
    @pytest.mark.parametrize("per_call_key", [None, "per-call-key-sentinel"])
    async def test_detached_async_request_guard(
        self, restored_customer, method, http_client_mock, per_call_key
    ):
        with pytest.raises(
            stripe.AuthenticationError, match="reattach_api_key"
        ):
            await getattr(restored_customer, method)(
                "get",
                "/v1/customers/resource",
                params={"api_key": per_call_key},
            )
        http_client_mock.assert_no_request()

    def test_detached_option_setters_require_reattachment(
        self, restored_customer
    ):
        with pytest.raises(
            stripe.AuthenticationError, match="reattach_api_key"
        ):
            restored_customer.api_key = "key"
        with pytest.raises(
            stripe.AuthenticationError, match="reattach_api_key"
        ):
            restored_customer.refresh_from({}, api_key="key")

    def test_restored_refresh_uses_reattached_api_key(
        self, http_client_mock, restored_customer
    ):
        restored_customer.reattach_api_key("worker-key-sentinel")
        http_client_mock.stub_request(
            "get",
            path="/v1/customers/resource",
            rbody='{"id": "resource", "object": "customer", "description": "refreshed"}',
        )

        assert restored_customer.refresh() is restored_customer

        http_client_mock.assert_requested(
            "get",
            path="/v1/customers/resource",
            api_key="worker-key-sentinel",
            stripe_account="example-account",
        )
        assert restored_customer.description == "refreshed"
        assert stripe.api_key is None
        assert b"worker-key-sentinel" not in pickle.dumps(restored_customer)

    @pytest.mark.anyio
    async def test_restored_refresh_async_uses_reattached_api_key(
        self, http_client_mock, restored_customer
    ):
        restored_customer.reattach_api_key("worker-key-sentinel")
        http_client_mock.stub_request(
            "get",
            path="/v1/customers/resource",
            rbody='{"id": "resource", "object": "customer"}',
        )

        await restored_customer.refresh_async()

        http_client_mock.assert_requested(
            "get",
            path="/v1/customers/resource",
            api_key="worker-key-sentinel",
            stripe_account="example-account",
        )

    def test_refresh_preserves_retrieve_params(self, http_client_mock):
        obj = stripe.Customer(
            "resource", "producer-key-sentinel", expand=["sources"]
        )
        http_client_mock.stub_request(
            "get",
            path="/v1/customers/resource",
            query_string="expand[0]=sources",
            rbody='{"id": "resource", "object": "customer"}',
        )

        obj.refresh()

        http_client_mock.assert_requested(
            "get",
            path="/v1/customers/resource",
            query_string="expand[0]=sources",
            api_key="producer-key-sentinel",
        )

    def test_restored_refresh_preserves_scope_and_expand(
        self, http_client_mock
    ):
        http_client_mock.stub_request(
            "get",
            path="/v1/customers/resource",
            query_string="expand[0]=sources",
            rbody='{"id": "resource", "object": "customer"}',
        )
        customer = stripe.Customer.retrieve(
            "resource",
            api_key="producer-key-sentinel",
            stripe_account="acct_saved",
            stripe_context=stripe.StripeContext.parse("acct_saved/acct_child"),
            stripe_version="2017-08-15",
            headers={"X-Custom": "one-shot-header-sentinel"},
            expand=["sources"],
        )
        serialized = pickle.dumps(customer)
        assert b"producer-key-sentinel" not in serialized
        assert b"one-shot-header-sentinel" not in serialized

        restored = pickle.loads(serialized)
        restored.reattach_api_key("worker-key-sentinel")
        restored.refresh()

        request = http_client_mock.get_last_call()
        request.check(
            method="get",
            path="/v1/customers/resource",
            query_string="expand[0]=sources",
            api_key="worker-key-sentinel",
            stripe_account="acct_saved",
            stripe_context="acct_saved/acct_child",
            stripe_version="2017-08-15",
        )
        assert request.get_raw_header("X-Custom") is None

    def test_restored_refresh_preserves_requestor_context(
        self, http_client_mock
    ):
        http_client_mock.stub_request(
            "get",
            path="/v1/customers/resource",
            rbody='{"id": "resource", "object": "customer"}',
        )
        client = stripe.StripeClient(
            "producer-key-sentinel",
            stripe_context="acct_saved",
            http_client=http_client_mock.get_mock_http_client(),
        )
        customer = client.v1.customers.retrieve("resource")

        restored = pickle.loads(pickle.dumps(customer))
        restored.reattach_api_key("worker-key-sentinel")
        restored.refresh()

        http_client_mock.get_last_call().check(
            api_key="worker-key-sentinel",
            stripe_context="acct_saved",
        )

    def test_restored_refresh_does_not_inherit_global_api_version(
        self, http_client_mock, monkeypatch
    ):
        monkeypatch.setattr(stripe, "api_version", None)
        customer = stripe.Customer("resource", api_key="producer-key-sentinel")
        serialized = pickle.dumps(customer)

        monkeypatch.setattr(stripe, "api_version", "2018-02-28")
        restored = pickle.loads(serialized)
        restored.reattach_api_key("worker-key-sentinel")
        http_client_mock.stub_request(
            "get",
            path="/v1/customers/resource",
            rbody='{"id": "resource", "object": "customer"}',
        )

        restored.refresh()

        request = http_client_mock.get_last_call()
        request.check(
            method="get",
            path="/v1/customers/resource",
            api_key="worker-key-sentinel",
        )
        assert request.get_raw_header("Stripe-Version") is None

    def test_new_pickle_remains_readable_by_legacy_reader(self, monkeypatch):
        customer = stripe.Customer(
            "resource", api_key="producer-key-sentinel", expand=["sources"]
        )
        customer.description = "An example customer"
        serialized = pickle.dumps(customer)

        def legacy_setstate(self, state):
            self._data.update(state)
            self._unsaved_values.update(state.keys())

        monkeypatch.setattr(StripeObject, "__setstate__", legacy_setstate)
        restored = pickle.loads(serialized)

        assert restored.to_dict() == {
            "id": "resource",
            "description": "An example customer",
        }

    @pytest.mark.parametrize("saved_version", [None, "2017-08-15"])
    def test_legacy_pickle_remains_readable(
        self, http_client_mock, monkeypatch, saved_version
    ):
        class LegacyCustomerPickle:
            def __reduce__(self):
                return (
                    stripe.Customer,
                    (
                        "resource",
                        API_KEY_SERIALIZATION_CONSTANT,
                        saved_version,
                        "acct_saved",
                    ),
                    {"id": "resource", "object": "customer"},
                )

        monkeypatch.setattr(stripe, "api_version", None)
        restored = pickle.loads(pickle.dumps(LegacyCustomerPickle()))
        with pytest.raises(
            stripe.AuthenticationError, match="reattach_api_key"
        ):
            restored.refresh()
        http_client_mock.assert_no_request()

        monkeypatch.setattr(stripe, "api_version", "2018-02-28")
        restored.reattach_api_key("worker-key-sentinel")
        http_client_mock.stub_request(
            "get",
            path="/v1/customers/resource",
            rbody='{"id": "resource", "object": "customer"}',
        )
        restored.refresh()
        http_client_mock.assert_requested(
            "get",
            path="/v1/customers/resource",
            api_key="worker-key-sentinel",
            stripe_account="acct_saved",
            stripe_version=saved_version or "2018-02-28",
        )

    def test_restored_save_uses_reattached_api_key(
        self, http_client_mock, restored_customer
    ):
        restored_customer.reattach_api_key("worker-key-sentinel")
        restored_customer.description = "changed"
        http_client_mock.stub_request(
            "post",
            path="/v1/customers/resource",
            rbody='{"id": "resource", "object": "customer", "description": "changed"}',
        )

        restored_customer.save()

        http_client_mock.assert_requested(
            "post",
            path="/v1/customers/resource",
            api_key="worker-key-sentinel",
            stripe_account="example-account",
        )

    def test_save_keeps_positional_idempotency_key(
        self, http_client_mock, restored_customer
    ):
        restored_customer.reattach_api_key("worker-key-sentinel")
        restored_customer.description = "changed"
        http_client_mock.stub_request(
            "post",
            path="/v1/customers/resource",
            rbody='{"id": "resource", "object": "customer", "description": "changed"}',
        )

        restored_customer.save("idempotency-sentinel")

        http_client_mock.assert_requested(
            "post",
            path="/v1/customers/resource",
            api_key="worker-key-sentinel",
            idempotency_key="idempotency-sentinel",
        )

    def test_restored_delete_uses_reattached_api_key(
        self, http_client_mock, restored_customer
    ):
        restored_customer.reattach_api_key("worker-key-sentinel")
        http_client_mock.stub_request(
            "delete",
            path="/v1/customers/resource",
            rbody='{"id": "resource", "object": "customer", "deleted": true}',
        )

        restored_customer.delete(api_key="worker-key-sentinel")

        http_client_mock.assert_requested(
            "delete",
            path="/v1/customers/resource",
            api_key="worker-key-sentinel",
            stripe_account="example-account",
        )

    def test_deletion(self):
        obj = StripeObject("id", "key")

        obj.coupon = "foo"
        assert obj.coupon == "foo"

        del obj.coupon
        with pytest.raises(AttributeError):
            obj.coupon

        obj.refresh_from({"coupon": "foo"}, api_key="bar", partial=True)
        assert obj.coupon == "foo"

    def test_deletion_metadata(self):
        obj = StripeObject.construct_from(
            {"metadata": {"key": "value"}}, "mykey"
        )

        assert obj.metadata["key"] == "value"

        del obj.metadata["key"]
        with pytest.raises(KeyError):
            obj.metadata["key"]

    def test_copy(self):
        nested = StripeObject.construct_from({"value": "bar"}, "mykey")
        obj = StripeObject.construct_from(
            {"empty": "", "value": "foo", "nested": nested},
            "mykey",
            stripe_account="myaccount",
        )

        copied = copy(obj)

        assert copied.empty == ""
        assert copied.value == "foo"
        assert copied.nested.value == "bar"

        assert copied.api_key == "mykey"
        assert copied.stripe_account == "myaccount"

        # Verify that we're not deep copying nested values.
        assert id(nested) == id(copied.nested)

    def test_deepcopy(self):
        nested = StripeObject.construct_from({"value": "bar"}, "mykey")
        obj = StripeObject.construct_from(
            {"empty": "", "value": "foo", "nested": nested},
            "mykey",
            stripe_account="myaccount",
        )

        copied = deepcopy(obj)

        assert copied.empty == ""
        assert copied.value == "foo"
        assert copied.nested.value == "bar"

        assert copied.api_key == "mykey"
        assert copied.stripe_account == "myaccount"

        # Verify that we're actually deep copying nested values.
        assert id(nested) != id(copied.nested)

    @pytest.mark.parametrize("copy_method", [copy, deepcopy])
    def test_copy_preserves_class(self, copy_method):
        customer = stripe.Customer.construct_from(
            {
                "id": "cus_123",
                "object": "customer",
                "address": {"city": "Jaipur"},
            },
            "mykey",
        )
        listing = stripe.ListObject.construct_from(
            {
                "object": "list",
                "url": "/v1/customers",
                "has_more": False,
                "data": [{"id": "cus_123", "object": "customer"}],
            },
            "mykey",
        )

        copied_customer = copy_method(customer)
        copied_listing = copy_method(listing)

        assert type(copied_customer) is stripe.Customer
        assert copied_customer == customer
        assert type(copied_customer.address) is stripe.Customer.Address
        assert type(copied_listing) is stripe.ListObject
        assert [item.id for item in copied_listing] == ["cus_123"]

    def test_to_dict_recursive(self):
        foo = StripeObject.construct_from({"value": "foo"}, "mykey")
        bar = StripeObject.construct_from({"value": "bar"}, "mykey")
        obj = StripeObject.construct_from(
            {"empty": "", "value": "foobar", "nested": [foo, bar]}, "mykey"
        )

        d = obj._to_dict_recursive()
        assert d == {
            "empty": "",
            "value": "foobar",
            "nested": [{"value": "foo"}, {"value": "bar"}],
        }
        assert not isinstance(d["nested"][0], StripeObject)
        assert not isinstance(d["nested"][1], StripeObject)

    def test_serialize_empty_string_unsets(self):
        class SerializeToEmptyString(StripeObject):
            def serialize(self, previous):
                return ""

        nested = SerializeToEmptyString.construct_from(
            {"value": "bar"}, "mykey"
        )
        obj = StripeObject.construct_from({"nested": nested}, "mykey")

        assert obj.serialize(None) == {"nested": ""}

    def test_serialize_empty_when_nothing_changed(self):
        obj = StripeObject.construct_from({"id": "x", "name": "alice"}, "key")
        assert obj.serialize(None) == {}

    def test_serialize_includes_unsaved_values(self):
        obj = StripeObject.construct_from({"id": "x", "name": "alice"}, "key")
        obj.name = "bob"
        assert obj.serialize(None) == {"name": "bob"}

    def test_serialize_multiple_unsaved_values(self):
        obj = StripeObject.construct_from(
            {"id": "x", "name": "alice", "email": "a@example.com"}, "key"
        )
        obj.name = "bob"
        obj.email = "b@example.com"
        result = obj.serialize(None)
        assert result == {"name": "bob", "email": "b@example.com"}

    def test_serialize_setting_same_value_still_serializes(self):
        obj = StripeObject.construct_from({"id": "x", "name": "alice"}, "key")
        obj.name = "alice"
        assert obj.serialize(None) == {"name": "alice"}

    def test_serialize_skips_id(self):
        obj = StripeObject.construct_from({"id": "x"}, "key")
        obj._unsaved_values.add("id")
        assert obj.serialize(None) == {}

    def test_serialize_skips_underscore_prefixed_keys(self):
        obj = StripeObject.construct_from({"id": "x", "_secret": "s"}, "key")
        obj._unsaved_values.add("_secret")
        assert obj.serialize(None) == {}

    def test_serialize_skips_api_resources(self):
        inner = stripe.Customer.construct_from(
            {"id": "cus_123", "object": "customer"}, "key"
        )
        obj = StripeObject.construct_from(
            {"id": "x", "customer": inner}, "key"
        )
        obj._unsaved_values.add("customer")
        assert obj.serialize(None) == {}

    def test_serialize_nested_changed_object(self):
        obj = StripeObject.construct_from(
            {"id": "x", "metadata": {"key1": "val1"}}, "key"
        )
        obj.metadata["key1"] = "val2"
        result = obj.serialize(None)
        assert result == {"metadata": {"key1": "val2"}}

    def test_serialize_nested_unchanged_excluded(self):
        obj = StripeObject.construct_from(
            {"id": "x", "metadata": {"key1": "val1"}}, "key"
        )
        assert obj.serialize(None) == {}

    def test_serialize_nested_new_key(self):
        obj = StripeObject.construct_from(
            {"id": "x", "metadata": {"key1": "val1"}}, "key"
        )
        obj.metadata["key2"] = "val2"
        result = obj.serialize(None)
        assert result == {"metadata": {"key2": "val2"}}

    def test_serialize_deeply_nested(self):
        obj = StripeObject.construct_from(
            {
                "id": "x",
                "level1": {
                    "level2": {"deep": "original"},
                },
            },
            "key",
        )
        obj.level1.level2.deep = "changed"
        result = obj.serialize(None)
        assert result == {"level1": {"level2": {"deep": "changed"}}}

    def test_serialize_diff_removed_key_becomes_empty_string(self):
        obj = StripeObject.construct_from(
            {"id": "x", "metadata": {"key1": "v1", "key2": "v2"}}, "key"
        )
        obj.metadata = {"key1": "v1"}
        result = obj.serialize(None)
        assert result == {"metadata": {"key1": "v1", "key2": ""}}

    def test_serialize_unsaved_none_becomes_empty_string(self):
        obj = StripeObject.construct_from({"id": "x", "name": "alice"}, "key")
        obj.name = None
        assert obj.serialize(None) == {"name": ""}

    def test_serialize_unsaved_empty_string(self):
        # __setitem__ rejects empty strings, so construct with it
        # already empty and mark it as unsaved
        obj = StripeObject.construct_from({"id": "x", "name": ""}, "key")
        obj._unsaved_values.add("name")
        assert obj.serialize(None) == {"name": ""}

    def test_serialize_explicit_previous_used_for_diff(self):
        obj = StripeObject.construct_from({"id": "x", "metadata": {}}, "key")
        obj.metadata = {"key1": "new"}
        previous = {"metadata": {"key1": "old", "removed_key": "gone"}}
        result = obj.serialize(previous)
        assert result == {"metadata": {"key1": "new", "removed_key": ""}}

    def test_serialize_previous_none_uses_internal_previous(self):
        obj = StripeObject.construct_from(
            {"id": "x", "metadata": {"key1": "v1", "key2": "v2"}}, "key"
        )
        obj.metadata = {"key1": "v1"}
        result = obj.serialize(None)
        assert result == {"metadata": {"key1": "v1", "key2": ""}}

    def test_serialize_additional_owners(self):
        obj = StripeObject.construct_from(
            {
                "id": "x",
                "additional_owners": [
                    {"first_name": "alice"},
                    {"first_name": "bob"},
                ],
            },
            "key",
        )
        result = obj.serialize(None)
        # additional_owners is always serialized when non-None;
        # child objects have no unsaved values so they serialize to {}
        assert "additional_owners" in result
        assert result["additional_owners"]["0"] == {}
        assert result["additional_owners"]["1"] == {}

    def test_serialize_additional_owners_none_excluded(self):
        obj = StripeObject.construct_from(
            {"id": "x", "additional_owners": None}, "key"
        )
        assert obj.serialize(None) == {}

    def test_serialize_after_construct_and_modify(self):
        obj = StripeObject.construct_from(
            {
                "id": "obj_123",
                "name": "original",
                "metadata": {"env": "test"},
            },
            "key",
        )
        obj.name = "updated"
        obj.metadata["env"] = "prod"
        result = obj.serialize(None)
        assert result == {
            "name": "updated",
            "metadata": {"env": "prod"},
        }

    def test_serialize_after_refresh_resets_unsaved(self):
        obj = StripeObject.construct_from(
            {"id": "x", "name": "original"}, "key"
        )
        obj.name = "changed"
        assert obj.serialize(None) == {"name": "changed"}

        obj.refresh_from({"id": "x", "name": "from_api"}, "key")
        assert obj.serialize(None) == {}

    def test_serialize_after_refresh_then_modify(self):
        obj = StripeObject.construct_from(
            {"id": "x", "name": "v1", "email": "a@example.com"}, "key"
        )
        obj.refresh_from(
            {"id": "x", "name": "v2", "email": "a@example.com"}, "key"
        )
        obj.email = "new@example.com"
        result = obj.serialize(None)
        assert result == {"email": "new@example.com"}

    def test_serialize_new_key(self):
        obj = StripeObject.construct_from({"id": "x"}, "key")
        obj["new_field"] = "value"
        assert obj.serialize(None) == {"new_field": "value"}

    def test_serialize_new_key_via_attribute(self):
        obj = StripeObject.construct_from({"id": "x"}, "key")
        obj.new_field = "value"
        assert obj.serialize(None) == {"new_field": "value"}

    def test_field_name_remapping(self):
        class Foo(StripeObject):
            _field_remappings = {"getter_name": "data_name"}

        obj = Foo.construct_from({"data_name": "foo"}, "mykey")
        assert obj.getter_name == "foo"

    def test_sends_request_with_api_key(self, http_client_mock):
        obj = StripeObject("id", "key")

        http_client_mock.stub_request(
            "get",
            path="/foo",
        )

        obj._request("get", "/foo", base_address="api")

        http_client_mock.assert_requested(
            api_key="key",
            stripe_account=None,
        )

    @pytest.mark.anyio
    async def test_request_async_succeeds(self, http_client_mock):
        http_client_mock.stub_request("get", "/foo")
        obj = StripeObject("id", "key")
        await obj._request_async("get", "/foo", base_address="api")
        http_client_mock.assert_requested(
            api_key="key",
            stripe_account=None,
        )

    def test_refresh_from_creates_new_requestor(self):
        obj = StripeObject.construct_from({}, key="origkey")

        orig_requestor = obj._requestor
        assert obj.api_key == "origkey"

        obj.refresh_from({}, "newkey")

        new_requestor = obj._requestor
        assert orig_requestor is not new_requestor
        assert obj.api_key == "newkey"
        assert orig_requestor.api_key == "origkey"

    def test_can_update_api_key(self, http_client_mock):
        obj = StripeObject("id", "key")

        http_client_mock.stub_request(
            "get",
            path="/foo",
        )

        obj.api_key = "key2"
        obj._request("get", "/foo", base_address="api")

        assert "api_key" not in obj.to_dict()

        http_client_mock.assert_requested(
            api_key="key2",
            stripe_account=None,
        )

    def test_invoice_payment_method_gets_special_error(self):
        def is_good_error(e: Exception) -> bool:
            return "multiple-partial-payments-on-invoices" in str(e)

        i = Invoice()

        with pytest.raises(AttributeError) as e:
            i.payment_intent  # type: ignore
        assert is_good_error(e.value)

        with pytest.raises(KeyError) as e:
            i["payment_intent"]
        assert is_good_error(e.value)

        # only that property gets the special error
        with pytest.raises(AttributeError) as e:
            i.blah  # type: ignore
        assert not is_good_error(e.value)

        with pytest.raises(KeyError) as e:
            i["blah"]
        assert not is_good_error(e.value)

        # other classes don't have that special error
        so = StripeObject()
        with pytest.raises(AttributeError) as e:
            so.payment_intent  # type: ignore
        assert not is_good_error(e.value)

        with pytest.raises(KeyError) as e:
            so["payment_intent"]
        assert not is_good_error(e.value)

    def test_eq_same_data(self):
        a = StripeObject.construct_from({"id": "x", "name": "a"}, "key")
        b = StripeObject.construct_from({"id": "x", "name": "a"}, "key")
        assert a == b

    def test_eq_different_data(self):
        a = StripeObject.construct_from({"id": "x", "name": "a"}, "key")
        b = StripeObject.construct_from({"id": "x", "name": "b"}, "key")
        assert a != b

    def test_eq_different_types_not_equal(self):
        data = {"id": "x", "name": "a"}
        invoice = stripe.Invoice.construct_from(
            {**data, "object": "invoice"}, "key"
        )
        customer = stripe.Customer.construct_from(
            {**data, "object": "customer"}, "key"
        )
        assert invoice != customer

    def test_eq_same_resource_type(self):
        a = stripe.Customer.construct_from(
            {"id": "cus_1", "object": "customer", "name": "alice"}, "key"
        )
        b = stripe.Customer.construct_from(
            {"id": "cus_1", "object": "customer", "name": "alice"}, "key"
        )
        assert a == b

    def test_eq_diff_resource_type_same_data(self):
        a = stripe.Customer.construct_from(
            {"id": "cus_1", "object": "customer", "name": "alice"}, "key"
        )
        b = stripe.Invoice.construct_from(
            {"id": "cus_1", "object": "customer", "name": "alice"}, "key"
        )
        assert a != b

    def test_eq_not_equal_to_dict(self):
        obj = StripeObject.construct_from({"id": "x"}, "key")
        assert obj != {"id": "x"}

    def test_is_not_dict(self):
        obj = StripeObject("id", "key")
        assert not isinstance(obj, dict)

    def test_items_field_not_shadowed_by_dict_items(self):
        obj = StripeObject.construct_from(
            {
                "id": "sub_123",
                "object": "subscription",
                "items": {"object": "list", "data": [{"id": "si_123"}]},
            },
            "key",
        )
        assert isinstance(obj.items, stripe.ListObject)

    @pytest.fixture
    def session(self):
        return stripe.checkout.Session.construct_from(
            {
                "id": "cs_1",
                "object": "checkout.session",
                "metadata": {"a": "1"},
            },
            "key",
        )

    def test_dict_conversion_raises_type_error(self, session):
        with pytest.raises(TypeError) as e:
            dict(session.metadata)
        assert "not iterable or a mapping" in str(e.value)
        assert "to_dict()" in str(e.value)

    def test_list_conversion_raises_type_error(self, session):
        with pytest.raises(TypeError, match="not iterable or a mapping"):
            list(session.metadata)

    def test_iteration_raises_type_error(self, session):
        with pytest.raises(TypeError, match="not iterable or a mapping"):
            for _ in session.metadata:
                pass

    def test_iteration_error_names_the_subclass(self, session):
        with pytest.raises(TypeError, match="^Session is not iterable"):
            iter(session)

    @pytest.mark.parametrize(
        "name", ["get", "keys", "values", "items", "pop", "setdefault"]
    )
    def test_dict_methods_get_a_helpful_attribute_error(self, session, name):
        with pytest.raises(AttributeError) as e:
            getattr(session.metadata, name)
        assert f"'{name}' is a dict method" in str(e.value)
        assert "to_dict()" in str(e.value)

    def test_dict_method_hint_remains_an_attribute_error(self, session):
        """
        hasattr() and getattr() with a default must keep working, which they
        only do for AttributeError (not TypeError).
        """
        assert not hasattr(session.metadata, "get")
        assert getattr(session.metadata, "get", None) is None

    def test_field_named_like_dict_method_still_wins(self):
        obj = StripeObject.construct_from(
            {"get": "a", "keys": "b", "values": "c", "pop": "d"}, "key"
        )
        assert obj.get == "a"
        assert obj.keys == "b"
        assert obj.values == "c"
        assert obj.pop == "d"

    def test_list_object_is_still_iterable(self):
        obj = StripeObject.construct_from(
            {
                "id": "sub_123",
                "object": "subscription",
                "items": {"object": "list", "data": [{"id": "si_123"}]},
            },
            "key",
        )
        assert [item.id for item in obj.items] == ["si_123"]
        assert len(obj.items) == 1

    def test_to_dict(self):
        obj = StripeObject.construct_from(
            {"id": "foo", "name": "bar"},
            "key",
        )
        d = obj.to_dict()
        assert d == {"id": "foo", "name": "bar"}
        assert isinstance(d, dict)
        assert not isinstance(d, StripeObject)

    def test_to_dict_recursive_by_default(self):
        inner = StripeObject.construct_from({"nested": "val"}, "key")
        obj = StripeObject.construct_from({"id": "x", "child": inner}, "key")
        d = obj.to_dict()
        assert d == {"id": "x", "child": {"nested": "val"}}
        assert isinstance(d["child"], dict)
        assert not isinstance(d["child"], StripeObject)

    def test_to_dict_non_recursive(self):
        inner = StripeObject.construct_from({"nested": "val"}, "key")
        obj = StripeObject.construct_from({"id": "x", "child": inner}, "key")
        d = obj.to_dict(recursive=False)
        assert d["id"] == "x"
        # non-recursive preserves nested StripeObjects
        assert isinstance(d["child"], StripeObject)

    def test_to_dict_is_a_copy(self):
        obj = StripeObject.construct_from({"id": "x", "name": "a"}, "key")
        d = obj.to_dict()
        d["name"] = "mutated"
        assert obj.name == "a"

    def test_to_dict_with_list_of_nested_objects(self):
        obj = StripeObject.construct_from(
            {"id": "x", "items": [{"a": 1}, {"b": 2}]}, "key"
        )
        d = obj.to_dict()
        assert d == {"id": "x", "items": [{"a": 1}, {"b": 2}]}
        assert not isinstance(d["items"][0], StripeObject)

    def test_to_dict_json_serializable_converts_decimal(self):
        obj = StripeObject.construct_from(
            {"amount": Decimal("9.99"), "name": "foo"}, "key"
        )
        d = obj.to_dict(for_json=True)
        assert d == {"amount": "9.99", "name": "foo"}
        assert isinstance(d["amount"], str)

    def test_to_dict_json_serializable_converts_datetime(self):
        dt = datetime.datetime(
            2024, 1, 15, 12, 0, 0, tzinfo=datetime.timezone.utc
        )
        obj = StripeObject.construct_from({"created": dt, "id": "x"}, "key")
        d = obj.to_dict(for_json=True)
        assert isinstance(d["created"], int)

    def test_to_dict_json_serializable_nested(self):
        inner = StripeObject.construct_from({"amount": Decimal("1.23")}, "key")
        obj = StripeObject.construct_from({"child": inner, "id": "x"}, "key")
        d = obj.to_dict(for_json=True)
        assert d["child"] == {"amount": "1.23"}
        assert isinstance(d["child"]["amount"], str)

    def test_to_dict_json_serializable_false_preserves_decimal(self):
        obj = StripeObject.construct_from({"amount": Decimal("9.99")}, "key")
        d = obj.to_dict()
        assert isinstance(d["amount"], Decimal)

    def test_update_sets_values(self):
        obj = StripeObject.construct_from({"id": "x", "name": "a"}, "key")
        obj.update({"name": "b", "email": "b@example.com"})
        assert obj.name == "b"
        assert obj.email == "b@example.com"

    def test_update_marks_keys_unsaved(self):
        obj = StripeObject.construct_from({"id": "x", "name": "a"}, "key")
        obj.update({"name": "b", "email": "b@example.com"})
        assert "name" in obj._unsaved_values
        assert "email" in obj._unsaved_values

    def test_update_shows_in_serialize(self):
        obj = StripeObject.construct_from({"id": "x", "name": "a"}, "key")
        obj.update({"name": "b"})
        assert obj.serialize(None) == {"name": "b"}

    def test_update_multiple_calls(self):
        obj = StripeObject.construct_from({"id": "x"}, "key")
        obj.update({"a": 1})
        obj.update({"b": 2})
        assert obj.a == 1
        assert obj.b == 2
        assert obj.serialize(None) == {"a": 1, "b": 2}

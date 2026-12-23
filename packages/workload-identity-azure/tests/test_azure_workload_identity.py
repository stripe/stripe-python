import asyncio
import sys
import threading
import types

import pytest
from azure.core.credentials import AccessToken

import stripe_workload_identity_azure as adapter
from stripe_workload_identity_azure import (
    STRIPE_WORKLOAD_IDENTITY_AUDIENCE,
    AzureWorkloadIdentityError,
    azure_workload_identity,
)

FAKE_JWT = "fake.azure.identity.assertion"


class FakeCredential(object):
    """A TokenCredential that never touches the network."""

    def __init__(self, token=FAKE_JWT, error=None):
        self.token = token
        self.error = error
        self.scopes = []

    def get_token(self, *scopes, **kwargs):
        self.scopes.append(scopes)
        if self.error is not None:
            raise self.error
        return AccessToken(self.token, 4102444800)


class TestAzureWorkloadIdentity(object):
    def test_identifies_as_azure(self):
        assert azure_workload_identity(FakeCredential()).provider == "azure"

    def test_requests_the_default_scope_for_the_stripe_audience(self):
        credential = FakeCredential()

        assertion = azure_workload_identity(
            credential
        ).get_identity_assertion()

        assert assertion == FAKE_JWT
        assert STRIPE_WORKLOAD_IDENTITY_AUDIENCE == (
            "https://access.stripe.com/wif"
        )
        assert credential.scopes == [
            ("https://access.stripe.com/wif/.default",)
        ]

    def test_audience_can_be_overridden(self):
        credential = FakeCredential()

        azure_workload_identity(
            credential, audience="https://example.test/other"
        ).get_identity_assertion()

        assert credential.scopes == [("https://example.test/other/.default",)]

    def test_does_not_cache_the_assertion(self):
        credential = FakeCredential()
        provider = azure_workload_identity(credential)

        provider.get_identity_assertion()
        provider.get_identity_assertion()

        assert len(credential.scopes) == 2

    def test_wraps_a_credential_failure_with_guidance_and_cause(self):
        cause = RuntimeError(
            "ManagedIdentityCredential authentication unavailable"
        )
        provider = azure_workload_identity(FakeCredential(error=cause))

        with pytest.raises(AzureWorkloadIdentityError) as exc_info:
            provider.get_identity_assertion()

        assert "managed identity" in str(exc_info.value)
        assert "test API key" in str(exc_info.value)
        assert exc_info.value.__cause__ is cause

    @pytest.mark.parametrize("token", ["", None])
    def test_rejects_an_empty_token(self, token):
        provider = azure_workload_identity(FakeCredential(token=token))

        with pytest.raises(AzureWorkloadIdentityError, match="no token"):
            provider.get_identity_assertion()

    def test_errors_and_repr_never_contain_the_token(self):
        provider = azure_workload_identity(FakeCredential())
        failing = azure_workload_identity(
            FakeCredential(error=RuntimeError("boom"))
        )

        with pytest.raises(AzureWorkloadIdentityError) as exc_info:
            failing.get_identity_assertion()

        assert FAKE_JWT not in repr(provider)
        assert FAKE_JWT not in str(exc_info.value)

    def test_default_credential_is_a_managed_identity(self, monkeypatch):
        built = []

        class RecordingManagedIdentity(FakeCredential):
            def __init__(self, **kwargs):
                super().__init__()
                built.append(kwargs)

        monkeypatch.setattr(
            adapter, "ManagedIdentityCredential", RecordingManagedIdentity
        )

        provider = azure_workload_identity(client_id="fake-client-id")

        assert built == [{"client_id": "fake-client-id"}]
        assert provider.get_identity_assertion() == FAKE_JWT

    def test_no_credential_is_built_when_one_is_injected(self, monkeypatch):
        def fail(**_):
            raise AssertionError("should not build a default credential")

        monkeypatch.setattr(adapter, "ManagedIdentityCredential", fail)

        azure_workload_identity(FakeCredential())

    def test_credential_and_credential_kwargs_are_mutually_exclusive(self):
        with pytest.raises(TypeError, match="not both"):
            azure_workload_identity(FakeCredential(), client_id="fake")

    def test_construction_does_not_acquire_a_token(self):
        credential = FakeCredential()

        azure_workload_identity(credential)

        assert credential.scopes == []


class FakeAsyncCredential(object):
    """An AsyncTokenCredential that never touches the network."""

    def __init__(self, token=FAKE_JWT, error=None, **kwargs):
        self.token = token
        self.error = error
        self.kwargs = kwargs
        self.scopes = []
        self.closed = False

    async def get_token(self, *scopes, **_):
        self.scopes.append(scopes)
        if self.error is not None:
            raise self.error
        return AccessToken(self.token, 4102444800)

    async def close(self):
        self.closed = True


@pytest.fixture
def stub_default_credential(monkeypatch):
    """The synchronous default credential that `azure_workload_identity()` builds."""
    monkeypatch.setattr(
        adapter, "ManagedIdentityCredential", lambda **_: FakeCredential()
    )


@pytest.fixture
def install_async_managed_identity(monkeypatch):
    """
    Replaces `azure.identity.aio` wholesale. Older azure-identity releases fail
    to import it without an async transport, so patching an attribute of the
    real module is not portable.
    """

    def install(managed_identity):
        monkeypatch.setitem(
            sys.modules,
            "azure.identity.aio",
            types.SimpleNamespace(ManagedIdentityCredential=managed_identity),
        )

    return install


class TestAsyncAzureWorkloadIdentity(object):
    @pytest.mark.parametrize(
        "audience, scope",
        [
            (None, "https://access.stripe.com/wif/.default"),
            (
                "https://example.test/other",
                "https://example.test/other/.default",
            ),
        ],
    )
    def test_awaits_an_async_credential(self, audience, scope):
        credential = FakeAsyncCredential()
        kwargs = {} if audience is None else {"audience": audience}
        provider = azure_workload_identity(credential, **kwargs)

        assertion = asyncio.run(provider.get_identity_assertion_async())

        assert assertion == FAKE_JWT
        assert credential.scopes == [(scope,)]

    def test_leaves_a_caller_supplied_credential_open(self):
        credential = FakeAsyncCredential()

        asyncio.run(
            azure_workload_identity(credential).get_identity_assertion_async()
        )

        assert not credential.closed

    def test_runs_a_sync_credential_off_the_event_loop(self):
        threads = []

        class ThreadRecordingCredential(FakeCredential):
            def get_token(self, *scopes, **kwargs):
                threads.append(threading.get_ident())
                return super().get_token(*scopes, **kwargs)

        provider = azure_workload_identity(ThreadRecordingCredential())

        async def run():
            return threading.get_ident(), (
                await provider.get_identity_assertion_async()
            )

        loop_thread, assertion = asyncio.run(run())

        assert assertion == FAKE_JWT
        assert threads and threads[0] != loop_thread

    def test_an_async_credential_cannot_serve_sync_requests(self):
        provider = azure_workload_identity(FakeAsyncCredential())

        with pytest.raises(AzureWorkloadIdentityError, match="asynchronous"):
            provider.get_identity_assertion()

    def test_default_async_credential_is_a_managed_identity_and_is_closed(
        self, stub_default_credential, install_async_managed_identity
    ):
        built = []

        class RecordingAsyncManagedIdentity(FakeAsyncCredential):
            def __init__(self, **kwargs):
                super().__init__(**kwargs)
                built.append(self)

        install_async_managed_identity(RecordingAsyncManagedIdentity)
        provider = azure_workload_identity(client_id="fake-client-id")
        assert built == []

        assertion = asyncio.run(provider.get_identity_assertion_async())

        assert assertion == FAKE_JWT
        assert [c.kwargs for c in built] == [{"client_id": "fake-client-id"}]
        assert built[0].closed

    def test_default_async_credential_is_closed_after_a_failure(
        self, stub_default_credential, install_async_managed_identity
    ):
        built = []

        class FailingAsyncManagedIdentity(FakeAsyncCredential):
            def __init__(self, **kwargs):
                super().__init__(error=RuntimeError("boom"), **kwargs)
                built.append(self)

        install_async_managed_identity(FailingAsyncManagedIdentity)
        provider = azure_workload_identity()

        with pytest.raises(AzureWorkloadIdentityError):
            asyncio.run(provider.get_identity_assertion_async())

        assert built[0].closed

    def test_default_async_credential_without_close_is_fine(
        self, stub_default_credential, install_async_managed_identity
    ):
        class CredentialWithoutClose(object):
            def __init__(self, **_):
                pass

            async def get_token(self, *scopes, **_):
                return AccessToken(FAKE_JWT, 4102444800)

        install_async_managed_identity(CredentialWithoutClose)
        provider = azure_workload_identity()

        assert asyncio.run(provider.get_identity_assertion_async()) == FAKE_JWT

    def test_explains_how_to_install_a_missing_async_transport(
        self, stub_default_credential, install_async_managed_identity
    ):
        def missing_transport(**_):
            raise ImportError("aiohttp package is not installed")

        install_async_managed_identity(missing_transport)
        provider = azure_workload_identity()

        with pytest.raises(
            AzureWorkloadIdentityError, match=r"\[async\]"
        ) as exc_info:
            asyncio.run(provider.get_identity_assertion_async())

        assert isinstance(exc_info.value.__cause__, ImportError)

    def test_wraps_a_credential_failure_with_guidance_and_cause(self):
        cause = RuntimeError("authentication unavailable")
        provider = azure_workload_identity(FakeAsyncCredential(error=cause))

        with pytest.raises(AzureWorkloadIdentityError) as exc_info:
            asyncio.run(provider.get_identity_assertion_async())

        assert "managed identity" in str(exc_info.value)
        assert exc_info.value.__cause__ is cause

    @pytest.mark.parametrize("token", ["", None])
    def test_rejects_an_empty_token(self, token):
        provider = azure_workload_identity(FakeAsyncCredential(token=token))

        with pytest.raises(AzureWorkloadIdentityError, match="no token"):
            asyncio.run(provider.get_identity_assertion_async())

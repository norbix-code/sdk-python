"""A client that acts for a person must never fall back to the server's API key.

A server app has ``NORBIX_API_KEY`` in its environment. When the person's token
is gone (signed out, or a function event without a run-as token) the next call
has to fail as not signed in, not run with the key and read everybody's
records. Every case uses a fake transport and fake addresses; nothing leaves
the process.
"""

from __future__ import annotations

import asyncio
from typing import Any

import httpx
import pytest

from norbix_python import (
    AsyncNorbix,
    LoginCredentials,
    Norbix,
    NorbixApi,
    NorbixError,
    NorbixHub,
    parse_function_event,
)

API = "https://api.person.test"
HUB = "https://hub.person.test"
URLS = {"base_url_api": API, "base_url_hub": HUB}
NO_HEADER = "<none>"


@pytest.fixture(autouse=True)
def _clean_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in (
        "NORBIX_API_KEY",
        "NORBIX_BEARER_TOKEN",
        "NORBIX_PROJECT_ID",
        "NORBIX_ACCOUNT_ID",
        "NORBIX_API_URL",
        "NORBIX_HUB_URL",
        "NORBIX_API_VERSION",
        "NORBIX_HUB_VERSION",
        "NORBIX_ENV",
        "NORBIX_REGION",
        "NORBIX_LANGUAGE",
    ):
        monkeypatch.delenv(name, raising=False)


def _gateway(seen: list[str]):  # type: ignore[no-untyped-def]
    """A fake gateway: records the Authorization header of every request."""

    def handle(request: httpx.Request) -> httpx.Response:
        assert request.url.host.endswith("person.test"), request.url
        seen.append(request.headers.get("authorization", NO_HEADER))
        if request.url.path.endswith("/auth"):
            return httpx.Response(200, json={"bearerToken": "jwt_signed_in", "userId": "u_1"})
        return httpx.Response(200, json={"ok": True})

    return handle


def _sync(**options: Any) -> tuple[Norbix, list[str]]:
    seen: list[str] = []
    http_client = httpx.Client(transport=httpx.MockTransport(_gateway(seen)))
    return Norbix(**{**URLS, **options}, http_client=http_client), seen


def _async(**options: Any) -> tuple[AsyncNorbix, list[str]]:
    seen: list[str] = []
    http_client = httpx.AsyncClient(transport=httpx.MockTransport(_gateway(seen)))
    return AsyncNorbix(**{**URLS, **options}, http_client=http_client), seen


def _event(run_as_token: str | None) -> Any:
    context: dict[str, Any] = {"projectId": "proj_1", "hubUrl": HUB, "apiUrl": API}
    if run_as_token is not None:
        context["runAs"] = {"accessToken": run_as_token}
    return parse_function_event(
        {"specVersion": "1", "event": "code.function.invoked", "context": context, "data": {}}
    )


def _want_not_signed_in(client: Norbix, seen: list[str]) -> None:
    before = len(seen)
    with pytest.raises(NorbixError) as project_call:
        client.api.database.get_database_schemas()
    assert project_call.value.code == "NORBIX_NOT_AUTHENTICATED"
    with pytest.raises(NorbixError) as stream_call:
        next(iter(client._transport.stream(target="api", path="/event-stream")))
    assert stream_call.value.code == "NORBIX_NOT_AUTHENTICATED"
    assert seen[before:] == [], "a call that needs a sign-in left the client"

    client.api.echo.echo()  # an open route still goes out, with no credentials
    assert seen[before:] == [NO_HEADER]
    assert client.is_authenticated() is False


async def _want_not_signed_in_async(client: AsyncNorbix, seen: list[str]) -> None:
    before = len(seen)
    with pytest.raises(NorbixError) as project_call:
        await client.api.database.get_database_schemas()
    assert project_call.value.code == "NORBIX_NOT_AUTHENTICATED"
    with pytest.raises(NorbixError) as stream_call:
        async for _ in client._transport.stream(target="api", path="/event-stream"):
            break
    assert stream_call.value.code == "NORBIX_NOT_AUTHENTICATED"
    assert seen[before:] == [], "a call that needs a sign-in left the client"

    await client.api.echo.echo()  # an open route still goes out, with no credentials
    assert seen[before:] == [NO_HEADER]
    assert client.is_authenticated() is False


# --- sync client ----------------------------------------------------------------


def test_signed_out_person_does_not_use_the_server_key_from_the_environment(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("NORBIX_API_KEY", "sk_server")
    client, seen = _sync(project_id="proj_1", bearer_token="jwt_ada")
    client.api.echo.echo()
    assert seen == ["Bearer jwt_ada"]
    client.logout()
    _want_not_signed_in(client, seen)


def test_signed_out_person_does_not_use_the_key_given_in_options() -> None:
    client, seen = _sync(project_id="proj_1", api_key="sk_server")
    client.login(LoginCredentials(user_name="ada", password="secret"))
    client.api.echo.echo()
    assert seen[-1] == "Bearer jwt_signed_in"
    client.logout()
    _want_not_signed_in(client, seen)

    client.set_bearer_token("jwt_grace")
    client.set_bearer_token("")
    _want_not_signed_in(client, seen)

    client.set_bearer_token("jwt_grace")
    client.set_bearer_token(None)
    _want_not_signed_in(client, seen)


def test_a_new_sign_in_after_a_sign_out_works_as_before() -> None:
    client, seen = _sync(project_id="proj_1", api_key="sk_server", bearer_token="jwt_ada")
    client.logout()
    client.set_bearer_token("jwt_grace")
    assert client.is_authenticated() is True
    client.api.database.get_database_schemas()
    assert seen[-1] == "Bearer jwt_grace"

    client.logout()
    client.login(LoginCredentials(user_name="ada", password="secret"))
    client.api.database.get_database_schemas()
    assert seen[-1] == "Bearer jwt_signed_in"


def test_a_token_given_for_one_call_still_goes_out_after_a_sign_out() -> None:
    client, seen = _sync(project_id="proj_1", api_key="sk_server", bearer_token="jwt_ada")
    client.logout()
    client.api.echo.echo(bearer_token="jwt_one_call")
    assert seen[-1] == "Bearer jwt_one_call"


def test_set_api_key_after_sign_out_uses_that_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("NORBIX_API_KEY", "sk_env")
    client, seen = _sync(project_id="proj_1", bearer_token="jwt_ada")
    client.logout()
    client.set_api_key("sk_chosen")
    assert client.is_authenticated() is True
    client.api.database.get_database_schemas()
    assert seen[-1] == "Bearer sk_chosen"


def test_a_key_client_that_never_held_a_token_still_uses_its_key(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("NORBIX_API_KEY", "sk_server")
    client, seen = _sync(project_id="proj_1")
    client.logout()  # nobody was signed in: nothing changes
    client.set_bearer_token(None)
    client.set_bearer_token("")
    assert client.is_authenticated() is True
    client.api.database.get_database_schemas()
    assert seen == ["Bearer sk_server"]


def test_the_api_only_and_hub_only_clients_follow_the_same_rule() -> None:
    for client in (
        NorbixApi(
            project_id="proj_1",
            api_key="sk_server",
            bearer_token="jwt_ada",
            base_url_api=API,
            http_client=httpx.Client(transport=httpx.MockTransport(_gateway([]))),
        ),
        NorbixHub(
            project_id="proj_1",
            api_key="sk_server",
            bearer_token="jwt_ada",
            base_url_hub=HUB,
            http_client=httpx.Client(transport=httpx.MockTransport(_gateway([]))),
        ),
    ):
        assert client.is_authenticated() is True
        client.logout()
        assert client.is_authenticated() is False
        with pytest.raises(NorbixError) as call:
            client.database.get_database_schemas()
        assert call.value.code == "NORBIX_NOT_AUTHENTICATED"


def test_function_event_without_a_run_as_token_does_not_use_the_server_key(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("NORBIX_API_KEY", "sk_server")
    monkeypatch.setenv("NORBIX_BEARER_TOKEN", "jwt_from_env")
    seen: list[str] = []
    client = Norbix(
        **_event(None).client_options(),
        http_client=httpx.Client(transport=httpx.MockTransport(_gateway(seen))),
    )
    _want_not_signed_in(client, seen)


def test_function_event_with_a_run_as_token_sends_only_that_token(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("NORBIX_API_KEY", "sk_server")
    monkeypatch.setenv("NORBIX_BEARER_TOKEN", "jwt_from_env")
    seen: list[str] = []
    client = Norbix(
        **_event("jwt_run_as").client_options(),
        http_client=httpx.Client(transport=httpx.MockTransport(_gateway(seen))),
    )
    client.api.echo.echo()
    assert seen == ["Bearer jwt_run_as"]
    client.logout()
    _want_not_signed_in(client, seen)


def test_the_run_as_token_copied_out_of_the_options_keeps_the_rule(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """An app that picks the values out of ``client_options()`` one by one."""
    monkeypatch.setenv("NORBIX_API_KEY", "sk_server")
    monkeypatch.setenv("NORBIX_BEARER_TOKEN", "jwt_from_env")
    options = _event(None).client_options()
    assert options == {
        "project_id": "proj_1",
        "bearer_token": "",
        "base_url_hub": HUB,
        "base_url_api": API,
    }
    client, seen = _sync(project_id=options["project_id"], bearer_token=options["bearer_token"])
    _want_not_signed_in(client, seen)


# --- async client (it has no logout(): set_bearer_token(None) is its sign-out) ----


def test_async_signed_out_person_does_not_use_the_server_key_from_the_environment(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("NORBIX_API_KEY", "sk_server")

    async def run() -> None:
        client, seen = _async(project_id="proj_1", bearer_token="jwt_ada")
        await client.api.echo.echo()
        assert seen == ["Bearer jwt_ada"]
        client.set_bearer_token(None)
        await _want_not_signed_in_async(client, seen)
        await client.aclose()

    asyncio.run(run())


def test_async_signed_out_person_does_not_use_the_key_given_in_options() -> None:
    async def run() -> None:
        client, seen = _async(project_id="proj_1", api_key="sk_server")
        await client.login(LoginCredentials(user_name="ada", password="secret"))
        await client.api.echo.echo()
        assert seen[-1] == "Bearer jwt_signed_in"
        client.set_bearer_token("")
        await _want_not_signed_in_async(client, seen)

        client.set_bearer_token("jwt_grace")
        await client.api.database.get_database_schemas()
        assert seen[-1] == "Bearer jwt_grace"
        client.set_bearer_token(None)
        await _want_not_signed_in_async(client, seen)
        await client.aclose()

    asyncio.run(run())


def test_async_set_api_key_after_sign_out_uses_that_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("NORBIX_API_KEY", "sk_env")

    async def run() -> None:
        client, seen = _async(project_id="proj_1", bearer_token="jwt_ada")
        client.set_bearer_token(None)
        client.set_api_key("sk_chosen")
        assert client.is_authenticated() is True
        await client.api.database.get_database_schemas()
        assert seen[-1] == "Bearer sk_chosen"
        await client.aclose()

    asyncio.run(run())


def test_async_key_client_that_never_held_a_token_still_uses_its_key(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("NORBIX_API_KEY", "sk_server")

    async def run() -> None:
        client, seen = _async(project_id="proj_1")
        client.set_bearer_token(None)  # nobody was signed in: nothing changes
        client.set_bearer_token("")
        assert client.is_authenticated() is True
        await client.api.database.get_database_schemas()
        assert seen == ["Bearer sk_server"]
        await client.aclose()

    asyncio.run(run())


def test_async_function_event_without_a_run_as_token_does_not_use_the_server_key(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("NORBIX_API_KEY", "sk_server")
    monkeypatch.setenv("NORBIX_BEARER_TOKEN", "jwt_from_env")

    async def run() -> None:
        seen: list[str] = []
        client = AsyncNorbix(
            **_event(None).client_options(),
            http_client=httpx.AsyncClient(transport=httpx.MockTransport(_gateway(seen))),
        )
        await _want_not_signed_in_async(client, seen)
        await client.aclose()

    asyncio.run(run())


def test_async_function_event_with_a_run_as_token_sends_only_that_token(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("NORBIX_API_KEY", "sk_server")
    monkeypatch.setenv("NORBIX_BEARER_TOKEN", "jwt_from_env")

    async def run() -> None:
        seen: list[str] = []
        client = AsyncNorbix(
            **_event("jwt_run_as").client_options(),
            http_client=httpx.AsyncClient(transport=httpx.MockTransport(_gateway(seen))),
        )
        await client.api.echo.echo()
        assert seen == ["Bearer jwt_run_as"]
        client.set_bearer_token(None)
        await _want_not_signed_in_async(client, seen)
        await client.aclose()

    asyncio.run(run())

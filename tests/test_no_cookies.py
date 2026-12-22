"""A sign-in answers with a session cookie. The client must not send it back.

Kept, the cookie made the next call without a token (a sign-up, or any call
after ``logout()``) run as the last person who signed in.
"""

from __future__ import annotations

import asyncio

import httpx
import pytest

from norbix_python import AsyncNorbix, Norbix
from norbix_python.client import LoginCredentials


def _server(cookies: list[str | None]) -> httpx.MockTransport:
    def answer(request: httpx.Request) -> httpx.Response:
        cookies.append(request.headers.get("cookie"))
        return httpx.Response(
            200,
            json={"bearerToken": "jwt-of-ada", "responseStatus": {"isSuccess": True}},
            headers={"set-cookie": "ss-id=session-of-ada; path=/; HttpOnly"},
        )

    return httpx.MockTransport(answer)


ADA = LoginCredentials(user_name="ada@example.test", password="pw-1")


def test_the_session_cookie_of_a_sign_in_is_not_sent_back(monkeypatch: pytest.MonkeyPatch) -> None:
    cookies: list[str | None] = []
    client = Norbix(project_id="pr_test")
    monkeypatch.setattr(client._transport._client, "_transport", _server(cookies))
    monkeypatch.setattr(client._transport._client, "_mounts", {})

    client.login(ADA)
    client.logout()
    client.api.membership.save_email_user(email="bob@example.test", password="pw-2")

    assert cookies == [None, None]


def test_the_async_client_does_not_either(monkeypatch: pytest.MonkeyPatch) -> None:
    cookies: list[str | None] = []
    client = AsyncNorbix(project_id="pr_test")
    monkeypatch.setattr(client._transport._client, "_transport", _server(cookies))
    monkeypatch.setattr(client._transport._client, "_mounts", {})

    async def run() -> None:
        await client.login(ADA)
        client.set_bearer_token(None)
        await client.api.membership.save_email_user(email="bob@example.test", password="pw-2")

    asyncio.run(run())

    assert cookies == [None, None]

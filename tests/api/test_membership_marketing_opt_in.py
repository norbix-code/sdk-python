from __future__ import annotations

import asyncio
import json
from collections.abc import Callable
from typing import Any

import httpx
import pytest

from norbix_python import AsyncNorbix, Norbix

"""``marketing_opt_in`` on sign-up and on finishing an invitation.

Gateway ``SaveNewUser.MarketingOptIn`` (register email / user-name / phone)
and ``FinishInvitationRequest.MarketingOptIn``: true when the person agreed to
news and offers. Leave it out and the person starts with marketing off, so the
SDK sends ``marketingOptIn`` only when it is given (``False`` is sent too).
Each case runs through ``client.api.membership`` (sync and async) against a
mock transport and asserts the verb, the full path and the JSON body.
"""

API = "https://api.test"
CLIENT_ARGS: dict[str, Any] = {
    "project_id": "test-project",
    "api_key": "key_1",
    "base_url_api": API,
    "base_url_hub": "https://hub.test",
    "api_version": "v2",
    "hub_version": "v2",
}

A = "/v2/membership/auth"

# method name, full path, the rest of the body
CASES = [
    ("save_email_user", f"{A}/register/email", {"email": "ana@example.test", "password": "S3cret-pass!"}),
    ("save_user_name_user", f"{A}/register/user-name", {"userName": "ana", "password": "S3cret-pass!"}),
    ("save_phone_user", f"{A}/register/phone", {"phone": "+15550000000", "password": "S3cret-pass!"}),
    ("finish_invitation", f"{A}/invitation/finish", {"token": "inv_tok", "password": "S3cret-pass!"}),
]
IDS = [case[0] for case in CASES]

# what the caller passes -> what the body carries (None: no marketingOptIn key)
CHOICES = [(True, True), (False, False), ("omitted", None)]
CHOICE_IDS = ["opted-in", "opted-out", "left-out"]


def _capture(seen: list[httpx.Request]) -> Callable[[httpx.Request], httpx.Response]:
    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json={})

    return handler


def _kwargs(fields: dict[str, Any], choice: Any) -> dict[str, Any]:
    return dict(fields) if choice == "omitted" else {**fields, "marketing_opt_in": choice}


def _assert_sent(seen: list[httpx.Request], path: str, fields: dict[str, Any], sent: bool | None) -> None:
    assert len(seen) == 1
    request = seen[0]
    assert request.method == "POST"
    assert request.url.host == "api.test"
    assert request.url.path == path
    body = json.loads(request.content)
    expected = dict(fields) if sent is None else {**fields, "marketingOptIn": sent}
    assert body == expected
    assert "marketing_opt_in" not in body


@pytest.mark.parametrize("choice, sent", CHOICES, ids=CHOICE_IDS)
@pytest.mark.parametrize("name, path, fields", CASES, ids=IDS)
def test_marketing_opt_in(name: str, path: str, fields: dict[str, Any], choice: Any, sent: bool | None) -> None:
    seen: list[httpx.Request] = []
    client = Norbix(**CLIENT_ARGS, http_client=httpx.Client(transport=httpx.MockTransport(_capture(seen))))
    try:
        getattr(client.api.membership, name)(**_kwargs(fields, choice))
    finally:
        client.close()

    _assert_sent(seen, path, fields, sent)


@pytest.mark.parametrize("choice, sent", CHOICES, ids=CHOICE_IDS)
@pytest.mark.parametrize("name, path, fields", CASES, ids=IDS)
def test_async_marketing_opt_in(name: str, path: str, fields: dict[str, Any], choice: Any, sent: bool | None) -> None:
    seen: list[httpx.Request] = []

    async def run() -> None:
        client = AsyncNorbix(**CLIENT_ARGS, http_client=httpx.AsyncClient(transport=httpx.MockTransport(_capture(seen))))
        try:
            await getattr(client.api.membership, name)(**_kwargs(fields, choice))
        finally:
            await client.aclose()

    asyncio.run(run())

    _assert_sent(seen, path, fields, sent)

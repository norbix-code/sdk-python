"""Review batch 6: the contacts list looks contacts up by exact ids.

``ids`` takes contact ids (``ct_…``) or login ids (``usr_…``), at most 200, so a
screen can name the ``usr_…`` ids it shows in one call. Each id goes out as its
own query entry, on the Hub and on the API host, sync and async. Nothing leaves
the process: every call goes to an httpx mock transport.
"""
from __future__ import annotations

import asyncio
from typing import Any
from urllib.parse import parse_qs

import httpx
import pytest

from norbix_python import AsyncNorbix, Norbix

IDS = ["ct_3dmq99Q8Qqk93jitChgNGW", "usr_2R5So1Lbfc7MNr5lkY522S"]
CLIENT_ARGS: dict[str, Any] = {
    "project_id": "test-project",
    "api_key": "key_1",
    "base_url_api": "https://api.example.test",
    "base_url_hub": "https://hub.example.test",
    "api_version": "v2",
    "hub_version": "v2",
}


def _assert_sent(seen: list[httpx.Request], host: str) -> None:
    assert len(seen) == 1
    request = seen[0]
    assert (request.method, request.url.host, request.url.path) == ("GET", host, "/v2/membership/users")
    assert parse_qs(request.url.query.decode()) == {"ids": IDS, "pageSize": ["2"]}


@pytest.mark.parametrize("surface, host", [("hub", "hub.example.test"), ("api", "api.example.test")])
def test_get_all_contacts_sends_each_id_as_its_own_query_entry(surface: str, host: str) -> None:
    seen: list[httpx.Request] = []
    transport = httpx.MockTransport(lambda r: (seen.append(r), httpx.Response(200, json={"items": []}))[1])
    client = Norbix(**CLIENT_ARGS, http_client=httpx.Client(transport=transport))

    getattr(client, surface).membership.get_all_contacts(ids=IDS, pageSize=len(IDS))

    _assert_sent(seen, host)


@pytest.mark.parametrize("surface, host", [("hub", "hub.example.test"), ("api", "api.example.test")])
def test_async_get_all_contacts_sends_each_id_as_its_own_query_entry(surface: str, host: str) -> None:
    seen: list[httpx.Request] = []
    transport = httpx.MockTransport(lambda r: (seen.append(r), httpx.Response(200, json={"items": []}))[1])

    async def run() -> None:
        client = AsyncNorbix(**CLIENT_ARGS, http_client=httpx.AsyncClient(transport=transport))
        try:
            await getattr(client, surface).membership.get_all_contacts(ids=IDS, pageSize=len(IDS))
        finally:
            await client.aclose()

    asyncio.run(run())

    _assert_sent(seen, host)

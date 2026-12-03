from __future__ import annotations

import asyncio
import hashlib
import json
from typing import Any

import httpx
import pytest
from urllib.parse import parse_qs, urlsplit

from norbix_python import (
    AsyncNorbix,
    Norbix,
    SocialSignInResult,
    SocialSignInReturn,
    create_nonce,
    create_pkce_pair,
    parse_social_sign_in_return,
    pkce_challenge,
)

"""The social sign-in start URL: ``client.api.membership.social_sign_in_url``.

The start route answers a redirect to the provider, so it is a URL the browser
navigates to, not a call. A navigation carries no headers: the project id and a
non-PROD env go in the query. Nothing is sent.
"""

ARGS: dict[str, Any] = {
    "project_id": "pr_1",
    "api_key": "key_1",
    "base_url_api": "https://api.test",
    "base_url_hub": "https://hub.test",
    "api_version": "v3",
    "hub_version": "v3",
}


def test_url_carries_the_project_id_and_no_env_for_prod() -> None:
    url = Norbix(**ARGS).api.membership.social_sign_in_url("google")
    assert url == "https://api.test/v3/membership/auth/social/google?projectId=pr_1"


def test_url_encodes_the_return_url() -> None:
    url = Norbix(**ARGS).api.membership.social_sign_in_url(
        "github",
        return_url="https://app.example.com/oauth/callback?next=/a b&x=1",
    )
    assert url == (
        "https://api.test/v3/membership/auth/social/github?projectId=pr_1"
        "&returnUrl=https%3A%2F%2Fapp.example.com%2Foauth%2Fcallback%3Fnext%3D%2Fa%20b%26x%3D1"
    )
    query = parse_qs(urlsplit(url).query)
    assert "mode" not in query
    assert query["returnUrl"] == ["https://app.example.com/oauth/callback?next=/a b&x=1"]


def test_url_puts_a_non_prod_env_in_the_query() -> None:
    url = Norbix(**ARGS, env="TEST").api.membership.social_sign_in_url("okta")
    assert url == "https://api.test/v3/membership/auth/social/okta?projectId=pr_1&env=TEST"


def test_url_escapes_the_provider() -> None:
    url = Norbix(**ARGS).api.membership.social_sign_in_url("a/b")
    assert url == "https://api.test/v3/membership/auth/social/a%2Fb?projectId=pr_1"


def test_async_client_builds_the_same_url() -> None:
    async def run() -> str:
        client = AsyncNorbix(**ARGS)
        try:
            return client.api.membership.social_sign_in_url("google", return_url="https://app.test/cb")
        finally:
            await client.aclose()

    assert asyncio.run(run()) == (
        "https://api.test/v3/membership/auth/social/google?projectId=pr_1&returnUrl=https%3A%2F%2Fapp.test%2Fcb"
    )


def test_exchange_sends_no_credentials_even_with_a_jwt() -> None:
    """The gateway refuses an old JWT on any route; the exchange is how a user signs in again."""
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json={"bearerToken": "a.b.c"})

    args = {**ARGS, "bearer_token": "old.jwt"}
    client = Norbix(**args, http_client=httpx.Client(transport=httpx.MockTransport(handler)))
    answer = client.api.membership.exchange_social_sign_in_code("google", code="c")

    assert len(seen) == 1
    assert seen[0].url.path == "/v3/membership/auth/social/google/exchange"
    assert json.loads(seen[0].content) == {"code": "c"}
    assert "authorization" not in seen[0].headers
    assert seen[0].headers["norbix-project-id"] == "pr_1"
    assert answer["bearerToken"] == "a.b.c"


def test_pkce_matches_the_rfc_7636_appendix_b_vector() -> None:
    assert pkce_challenge("dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk") == "E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM"


def test_create_pkce_pair_makes_a_verifier_and_its_challenge() -> None:
    a, b = create_pkce_pair(), create_pkce_pair()
    assert len(a.code_verifier) == 43 and a.code_verifier != b.code_verifier
    assert a.code_challenge == pkce_challenge(a.code_verifier)
    try:
        pkce_challenge("short")
    except ValueError:
        pass
    else:
        raise AssertionError("a short verifier must be refused")


def test_url_carries_the_code_challenge_last() -> None:
    challenge = "E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM"
    url = Norbix(**ARGS).api.membership.social_sign_in_url(
        "google", return_url="https://app.test/cb", code_challenge=challenge
    )
    assert url == (
        "https://api.test/v3/membership/auth/social/google?projectId=pr_1"
        f"&returnUrl=https%3A%2F%2Fapp.test%2Fcb&codeChallenge={challenge}"
    )


# -- the server-side pair: begin_social_sign_in / complete_social_sign_in ----

VERIFIER = "dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk"


def _recording(seen: list[httpx.Request], answer: dict[str, Any]) -> Any:
    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json=answer)

    return handler


def test_begin_gives_the_start_url_with_the_challenge_of_its_verifier() -> None:
    start = Norbix(**ARGS).api.membership.begin_social_sign_in("google", return_url="https://app.test/cb")

    assert len(start.code_verifier) == 43
    assert start.url == (
        "https://api.test/v3/membership/auth/social/google?projectId=pr_1"
        f"&returnUrl=https%3A%2F%2Fapp.test%2Fcb&codeChallenge={pkce_challenge(start.code_verifier)}"
    )
    assert start.code_verifier not in start.url


def test_begin_with_an_app_return_address() -> None:
    start = Norbix(**ARGS, env="TEST").api.membership.begin_social_sign_in("apple", return_url="myapp://auth/callback")
    assert start.url.startswith(
        "https://api.test/v3/membership/auth/social/apple?projectId=pr_1&env=TEST"
        "&returnUrl=myapp%3A%2F%2Fauth%2Fcallback&codeChallenge="
    )


def test_begin_without_a_return_url_lets_the_gateway_use_the_portal_callback() -> None:
    start = Norbix(**ARGS).api.membership.begin_social_sign_in("google")
    assert start.url.startswith("https://api.test/v3/membership/auth/social/google?projectId=pr_1&codeChallenge=")


def test_the_social_helpers_take_no_mode_any_more() -> None:
    membership = Norbix(**ARGS).api.membership
    with pytest.raises(TypeError):
        membership.social_sign_in_url("google", mode="app")  # type: ignore[call-arg]
    with pytest.raises(TypeError):
        membership.begin_social_sign_in("google", mode="app")  # type: ignore[call-arg]


def test_complete_exchanges_the_code_of_a_return_url_with_the_verifier() -> None:
    seen: list[httpx.Request] = []
    args = {**ARGS, "bearer_token": "old.jwt"}
    client = Norbix(**args, http_client=httpx.Client(
        transport=httpx.MockTransport(_recording(seen, {"bearerToken": "a.b.c", "userId": "usr_1"}))))

    result = client.api.membership.complete_social_sign_in(
        "https://app.example.com/oauth/callback?code=one%2Dtime&provider=google#ignored", VERIFIER
    )

    assert len(seen) == 1
    assert seen[0].method == "POST"
    assert seen[0].url.path == "/v3/membership/auth/social/google/exchange"
    assert json.loads(seen[0].content) == {"code": "one-time", "codeVerifier": VERIFIER}
    assert "authorization" not in seen[0].headers
    assert result == SocialSignInResult(provider="google", token={"bearerToken": "a.b.c", "userId": "usr_1"})
    assert result.signed_in


def test_complete_with_a_bare_query_and_no_verifier_sends_none() -> None:
    seen: list[httpx.Request] = []
    client = Norbix(**ARGS, http_client=httpx.Client(
        transport=httpx.MockTransport(_recording(seen, {"bearerToken": "a.b.c"}))))

    result = client.api.membership.complete_social_sign_in("code=c1&provider=github", None)

    assert json.loads(seen[0].content) == {"code": "c1"}
    assert result.signed_in


def test_complete_uses_the_given_provider_when_the_return_has_none() -> None:
    seen: list[httpx.Request] = []
    client = Norbix(**ARGS, http_client=httpx.Client(
        transport=httpx.MockTransport(_recording(seen, {"bearerToken": "a.b.c"}))))

    result = client.api.membership.complete_social_sign_in("?code=c1", VERIFIER, provider="okta")

    assert seen[0].url.path == "/v3/membership/auth/social/okta/exchange"
    assert result.provider == "okta"


def test_complete_with_no_provider_anywhere_raises_before_a_call() -> None:
    seen: list[httpx.Request] = []
    client = Norbix(**ARGS, http_client=httpx.Client(transport=httpx.MockTransport(_recording(seen, {}))))

    with pytest.raises(ValueError):
        client.api.membership.complete_social_sign_in("?code=c1", VERIFIER)
    assert seen == []


@pytest.mark.parametrize(
    "back, error",
    [
        ("https://app.test/cb?error=state_mismatch", "state_mismatch"),
        ("?error=access_denied&provider=google", "access_denied"),
        ("https://app.test/cb?provider=google", "no_code"),
        ("https://app.test/cb", "no_code"),
        ("", "no_code"),
    ],
)
def test_complete_returns_the_error_without_a_call(back: str, error: str) -> None:
    seen: list[httpx.Request] = []
    client = Norbix(**ARGS, http_client=httpx.Client(transport=httpx.MockTransport(_recording(seen, {}))))

    result = client.api.membership.complete_social_sign_in(back, VERIFIER)

    assert result.error == error
    assert result.token is None and result.link_code is None and not result.signed_in
    assert seen == []


def test_complete_of_a_link_return_gives_the_link_code_without_a_call() -> None:
    seen: list[httpx.Request] = []
    client = Norbix(**ARGS, http_client=httpx.Client(transport=httpx.MockTransport(_recording(seen, {}))))

    result = client.api.membership.complete_social_sign_in(
        "https://app.test/settings?code=link-code&provider=github&intent=link", VERIFIER
    )

    assert result == SocialSignInResult(provider="github", link_code="link-code")
    assert seen == []


def test_async_complete_exchanges_the_code() -> None:
    seen: list[httpx.Request] = []

    async def run() -> SocialSignInResult:
        client = AsyncNorbix(**ARGS, http_client=httpx.AsyncClient(
            transport=httpx.MockTransport(_recording(seen, {"bearerToken": "a.b.c"}))))
        try:
            start = client.api.membership.begin_social_sign_in("google")
            assert start.url.startswith("https://api.test/v3/membership/auth/social/google?projectId=pr_1&codeChallenge=")
            return await client.api.membership.complete_social_sign_in(
                "?code=c1&provider=google", start.code_verifier
            )
        finally:
            await client.aclose()

    result = asyncio.run(run())
    assert json.loads(seen[0].content)["code"] == "c1"
    assert result.token == {"bearerToken": "a.b.c"}


def test_parse_decodes_and_ignores_unknown_and_empty_values() -> None:
    assert parse_social_sign_in_return("?code=a%2Bb+c&provider=&x=1&intent=link") == SocialSignInReturn(
        code="a+b c", provider=None, is_link=True, error=None
    )


@pytest.mark.parametrize(
    "back",
    [
        "next=https://app.test/x&code=c1&provider=google",
        "?next=https://app.test/x&code=c1&provider=google",
        "https://app.test/cb?next=https://app.test/x&code=c1&provider=google",
        "/cb?next=https%3A%2F%2Fapp.test%2Fx&code=c1&provider=google",
    ],
)
def test_parse_reads_a_query_that_holds_a_url_value(back: str) -> None:
    assert parse_social_sign_in_return(back) == SocialSignInReturn(
        code="c1", provider="google", is_link=False, error=None
    )


def test_complete_exchanges_the_code_of_a_bare_query_with_a_url_value() -> None:
    seen: list[httpx.Request] = []
    client = Norbix(**ARGS, http_client=httpx.Client(
        transport=httpx.MockTransport(_recording(seen, {"bearerToken": "a.b.c"}))))

    result = client.api.membership.complete_social_sign_in(
        "next=https://app.test/x&code=c1&provider=google", VERIFIER
    )

    assert json.loads(seen[0].content) == {"code": "c1", "codeVerifier": VERIFIER}
    assert result.signed_in


# -- native sign-in: sign_in_with_id_token / create_nonce ---------------------


def test_sign_in_with_id_token_posts_the_token_with_no_credentials() -> None:
    """A server gets the ID token from its own phone app and trades it for the project JWT."""
    seen: list[httpx.Request] = []
    args = {**ARGS, "bearer_token": "old.jwt"}
    client = Norbix(**args, http_client=httpx.Client(
        transport=httpx.MockTransport(_recording(seen, {"bearerToken": "a.b.c", "userId": "usr_1"}))))

    answer = client.api.membership.sign_in_with_id_token(
        "apple", id_token="h.p.s", raw_nonce="n0nce", given_name="Ana", family_name="Berg")

    assert len(seen) == 1
    assert seen[0].method == "POST"
    assert seen[0].url.path == "/v3/membership/auth/social/apple/id-token"
    assert json.loads(seen[0].content) == {
        "idToken": "h.p.s", "rawNonce": "n0nce", "givenName": "Ana", "familyName": "Berg"}
    assert "authorization" not in seen[0].headers
    assert seen[0].headers["norbix-project-id"] == "pr_1"
    assert answer == {"bearerToken": "a.b.c", "userId": "usr_1"}


def test_sign_in_with_a_facebook_access_token_sends_only_that() -> None:
    seen: list[httpx.Request] = []
    client = Norbix(**ARGS, http_client=httpx.Client(
        transport=httpx.MockTransport(_recording(seen, {"bearerToken": "a.b.c"}))))

    client.api.membership.sign_in_with_id_token("facebook", access_token="EAAB")

    assert seen[0].url.path == "/v3/membership/auth/social/facebook/id-token"
    assert json.loads(seen[0].content) == {"accessToken": "EAAB"}


def test_sign_in_with_id_token_needs_a_token_before_any_call() -> None:
    seen: list[httpx.Request] = []
    client = Norbix(**ARGS, http_client=httpx.Client(transport=httpx.MockTransport(_recording(seen, {}))))
    with pytest.raises(ValueError):
        client.api.membership.sign_in_with_id_token("google", raw_nonce="n0nce")
    assert seen == []


def test_async_sign_in_with_id_token() -> None:
    seen: list[httpx.Request] = []

    async def run() -> Any:
        client = AsyncNorbix(**ARGS, env="TEST", http_client=httpx.AsyncClient(
            transport=httpx.MockTransport(_recording(seen, {"bearerToken": "a.b.c"}))))
        try:
            return await client.api.membership.sign_in_with_id_token("google", id_token="h.p.s")
        finally:
            await client.aclose()

    assert asyncio.run(run()) == {"bearerToken": "a.b.c"}
    assert seen[0].url.path == "/v3/membership/auth/social/google/id-token"
    assert json.loads(seen[0].content) == {"idToken": "h.p.s"}
    assert "authorization" not in seen[0].headers


def test_create_nonce_gives_a_raw_value_and_its_sha256_hex() -> None:
    a, b = create_nonce(), create_nonce()
    assert len(a.raw_nonce) == 43 and a.raw_nonce != b.raw_nonce
    assert a.hashed_nonce == hashlib.sha256(a.raw_nonce.encode("utf-8")).hexdigest()
    assert len(a.hashed_nonce) == 64 and a.hashed_nonce == a.hashed_nonce.lower()

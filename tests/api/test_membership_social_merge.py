from __future__ import annotations

import asyncio
import json
from typing import Any

import httpx
import pytest

from norbix_python import (
    SOCIAL_MERGE_REQUIRED_ERROR_CODE,
    SOCIAL_MERGE_TICKET_INVALID_ERROR_CODE,
    SOCIAL_MERGE_WRONG_PASSWORD_ERROR_CODE,
    AsyncNorbix,
    AuthenticationError,
    Norbix,
    NorbixError,
    SocialMergeRequired,
    SocialSignInResult,
    SocialSignInReturn,
    ValidationError,
    parse_social_sign_in_return,
    read_social_merge_required,
)

"""The merge step of a social sign-in (gateway docs/tasks/social-merge-step.md).

A sign-in whose e-mail belongs to a password account that never verified it
answers ``merge_required`` with a ticket: on the return page as
``?error=merge_required&ticket=…``, from ``sign_in_with_id_token`` / the
exchange as HTTP 409 ``CM-ERRORS-MEMBERSHIP-068``. The app asks for the
password once and calls ``merge_social_sign_in``. Every call goes to a mock
transport; nothing touches the network.
"""

ARGS: dict[str, Any] = {
    "project_id": "pr_1",
    "api_key": "key_1",
    "base_url_api": "https://api.test",
    "base_url_hub": "https://hub.test",
    "api_version": "v3",
    "hub_version": "v3",
}
VERIFIER = "dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk"
TICKET = "t" * 43
TOKEN = {"bearerToken": "a.b.c", "userId": "usr_1", "displayName": "Olivia", "expiresAt": "2027-01-14T00:00:00Z"}


def _recording(seen: list[httpx.Request], status: int, answer: dict[str, Any]) -> Any:
    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(status, json=answer)

    return handler


def _refusal(code: str, message: str, context: dict[str, str]) -> dict[str, Any]:
    """A gateway answer with one ``responseStatus.errors[]`` entry, as the gateway sends it."""
    return {
        "responseStatus": {
            "errorCode": code,
            "message": message,
            "errors": [{"errorCode": code, "message": message, "context": context}],
        }
    }


MERGE_REQUIRED = _refusal(
    SOCIAL_MERGE_REQUIRED_ERROR_CODE,
    "An account with this e-mail already exists. Enter its password to continue with Google.",
    {
        "Reason": "merge_required",
        "NextStep": "Ask for the existing account's password and call the merge route.",
        "Provider": "google",
        "Email": "o***@example.com",
        "Ticket": TICKET,
    },
)


# -- the call: merge_social_sign_in ------------------------------------------


def test_merge_posts_ticket_password_and_verifier_with_no_credentials() -> None:
    """Like the exchange and the id-token call: the gateway judges any token it gets, so none is sent."""
    seen: list[httpx.Request] = []
    args = {**ARGS, "bearer_token": "old.jwt"}
    client = Norbix(**args, http_client=httpx.Client(transport=httpx.MockTransport(_recording(seen, 200, TOKEN))))

    answer = client.api.membership.merge_social_sign_in(
        "google", ticket=TICKET, password="s3cret", code_verifier=VERIFIER
    )

    assert len(seen) == 1
    assert seen[0].method == "POST"
    assert seen[0].url.path == "/v3/membership/auth/social/google/merge"
    assert json.loads(seen[0].content) == {"ticket": TICKET, "password": "s3cret", "codeVerifier": VERIFIER}
    assert "authorization" not in seen[0].headers
    assert seen[0].headers["norbix-project-id"] == "pr_1"
    assert answer == TOKEN


def test_merge_of_a_native_sign_in_sends_no_verifier_and_passes_the_mode() -> None:
    seen: list[httpx.Request] = []
    client = Norbix(**ARGS, env="TEST", http_client=httpx.Client(
        transport=httpx.MockTransport(_recording(seen, 200, {"sessionId": "ses_1", "userId": "usr_1"}))))

    answer = client.api.membership.merge_social_sign_in("apple", ticket=TICKET, password="s3cret", mode="session")

    assert seen[0].url.path == "/v3/membership/auth/social/apple/merge"
    assert json.loads(seen[0].content) == {"ticket": TICKET, "password": "s3cret", "mode": "session"}
    assert seen[0].headers["norbix-env"] == "TEST"
    assert answer["sessionId"] == "ses_1"


def test_merge_needs_ticket_and_password_by_name() -> None:
    membership = Norbix(**ARGS).api.membership
    with pytest.raises(TypeError):
        membership.merge_social_sign_in("google", TICKET, "s3cret")  # type: ignore[misc]
    with pytest.raises(TypeError):
        membership.merge_social_sign_in("google", ticket=TICKET)  # type: ignore[call-arg]


def test_async_merge_posts_the_same_body() -> None:
    seen: list[httpx.Request] = []

    async def run() -> Any:
        client = AsyncNorbix(**ARGS, bearer_token="old.jwt", http_client=httpx.AsyncClient(
            transport=httpx.MockTransport(_recording(seen, 200, TOKEN))))
        try:
            return await client.api.membership.merge_social_sign_in(
                "github", ticket=TICKET, password="s3cret", code_verifier=VERIFIER
            )
        finally:
            await client.aclose()

    assert asyncio.run(run()) == TOKEN
    assert seen[0].url.path == "/v3/membership/auth/social/github/merge"
    assert json.loads(seen[0].content) == {"ticket": TICKET, "password": "s3cret", "codeVerifier": VERIFIER}
    assert "authorization" not in seen[0].headers


# -- the return page: parse_social_sign_in_return / complete_social_sign_in --


def test_parse_reads_the_ticket_and_decodes_the_masked_email() -> None:
    back = parse_social_sign_in_return(
        "https://app.test/oauth/callback?error=merge_required&provider=google&ticket=tkt-1&email=o%2A%2A%2A%40example.com"
    )
    assert back == SocialSignInReturn(
        code=None, provider="google", is_link=False, error="merge_required", ticket="tkt-1", email="o***@example.com"
    )


def test_parse_of_a_plain_return_has_no_ticket_and_no_email() -> None:
    assert parse_social_sign_in_return("?code=c1&provider=google") == SocialSignInReturn(
        code="c1", provider="google", is_link=False, error=None
    )


def test_complete_hands_back_the_merge_with_the_kept_verifier_and_no_call() -> None:
    seen: list[httpx.Request] = []
    client = Norbix(**ARGS, http_client=httpx.Client(transport=httpx.MockTransport(_recording(seen, 200, {}))))

    result = client.api.membership.complete_social_sign_in(
        "https://app.test/oauth/callback?error=merge_required&provider=google&ticket=tkt-1&email=o%2A%2A%2A%40example.com",
        VERIFIER,
    )

    assert seen == []
    assert result == SocialSignInResult(
        provider="google",
        error="merge_required",
        merge=SocialMergeRequired(provider="google", ticket="tkt-1", email="o***@example.com", code_verifier=VERIFIER),
    )
    assert result.merge_required and not result.signed_in
    assert result.error == "merge_required"  # an app that only checks ``error`` lands in its error branch


def test_complete_of_an_app_return_without_an_email_or_a_verifier() -> None:
    seen: list[httpx.Request] = []
    client = Norbix(**ARGS, http_client=httpx.Client(transport=httpx.MockTransport(_recording(seen, 200, {}))))

    result = client.api.membership.complete_social_sign_in(
        "com.example.app://auth/callback?error=merge_required&provider=github&ticket=tkt-2", None
    )

    assert result.merge == SocialMergeRequired(provider="github", ticket="tkt-2")
    assert result.merge is not None and result.merge.email is None and result.merge.code_verifier is None
    assert seen == []


def test_complete_uses_the_given_provider_for_a_merge_return_without_one() -> None:
    client = Norbix(**ARGS, http_client=httpx.Client(transport=httpx.MockTransport(_recording([], 200, {}))))
    result = client.api.membership.complete_social_sign_in("?error=merge_required&ticket=tkt-3", VERIFIER, provider="apple")
    assert result.merge == SocialMergeRequired(provider="apple", ticket="tkt-3", code_verifier=VERIFIER)


def test_merge_required_without_a_ticket_stays_a_plain_error() -> None:
    """An older gateway never sends merge_required; a return without a ticket cannot be merged."""
    client = Norbix(**ARGS, http_client=httpx.Client(transport=httpx.MockTransport(_recording([], 200, {}))))
    result = client.api.membership.complete_social_sign_in("?error=merge_required&provider=google", VERIFIER)
    assert result == SocialSignInResult(provider="google", error="merge_required")
    assert not result.merge_required


def test_other_errors_and_a_code_have_no_merge() -> None:
    seen: list[httpx.Request] = []
    client = Norbix(**ARGS, http_client=httpx.Client(transport=httpx.MockTransport(_recording(seen, 200, TOKEN))))
    assert client.api.membership.complete_social_sign_in("?error=email_in_use&provider=google&ticket=x", VERIFIER).merge is None
    assert seen == []
    assert client.api.membership.complete_social_sign_in("?code=c1&provider=google&ticket=x", VERIFIER).merge is None
    assert len(seen) == 1


def test_async_complete_hands_back_the_merge_then_the_merge_call_signs_in() -> None:
    seen: list[httpx.Request] = []

    async def run() -> tuple[SocialSignInResult, Any]:
        client = AsyncNorbix(**ARGS, http_client=httpx.AsyncClient(
            transport=httpx.MockTransport(_recording(seen, 200, TOKEN))))
        try:
            start = client.api.membership.begin_social_sign_in("google")
            result = await client.api.membership.complete_social_sign_in(
                "?error=merge_required&provider=google&ticket=tkt-1&email=o%2A%2A%2A%40example.com", start.code_verifier
            )
            assert result.merge is not None
            token = await client.api.membership.merge_social_sign_in(
                result.merge.provider,
                ticket=result.merge.ticket,
                password="s3cret",
                code_verifier=result.merge.code_verifier,
            )
            return result, token
        finally:
            await client.aclose()

    result, token = asyncio.run(run())
    assert len(seen) == 1 and seen[0].url.path == "/v3/membership/auth/social/google/merge"
    body = json.loads(seen[0].content)
    assert body["ticket"] == "tkt-1" and body["password"] == "s3cret"
    assert result.merge is not None and body["codeVerifier"] == result.merge.code_verifier
    assert token == TOKEN


# -- the error helper: read_social_merge_required ---------------------------


def test_read_merge_required_from_a_failed_native_sign_in() -> None:
    seen: list[httpx.Request] = []
    client = Norbix(**ARGS, http_client=httpx.Client(transport=httpx.MockTransport(_recording(seen, 409, MERGE_REQUIRED))))

    with pytest.raises(NorbixError) as caught:
        client.api.membership.sign_in_with_id_token("google", id_token="h.p.s", raw_nonce="n0nce")

    err = caught.value
    assert err.status == 409 and err.code == SOCIAL_MERGE_REQUIRED_ERROR_CODE
    merge = read_social_merge_required(err)
    assert merge == SocialMergeRequired(
        provider="google",
        ticket=TICKET,
        email="o***@example.com",
        message="An account with this e-mail already exists. Enter its password to continue with Google.",
        next_step="Ask for the existing account's password and call the merge route.",
    )
    assert merge is not None and merge.code_verifier is None


def test_read_merge_required_from_a_failed_exchange() -> None:
    client = Norbix(**ARGS, http_client=httpx.Client(transport=httpx.MockTransport(_recording([], 409, MERGE_REQUIRED))))

    with pytest.raises(NorbixError) as caught:
        client.api.membership.exchange_social_sign_in_code("google", code="c1", codeVerifier=VERIFIER)

    merge = read_social_merge_required(caught.value)
    assert merge is not None and merge.ticket == TICKET and merge.provider == "google"


def test_read_merge_required_accepts_camel_case_context_keys() -> None:
    err = NorbixError(
        "merge",
        status=409,
        code=SOCIAL_MERGE_REQUIRED_ERROR_CODE,
        context={"reason": "merge_required", "ticket": "tkt-1", "provider": "apple", "email": "a***@b.c"},
    )
    assert read_social_merge_required(err) == SocialMergeRequired(
        provider="apple", ticket="tkt-1", email="a***@b.c", message="merge"
    )


def test_read_merge_required_is_none_for_anything_else() -> None:
    assert read_social_merge_required(None) is None
    assert read_social_merge_required(ValueError(SOCIAL_MERGE_REQUIRED_ERROR_CODE)) is None
    assert read_social_merge_required(NorbixError("x", status=409, code="CM-ERRORS-MEMBERSHIP-055")) is None
    # The right code but no ticket: nothing to merge with.
    assert read_social_merge_required(
        NorbixError("x", status=409, code=SOCIAL_MERGE_REQUIRED_ERROR_CODE, context={"Provider": "google"})
    ) is None
    # email_in_use from an older gateway carries no ticket either.
    assert read_social_merge_required(
        NorbixError("x", status=400, code="CM-ERRORS-MEMBERSHIP-054", context={"Reason": "email_in_use"})
    ) is None


# -- refusals of the merge route ----------------------------------------------


def test_wrong_password_is_an_authentication_error_with_the_attempts_left() -> None:
    seen: list[httpx.Request] = []
    answer = _refusal(
        SOCIAL_MERGE_WRONG_PASSWORD_ERROR_CODE,
        "Wrong password.",
        {"Reason": "wrong_password", "NextStep": "Try again.", "AttemptsLeft": "4"},
    )
    client = Norbix(**ARGS, http_client=httpx.Client(transport=httpx.MockTransport(_recording(seen, 401, answer))))

    with pytest.raises(AuthenticationError) as caught:
        client.api.membership.merge_social_sign_in("google", ticket=TICKET, password="nope", code_verifier=VERIFIER)

    err = caught.value
    assert len(seen) == 1
    assert err.status == 401 and err.code == SOCIAL_MERGE_WRONG_PASSWORD_ERROR_CODE
    assert err.context["Reason"] == "wrong_password"
    assert err.context["AttemptsLeft"] == "4"
    assert err.context["NextStep"] == "Try again."
    assert read_social_merge_required(err) is None


def test_a_spent_ticket_is_a_validation_error_that_says_to_start_again() -> None:
    answer = _refusal(
        SOCIAL_MERGE_TICKET_INVALID_ERROR_CODE,
        "The ticket is no longer valid.",
        {"Reason": "ticket_invalid", "NextStep": "Start the sign-in again."},
    )
    client = Norbix(**ARGS, http_client=httpx.Client(transport=httpx.MockTransport(_recording([], 400, answer))))

    with pytest.raises(ValidationError) as caught:
        client.api.membership.merge_social_sign_in("google", ticket=TICKET, password="s3cret")

    assert caught.value.code == SOCIAL_MERGE_TICKET_INVALID_ERROR_CODE
    assert caught.value.context["Reason"] == "ticket_invalid"

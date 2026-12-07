from __future__ import annotations

import asyncio
import json
from typing import Any

import httpx
import pytest

from norbix_python import (
    SIGN_IN_CODE_CANNOT_SEND_ERROR_CODE,
    SIGN_IN_CODE_LOCKED_ERROR_CODE,
    SIGN_IN_CODE_NEEDED_ERROR_CODE,
    SIGN_IN_CODE_TOO_MANY_ERROR_CODE,
    SIGN_IN_CODE_WRONG_ERROR_CODE,
    AsyncNorbix,
    AuthenticationError,
    LoginCredentials,
    Norbix,
    NorbixError,
    SignInCodeError,
    is_sign_in_code_error,
)
from norbix_python.errors import error_from_body

"""The e-mailed code after the password (project setting ``RequireSignInEmailCode``).

``login`` (sync and async) sends ``sign_in_code`` as ``meta.signInCode``; the
gateway's 401 answers 055-059 are raised as ``SignInCodeError``, still an
``AuthenticationError``. Every call goes to a mock transport.
"""

API = "https://api.test"
CLIENT_ARGS: dict[str, Any] = {
    "project_id": "test-project",
    "base_url_api": API,
    "base_url_hub": "https://hub.test",
    "api_version": "v2",
    "hub_version": "v2",
}

MESSAGE = "A sign-in code was sent to to•••@bookclub.example. Enter it to finish signing in."

# The gateway's answer, as it arrives.
CODE_NEEDED = {
    "responseStatus": {
        "errorCode": "CM-ERRORS-MEMBERSHIP-USERS-055",
        "message": MESSAGE,
        "stackTrace": "\n",
        "meta": {"method": "EmailCode", "sentTo": "to•••@bookclub.example"},
    }
}

OTHER_KINDS = [
    (SIGN_IN_CODE_WRONG_ERROR_CODE, "CM-ERRORS-MEMBERSHIP-USERS-056", "wrong_code"),
    (SIGN_IN_CODE_LOCKED_ERROR_CODE, "CM-ERRORS-MEMBERSHIP-USERS-057", "locked"),
    (SIGN_IN_CODE_TOO_MANY_ERROR_CODE, "CM-ERRORS-MEMBERSHIP-USERS-058", "too_many_codes"),
    (SIGN_IN_CODE_CANNOT_SEND_ERROR_CODE, "CM-ERRORS-MEMBERSHIP-USERS-059", "cannot_send"),
]

SIGNED_IN = {"bearerToken": "jwt_1", "userId": "usr_1"}

TOM = {"user_name": "tom.baker@bookclub.example", "password": "S3cret-pass!"}


def _refusal(code: str, message: str = "No.") -> dict[str, Any]:
    return {"responseStatus": {"errorCode": code, "message": message, "stackTrace": "\n"}}


def _handler(seen: list[httpx.Request], status: int, answer: Any) -> Any:
    def handle(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(status, json=answer)

    return handle


def _login(credentials: LoginCredentials, status: int, answer: Any, *, use_async: bool) -> tuple[Any, list[httpx.Request], Any]:
    """One login against a mock answer: (result or raised error, requests sent, client)."""
    seen: list[httpx.Request] = []
    transport = httpx.MockTransport(_handler(seen, status, answer))
    if not use_async:
        client = Norbix(**CLIENT_ARGS, http_client=httpx.Client(transport=transport))
        try:
            return client.login(credentials), seen, client
        except NorbixError as exc:
            return exc, seen, client

    async def run() -> tuple[Any, list[httpx.Request], Any]:
        async with httpx.AsyncClient(transport=transport) as http:
            async_client = AsyncNorbix(**CLIENT_ARGS, http_client=http)
            try:
                return await async_client.login(credentials), seen, async_client
            except NorbixError as exc:
                return exc, seen, async_client

    return asyncio.run(run())


BOTH = pytest.mark.parametrize("use_async", [False, True], ids=["sync", "async"])


@BOTH
def test_code_needed_is_a_typed_authentication_error(use_async: bool) -> None:
    err, seen, client = _login(LoginCredentials(**TOM), 401, CODE_NEEDED, use_async=use_async)

    assert isinstance(err, SignInCodeError)
    assert isinstance(err, AuthenticationError)
    assert is_sign_in_code_error(err)
    assert err.kind == "code_needed"
    assert err.method == "EmailCode"
    assert err.sent_to == "to•••@bookclub.example"
    assert err.code == SIGN_IN_CODE_NEEDED_ERROR_CODE == "CM-ERRORS-MEMBERSHIP-USERS-055"
    assert err.error_code == err.code
    assert err.status == 401
    assert err.http_status == 401
    assert err.message == MESSAGE
    assert err.body == CODE_NEEDED
    # Nobody is signed in, and the sign-in was sent once: a retry would send a second code.
    assert len(seen) == 1
    assert client._transport._cfg.bearer_token is None


@BOTH
@pytest.mark.parametrize(("constant", "code", "kind"), OTHER_KINDS, ids=[k[2] for k in OTHER_KINDS])
def test_the_other_answers_carry_their_kind(constant: str, code: str, kind: str, use_async: bool) -> None:
    assert constant == code
    credentials = LoginCredentials(**TOM, sign_in_code="000000")
    err, seen, _ = _login(credentials, 401, _refusal(code), use_async=use_async)

    assert isinstance(err, SignInCodeError)
    assert isinstance(err, AuthenticationError)
    assert err.kind == kind
    assert err.code == code
    assert err.status == 401
    assert err.method is None
    assert err.sent_to is None
    assert len(seen) == 1


@BOTH
def test_a_wrong_password_stays_the_plain_error(use_async: bool) -> None:
    answer = _refusal("CM-ERRORS-MEMBERSHIP-USERS-007", "Invalid user name or password.")
    err, seen, _ = _login(LoginCredentials(**TOM), 401, answer, use_async=use_async)

    assert type(err) is AuthenticationError
    assert not is_sign_in_code_error(err)
    assert err.code == "CM-ERRORS-MEMBERSHIP-USERS-007"
    assert err.status == 401
    assert len(seen) == 1


@BOTH
def test_the_code_travels_in_meta(use_async: bool) -> None:
    credentials = LoginCredentials(**TOM, sign_in_code="123456")
    result, seen, client = _login(credentials, 200, SIGNED_IN, use_async=use_async)

    assert result == SIGNED_IN
    assert len(seen) == 1
    assert str(seen[0].url) == f"{API}/auth"
    assert "authorization" not in seen[0].headers
    assert json.loads(seen[0].content) == {
        "userName": "tom.baker@bookclub.example",
        "password": "S3cret-pass!",
        "provider": "credentials",
        "rememberMe": False,
        "meta": {"signInCode": "123456"},
    }
    assert client._transport._cfg.bearer_token == "jwt_1"


@BOTH
def test_the_code_keeps_the_callers_meta(use_async: bool) -> None:
    meta = {"device": "kiosk-1"}
    credentials = LoginCredentials(**TOM, signInCode="123456", meta=meta)
    _, seen, _ = _login(credentials, 200, SIGNED_IN, use_async=use_async)

    assert json.loads(seen[0].content)["meta"] == {"device": "kiosk-1", "signInCode": "123456"}
    assert "signInCode" not in json.loads(seen[0].content)
    # The caller's own dict is not changed.
    assert meta == {"device": "kiosk-1"}


@BOTH
@pytest.mark.parametrize("extra", [{}, {"sign_in_code": None}, {"sign_in_code": ""}], ids=["absent", "none", "empty"])
def test_no_code_leaves_the_body_as_it_was(extra: dict[str, Any], use_async: bool) -> None:
    _, seen, _ = _login(LoginCredentials(**TOM, **extra), 200, SIGNED_IN, use_async=use_async)

    body = json.loads(seen[0].content)
    assert body == {
        "userName": "tom.baker@bookclub.example",
        "password": "S3cret-pass!",
        "provider": "credentials",
        "rememberMe": False,
    }
    assert list(body) == ["userName", "password", "provider", "rememberMe"]


def test_meta_alone_is_sent_as_given() -> None:
    credentials = LoginCredentials(**TOM, meta={"device": "kiosk-1"})
    _, seen, _ = _login(credentials, 200, SIGNED_IN, use_async=False)

    assert json.loads(seen[0].content)["meta"] == {"device": "kiosk-1"}


def test_the_code_is_read_from_the_errors_list_too() -> None:
    body = {
        "responseStatus": {
            "errors": [{"errorCode": "CM-ERRORS-MEMBERSHIP-USERS-056", "message": "Wrong code."}],
        }
    }
    err = error_from_body(body=body, status=401)

    assert isinstance(err, SignInCodeError)
    assert err.kind == "wrong_code"
    assert err.message == "Wrong code."


@pytest.mark.parametrize("status", [200, 400, 403])
def test_only_a_401_is_a_sign_in_code_answer(status: int) -> None:
    err = error_from_body(body=CODE_NEEDED, status=status)

    assert not isinstance(err, SignInCodeError)
    assert err.code == "CM-ERRORS-MEMBERSHIP-USERS-055"

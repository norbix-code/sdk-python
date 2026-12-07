from __future__ import annotations

import math
import time
from email.utils import parsedate_to_datetime
from typing import Any, Literal


class ErrorItem:
    """One error inside the gateway's ``responseStatus.errors`` list."""

    def __init__(
        self,
        *,
        error_code: str = "",
        message: str = "",
        field_name: str = "",
        context: dict[str, Any] | None = None,
    ) -> None:
        self.error_code = error_code
        self.message = message
        self.field_name = field_name
        self.context = context or {}

    def __repr__(self) -> str:  # pragma: no cover - debugging aid
        return (
            f"ErrorItem(error_code={self.error_code!r}, message={self.message!r}, "
            f"field_name={self.field_name!r})"
        )


class NorbixError(Exception):
    """Base error for Norbix SDK failures."""

    def __init__(
        self,
        message: str,
        *,
        status: int = 0,
        code: str = "NORBIX_ERROR",
        details: dict[str, Any] | None = None,
        errors: list[ErrorItem] | None = None,
        body: Any = None,
        context: dict[str, Any] | None = None,
        retry_after_seconds: int | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status = status
        self.code = code
        self.details = details or {}
        #: Every error the gateway sent, in the order it sent them.
        self.errors = errors or []
        #: The answer exactly as it arrived, for whoever needs the rest of it.
        self.body = body
        #: Extra facts about the error the message came from — the missing
        #: permission, the reference id of an internal error. Empty when none.
        self.context = context or {}
        #: Seconds to wait before sending again, from the answer's
        #: ``Retry-After`` header: the number itself, or the seconds until the
        #: HTTP date it names (never below 0). ``None`` when the header is
        #: absent or unreadable. A 429 ``CM-ERRORS-LOGGING-003`` from
        #: ``write_logs`` carries it.
        self.retry_after_seconds = retry_after_seconds

    @property
    def http_status(self) -> int:
        """Same value as :attr:`status`. The name every Norbix SDK uses."""
        return self.status

    @property
    def error_code(self) -> str:
        """Same value as :attr:`code`. The name every Norbix SDK uses."""
        return self.code

    def __str__(self) -> str:
        return f"{self.code} ({self.status}): {self.message}"


class AuthenticationError(NorbixError):
    """Invalid credentials, expired token, or missing auth."""

    def __init__(
        self,
        message: str,
        *,
        status: int = 0,
        code: str = "NORBIX_AUTHENTICATION_ERROR",
        details: dict[str, Any] | None = None,
        errors: list[ErrorItem] | None = None,
        body: Any = None,
        context: dict[str, Any] | None = None,
        retry_after_seconds: int | None = None,
    ) -> None:
        super().__init__(
            message,
            status=status,
            code=code,
            details=details,
            errors=errors,
            body=body,
            context=context,
            retry_after_seconds=retry_after_seconds,
        )


class NotFoundError(NorbixError):
    """Resource does not exist (HTTP 404)."""

    def __init__(
        self,
        message: str,
        *,
        status: int = 404,
        code: str = "NORBIX_NOT_FOUND",
        details: dict[str, Any] | None = None,
        errors: list[ErrorItem] | None = None,
        body: Any = None,
        context: dict[str, Any] | None = None,
        retry_after_seconds: int | None = None,
    ) -> None:
        super().__init__(
            message,
            status=status,
            code=code,
            details=details,
            errors=errors,
            body=body,
            context=context,
            retry_after_seconds=retry_after_seconds,
        )


class RateLimitError(NorbixError):
    """Too many requests (HTTP 429)."""

    def __init__(
        self,
        message: str,
        *,
        status: int = 429,
        code: str = "NORBIX_RATE_LIMIT",
        details: dict[str, Any] | None = None,
        errors: list[ErrorItem] | None = None,
        body: Any = None,
        context: dict[str, Any] | None = None,
        retry_after_seconds: int | None = None,
    ) -> None:
        super().__init__(
            message,
            status=status,
            code=code,
            details=details,
            errors=errors,
            body=body,
            context=context,
            retry_after_seconds=retry_after_seconds,
        )


class ValidationError(NorbixError):
    """Invalid request payload or parameters (HTTP 400 / 422)."""

    def __init__(
        self,
        message: str,
        *,
        status: int = 0,
        code: str = "NORBIX_VALIDATION_ERROR",
        details: dict[str, Any] | None = None,
        errors: list[ErrorItem] | None = None,
        body: Any = None,
        context: dict[str, Any] | None = None,
        retry_after_seconds: int | None = None,
    ) -> None:
        super().__init__(
            message,
            status=status,
            code=code,
            details=details,
            errors=errors,
            body=body,
            context=context,
            retry_after_seconds=retry_after_seconds,
        )


class WorkflowRunTimeoutError(NorbixError):
    """``wait_for_run`` gave up: the run was still running when the time ran out.

    :attr:`run` is the last run read (a :class:`~norbix_python.WorkflowRun`), so
    the caller can see its ``status`` and steps and keep waiting if it wants to.
    """

    def __init__(
        self,
        message: str,
        *,
        run: dict[str, Any],
        code: str = "NORBIX_WORKFLOW_RUN_TIMEOUT",
    ) -> None:
        super().__init__(message, code=code, context={"runId": run.get("runId")})
        #: The last run read before the time ran out.
        self.run = run


#: Password sign-in refused because the user's e-mail address is not verified
#: yet, while the project requires verification (HTTP 401). Show "check your
#: inbox" and offer ``norbix.api.membership.resend_email_address_verification(email)``.
EMAIL_NOT_VERIFIED_ERROR_CODE = "CM-ERRORS-MEMBERSHIP-USERS-052"


def is_email_not_verified_error(err: object) -> bool:
    """``True`` when ``err`` is the "e-mail not verified" sign-in refusal.

    Matches :data:`EMAIL_NOT_VERIFIED_ERROR_CODE` on the error itself or on any
    item of its ``errors`` list.
    """
    if not isinstance(err, NorbixError):
        return False
    codes = [err.code, *(item.error_code for item in err.errors)]
    return EMAIL_NOT_VERIFIED_ERROR_CODE in codes


#: The answers of the second sign-in step of a project that asks for an e-mailed
#: code after the password (project setting ``RequireSignInEmailCode``). All are
#: HTTP 401 on the password sign-in.
SIGN_IN_CODE_NEEDED_ERROR_CODE = "CM-ERRORS-MEMBERSHIP-USERS-055"
SIGN_IN_CODE_WRONG_ERROR_CODE = "CM-ERRORS-MEMBERSHIP-USERS-056"
SIGN_IN_CODE_LOCKED_ERROR_CODE = "CM-ERRORS-MEMBERSHIP-USERS-057"
SIGN_IN_CODE_TOO_MANY_ERROR_CODE = "CM-ERRORS-MEMBERSHIP-USERS-058"
SIGN_IN_CODE_CANNOT_SEND_ERROR_CODE = "CM-ERRORS-MEMBERSHIP-USERS-059"

#: What the second sign-in step said:
#:
#: - ``code_needed`` — the password was right, a 6-digit code was e-mailed,
#:   nobody is signed in yet. Ask for the code and send the same user name and
#:   password again with ``sign_in_code``. The same request without a code sends
#:   a new one (not within 30 seconds of the last).
#: - ``wrong_code`` — the code is wrong, used or older than 10 minutes.
#: - ``locked`` — five wrong codes: code sign-in is locked for 30 minutes.
#: - ``too_many_codes`` — five codes were sent within 30 minutes.
#: - ``cannot_send`` — the project cannot send the e-mail right now.
SignInCodeKind = Literal["code_needed", "wrong_code", "locked", "too_many_codes", "cannot_send"]

_SIGN_IN_CODE_KINDS: dict[str, SignInCodeKind] = {
    SIGN_IN_CODE_NEEDED_ERROR_CODE: "code_needed",
    SIGN_IN_CODE_WRONG_ERROR_CODE: "wrong_code",
    SIGN_IN_CODE_LOCKED_ERROR_CODE: "locked",
    SIGN_IN_CODE_TOO_MANY_ERROR_CODE: "too_many_codes",
    SIGN_IN_CODE_CANNOT_SEND_ERROR_CODE: "cannot_send",
}


class SignInCodeError(AuthenticationError):
    """A password sign-in (``login``) stopped at the second step.

    It is still an :class:`AuthenticationError` (HTTP 401), so older ``except``
    blocks keep working; :attr:`kind` says which answer it is. For
    ``code_needed``, :attr:`method` is how the code travels (``EmailCode``) and
    :attr:`sent_to` is the masked address (``to•••@example.com``) to show the
    user. The SDK never keeps the password: the app holds it until the code is
    typed.
    """

    def __init__(
        self,
        message: str,
        *,
        kind: SignInCodeKind,
        method: str | None = None,
        sent_to: str | None = None,
        status: int = 401,
        code: str = SIGN_IN_CODE_NEEDED_ERROR_CODE,
        details: dict[str, Any] | None = None,
        errors: list[ErrorItem] | None = None,
        body: Any = None,
        context: dict[str, Any] | None = None,
        retry_after_seconds: int | None = None,
    ) -> None:
        super().__init__(
            message,
            status=status,
            code=code,
            details=details,
            errors=errors,
            body=body,
            context=context,
            retry_after_seconds=retry_after_seconds,
        )
        #: Which answer of the second sign-in step this is.
        self.kind: SignInCodeKind = kind
        #: How the code travels. ``EmailCode`` today. Set for ``code_needed``.
        self.method = method
        #: The masked address the code went to. Set for ``code_needed``.
        self.sent_to = sent_to


def is_sign_in_code_error(err: object) -> bool:
    """``True`` when ``err`` is an answer of the second sign-in step.

    The same as ``isinstance(err, SignInCodeError)``.
    """
    return isinstance(err, SignInCodeError)


def error_from_http(
    *,
    message: str,
    status: int,
    code: str,
    details: dict[str, Any],
    errors: list[ErrorItem] | None = None,
    body: Any = None,
    context: dict[str, Any] | None = None,
    retry_after_seconds: int | None = None,
) -> NorbixError:
    kwargs: dict[str, Any] = {
        "status": status,
        "code": code,
        "details": details,
        "errors": errors,
        "body": body,
        "context": context,
        "retry_after_seconds": retry_after_seconds,
    }
    if status == 404:
        return NotFoundError(message, **kwargs)
    if status == 429:
        return RateLimitError(message, **kwargs)
    if status == 401 or status == 403:
        return AuthenticationError(message, **kwargs)
    if status == 400 or status == 422:
        return ValidationError(message, **kwargs)
    return NorbixError(message, **kwargs)


def _response_status_of(body: Any) -> dict[str, Any] | None:
    """The ``responseStatus`` block of a body, whatever the casing of the key."""
    if not isinstance(body, dict):
        return None
    for key in ("responseStatus", "ResponseStatus"):
        value = body.get(key)
        if isinstance(value, dict):
            return value
    return None


def says_it_failed(body: Any) -> bool:
    """``True`` when the body carries ``responseStatus.isSuccess = False``.

    The gateway answers a business refusal — an unknown id, a rule that says
    no — with HTTP 200 and that flag. Without this check the SDK would hand
    such an answer back as a value and the caller would carry on as if the call
    had worked (10b-files, issue #67).
    """
    status = _response_status_of(body)
    if status is None:
        return False
    for key in ("isSuccess", "IsSuccess"):
        if key in status:
            return status[key] is False
    return False


def _items_of(value: Any) -> list[ErrorItem]:
    if not isinstance(value, list):
        return []
    items: list[ErrorItem] = []
    for entry in value:
        if not isinstance(entry, dict):
            continue
        context = entry.get("context")
        items.append(
            ErrorItem(
                error_code=_text(entry.get("errorCode")),
                message=_text(entry.get("message")),
                field_name=_text(entry.get("fieldName")),
                context=context if isinstance(context, dict) else None,
            )
        )
    return items


def _text(value: Any) -> str:
    return value if isinstance(value, str) and value else ""


def _context_of(value: Any) -> dict[str, Any] | None:
    return value if isinstance(value, dict) and value else None


def retry_after_seconds_of(value: str | None, *, now: float | None = None) -> int | None:
    """A ``Retry-After`` header value as whole seconds.

    The number itself, or the seconds from ``now`` (default: the current time)
    until the HTTP date it names, never below 0. ``None`` when the value is
    absent or unreadable.
    """
    if value is None or not value.strip():
        return None
    value = value.strip()
    try:
        seconds: float | None = float(value)
    except ValueError:
        seconds = None
    if seconds is not None:
        if not math.isfinite(seconds) or seconds < 0:
            return None
        return math.ceil(seconds)
    try:
        at = parsedate_to_datetime(value)
    except (TypeError, ValueError, IndexError):
        return None
    if at.tzinfo is None:
        return None
    current = time.time() if now is None else now
    return max(0, math.ceil(at.timestamp() - current))


def error_from_body(
    *,
    body: Any,
    status: int,
    text: str = "",
    retry_after_seconds: int | None = None,
) -> NorbixError:
    """Build the error a gateway answer describes.

    Each of message, code and context is taken from the first place that has
    it, in this order:

    1. the first entry of ``responseStatus.errors[]`` that has a message or a
       code — that is where the gateway puts them;
    2. ``responseStatus.message`` / ``errorCode`` / ``context``;
    3. the top-level ``message`` / ``errorCode`` / ``context`` (an answer from
       outside the service layer, such as an internal error with a reference id).

    ``Request failed (HTTP <status>)`` and ``HTTP_<status>`` are the last
    fallback, used when the body says nothing at all — a 502 page that is not
    JSON, say. Every entry of ``errors[]`` is kept in :attr:`NorbixError.errors`
    and the body as it arrived in :attr:`NorbixError.body`. The transport passes
    the answer's ``Retry-After`` as ``retry_after_seconds``.
    """
    details: dict[str, Any] = body if isinstance(body, dict) else {}
    response_status = _response_status_of(body) or {}

    items = _items_of(response_status.get("errors"))
    first = next((i for i in items if i.message or i.error_code), None)

    message = (
        (first.message if first else "")
        or _text(response_status.get("message"))
        or _text(details.get("message"))
    )
    code = (
        (first.error_code if first else "")
        or _text(response_status.get("errorCode"))
        or _text(details.get("errorCode"))
    )
    context = (
        (_context_of(first.context) if first else None)
        or _context_of(response_status.get("context"))
        or _context_of(details.get("context"))
    )

    if not message:
        message = f"Request failed (HTTP {status})"
    if not code:
        # Callers switch on ``code``, so it is never left empty; the gateway's
        # own code wins whenever the gateway sent one.
        code = f"HTTP_{status}"

    raw = body if body is not None else (text or None)

    if status == 401:
        kind = next(
            (
                _SIGN_IN_CODE_KINDS[c]
                for c in (code, *(item.error_code for item in items))
                if c in _SIGN_IN_CODE_KINDS
            ),
            None,
        )
        if kind is not None:
            # ``method`` / ``sentTo`` travel in ``responseStatus.meta``.
            meta = response_status.get("meta")
            meta = meta if isinstance(meta, dict) else {}
            return SignInCodeError(
                message,
                kind=kind,
                method=_text(meta.get("method")) or None,
                sent_to=_text(meta.get("sentTo")) or None,
                status=status,
                code=code,
                details=details,
                errors=items,
                body=raw,
                context=context,
                retry_after_seconds=retry_after_seconds,
            )

    return error_from_http(
        message=message,
        status=status,
        code=code,
        details=details,
        errors=items,
        body=raw,
        context=context,
        retry_after_seconds=retry_after_seconds,
    )

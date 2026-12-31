"""Social sign-in for a server: the start (``begin_social_sign_in``) and the return page
(``complete_social_sign_in``) of ``client.api.membership``, and what they hand back.

The gateway sends the browser to the return page with ``?code=…&provider=…``
(``&intent=link`` for a link identity), or with ``?error=…``. The code lasts 2
minutes and works once.

The merge step: when the sign-in's e-mail belongs to a password account that
never verified it, the gateway answers ``merge_required`` with a short-lived
ticket (on the return page ``?error=merge_required&provider=…&ticket=…&email=…``;
from ``sign_in_with_id_token`` / the exchange an HTTP 409
``CM-ERRORS-MEMBERSHIP-068``). The app asks for that account's password once
and calls ``merge_social_sign_in``: the e-mail is verified, the provider
linked, the person signed in.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, NamedTuple
from urllib.parse import parse_qsl

from .errors import NorbixError

#: A social sign-in stopped at the merge step (HTTP 409): the e-mail belongs to a
#: password account that never verified it. ``context``: ``Reason``
#: ``merge_required``, ``Ticket``, ``Provider``, ``Email`` (masked), ``NextStep``.
#: Read it with ``read_social_merge_required(err)``.
SOCIAL_MERGE_REQUIRED_ERROR_CODE = "CM-ERRORS-MEMBERSHIP-068"
#: ``merge_social_sign_in`` refused the password (HTTP 401, an
#: ``AuthenticationError``): ``context["Reason"]`` ``wrong_password``,
#: ``context["AttemptsLeft"]`` ``"4"`` … ``"0"`` (5 tries per ticket; at 0 the
#: ticket is spent). Each try also counts toward the account's own lockout.
SOCIAL_MERGE_WRONG_PASSWORD_ERROR_CODE = "CM-ERRORS-MEMBERSHIP-069"
#: ``merge_social_sign_in`` refused the ticket (HTTP 400, a ``ValidationError``):
#: ``context["Reason"]`` ``ticket_invalid`` — unknown, used up, expired, another
#: provider, or a wrong / missing ``code_verifier`` (then the ticket is spent).
#: Start the sign-in again.
SOCIAL_MERGE_TICKET_INVALID_ERROR_CODE = "CM-ERRORS-MEMBERSHIP-070"

_URL_START = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*://")


class SocialSignInStart(NamedTuple):
    """Where to send the browser, and the PKCE verifier to keep.

    ``url``: the start URL on the project's own API host, with ``codeChallenge``.
    ``code_verifier``: keep it server-side (the user's session); never put it in a URL.
    """

    url: str
    code_verifier: str


class SocialSignInReturn(NamedTuple):
    """What the gateway put on a return URL (``parse_social_sign_in_return``).

    ``ticket`` and ``email`` (masked) come with ``error == "merge_required"``.
    """

    code: str | None
    provider: str | None
    is_link: bool
    error: str | None
    ticket: str | None = None
    email: str | None = None


@dataclass(frozen=True)
class SocialMergeRequired:
    """A social sign-in stopped at the merge step: ask for the password, then merge.

    The e-mail of the provider account belongs to a password account of this
    project that never verified it. Show ``email`` (masked, ``o***@example.com``),
    ask for that account's password once, and call
    ``merge_social_sign_in(provider, ticket=ticket, password=…,
    code_verifier=code_verifier)``. The ticket lives a few minutes and allows
    5 password tries.

    - ``provider`` / ``ticket``: pass both to the merge call.
    - ``email``: the masked address to show; ``None`` when the gateway sent none.
    - ``code_verifier``: the PKCE verifier of the web start, handed back by
      ``complete_social_sign_in`` so it is not lost with the session value;
      ``None`` for a native sign-in (no PKCE) or when read from an error.
    - ``message`` / ``next_step``: the gateway's words (from an error only).
    """

    provider: str
    ticket: str
    email: str | None = None
    code_verifier: str | None = None
    message: str | None = None
    next_step: str | None = None


@dataclass(frozen=True)
class SocialSignInResult:
    """The outcome of ``complete_social_sign_in``: one of ``token``, ``link_code``, ``error``.

    - ``token``: the exchange answer (``bearerToken``, ``userId``, ``displayName``,
      ``expiresAt``, ``meta.credentialVersion``) — signed in.
    - ``link_code``: the one-time code of a link return (``intent=link``); finish
      it as the signed-in user with ``link_identity``. No call was made.
    - ``error``: the return's ``error`` value (``access_denied``, ``email_in_use``,
      ``state_mismatch``, …) or ``no_code``. No call was made.
    - ``merge``: set with ``error == "merge_required"`` when the return carried a
      ticket: the provider, ticket, masked e-mail and the ``code_verifier`` that
      was passed in (``SocialMergeRequired``). Ask for the password and call
      ``merge_social_sign_in``. No call was made.
    """

    provider: str | None
    token: Any = None
    link_code: str | None = None
    error: str | None = None
    merge: SocialMergeRequired | None = None

    @property
    def signed_in(self) -> bool:
        """True when the exchange gave a token."""
        return self.token is not None

    @property
    def merge_required(self) -> bool:
        """True when the sign-in stopped at the merge step (``merge`` is set)."""
        return self.merge is not None


def parse_social_sign_in_return(return_url_or_query: str | None) -> SocialSignInReturn:
    """Reads a return URL, or only its query (with or without ``?``). Never raises.

    Unknown parameters are ignored; an empty value counts as missing; the
    fragment is ignored.
    """
    text = (return_url_or_query or "").split("#", 1)[0]
    # A URL (scheme:// or a path) has its query after the first "?"; a leading
    # "?" starts a bare query; anything else is the query itself (it may hold
    # "://" in a value such as next=https://…).
    if text.startswith("?"):
        text = text[1:]
    elif text.startswith("/") or _URL_START.match(text):
        text = text.split("?", 1)[1] if "?" in text else ""
    values: dict[str, str] = {}
    for key, value in parse_qsl(text, keep_blank_values=False):
        values.setdefault(key, value)
    return SocialSignInReturn(
        code=values.get("code"),
        provider=values.get("provider"),
        is_link=values.get("intent") == "link",
        error=values.get("error"),
        ticket=values.get("ticket"),
        email=values.get("email"),
    )


def merge_required_of_return(
    back: SocialSignInReturn, provider: str | None, code_verifier: str | None
) -> SocialMergeRequired | None:
    """The merge step of a parsed return, or ``None`` when it is not one.

    ``error=merge_required`` with a ticket and a provider (the return's, else
    ``provider``). Without a ticket it stays a plain error: an older gateway
    never sends ``merge_required``, and a return without a ticket cannot be
    merged.
    """
    name = back.provider or provider
    if back.error != "merge_required" or not back.ticket or not name:
        return None
    return SocialMergeRequired(
        provider=name, ticket=back.ticket, email=back.email, code_verifier=code_verifier
    )


def _context_value(context: dict[str, Any], key: str) -> str | None:
    """A text value of an error context, by its PascalCase or camelCase key."""
    for name in (key, key[0].lower() + key[1:]):
        value = context.get(name)
        if isinstance(value, str) and value:
            return value
    return None


def read_social_merge_required(err: object) -> SocialMergeRequired | None:
    """The ``merge_required`` answer inside a failed social sign-in, or ``None``.

    ``sign_in_with_id_token`` and ``exchange_social_sign_in_code`` raise a
    ``NorbixError`` (HTTP 409, :data:`SOCIAL_MERGE_REQUIRED_ERROR_CODE`) when
    the e-mail belongs to a password account that never verified it. This
    reads its ``context`` (``Ticket``, ``Provider``, ``Email``, ``NextStep``)
    into a :class:`SocialMergeRequired`; anything else — another error, a
    non-Norbix exception, ``None`` — gives ``None``.
    """
    if not isinstance(err, NorbixError):
        return None
    item = next(
        (i for i in err.errors if i.error_code == SOCIAL_MERGE_REQUIRED_ERROR_CODE), None
    )
    if item is None and err.code != SOCIAL_MERGE_REQUIRED_ERROR_CODE:
        return None
    context: dict[str, Any] = (item.context if item is not None else None) or err.context or {}
    ticket = _context_value(context, "Ticket")
    provider = _context_value(context, "Provider")
    if not ticket or not provider:
        return None
    message = (item.message if item is not None else "") or err.message
    return SocialMergeRequired(
        provider=provider,
        ticket=ticket,
        email=_context_value(context, "Email"),
        message=message or None,
        next_step=_context_value(context, "NextStep"),
    )

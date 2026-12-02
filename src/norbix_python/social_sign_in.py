"""Social sign-in for a server: the start (``begin_social_sign_in``) and the return page
(``complete_social_sign_in``) of ``client.api.membership``, and what they hand back.

The gateway sends the browser to the return page with ``?code=…&provider=…``
(``&intent=link`` for a link identity), or with ``?error=…``. The code lasts 2
minutes and works once.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, NamedTuple
from urllib.parse import parse_qsl, urlsplit


class SocialSignInStart(NamedTuple):
    """Where to send the browser, and the PKCE verifier to keep.

    ``url``: the start URL on the project's own API host, with ``codeChallenge``.
    ``code_verifier``: keep it server-side (the user's session); never put it in a URL.
    """

    url: str
    code_verifier: str


class SocialSignInReturn(NamedTuple):
    """What the gateway put on a return URL (``parse_social_sign_in_return``)."""

    code: str | None
    provider: str | None
    is_link: bool
    error: str | None


@dataclass(frozen=True)
class SocialSignInResult:
    """The outcome of ``complete_social_sign_in``: one of ``token``, ``link_code``, ``error``.

    - ``token``: the exchange answer (``bearerToken``, ``userId``, ``displayName``,
      ``expiresAt``, ``meta.credentialVersion``) — signed in.
    - ``link_code``: the one-time code of a link return (``intent=link``); finish
      it as the signed-in user with ``link_identity``. No call was made.
    - ``error``: the return's ``error`` value (``access_denied``, ``email_in_use``,
      ``state_mismatch``, …) or ``no_code``. No call was made.
    """

    provider: str | None
    token: Any = None
    link_code: str | None = None
    error: str | None = None

    @property
    def signed_in(self) -> bool:
        """True when the exchange gave a token."""
        return self.token is not None


def parse_social_sign_in_return(return_url_or_query: str | None) -> SocialSignInReturn:
    """Reads a return URL, or only its query (with or without ``?``). Never raises.

    Unknown parameters are ignored; an empty value counts as missing; the
    fragment is ignored.
    """
    text = (return_url_or_query or "").split("#", 1)[0]
    if "?" in text:
        text = text.split("?", 1)[1]
    elif "://" in text:
        text = urlsplit(text).query
    values: dict[str, str] = {}
    for key, value in parse_qsl(text, keep_blank_values=False):
        values.setdefault(key, value)
    return SocialSignInReturn(
        code=values.get("code"),
        provider=values.get("provider"),
        is_link=values.get("intent") == "link",
        error=values.get("error"),
    )

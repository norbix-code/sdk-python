from __future__ import annotations

from typing import Any

from ..pkce import create_pkce_pair
from ..social_sign_in import (
    SocialSignInResult,
    SocialSignInStart,
    merge_required_of_return,
    parse_social_sign_in_return,
)
from ..transport import AsyncTransport, Transport


class MembershipModule:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def block_user(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PATCH /{version}/membership/auth/block"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/block",
            method="PATCH",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def save_system_user_with_permissions(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/register/service"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/register/service",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def save_guest_user(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/register/guest"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/register/guest",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def save_user_name_user(self, *, marketing_opt_in: bool | None = None, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/register/user-name

        ``marketing_opt_in``: the person agreed to news and offers. Leave it out and the person starts with marketing off.
        """
        if marketing_opt_in is not None:
            request["marketingOptIn"] = marketing_opt_in
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/register/user-name",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def save_email_user(self, *, marketing_opt_in: bool | None = None, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/register/email

        ``marketing_opt_in``: the person agreed to news and offers. Leave it out and the person starts with marketing off.
        """
        if marketing_opt_in is not None:
            request["marketingOptIn"] = marketing_opt_in
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/register/email",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def save_phone_user(self, *, marketing_opt_in: bool | None = None, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/register/phone

        ``marketing_opt_in``: the person agreed to news and offers. Leave it out and the person starts with marketing off.
        """
        if marketing_opt_in is not None:
            request["marketingOptIn"] = marketing_opt_in
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/register/phone",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def save_phone_user_name_with_permissions(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/register/phone-with-permissions"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/register/phone-with-permissions",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def save_email_user_name_with_permissions(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/register/email-with-permissions"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/register/email-with-permissions",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def save_user_name_with_permissions(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/register/user-name-with-permissions"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/register/user-name-with-permissions",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def delete_user(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/membership/auth"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth",
            method="DELETE",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_user(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/auth/{id}"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_users(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/auth"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_user_preferences(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/auth/{id}/preferences"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/{id}/preferences",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def invite_user(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/invite"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/invite",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def assign_role_permissions(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/membership/auth/assign-roles"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/assign-roles",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def unblock_user(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PATCH /{version}/membership/auth/unblock"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/unblock",
            method="PATCH",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def update_user(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/membership/auth"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def update_user_preferences(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/membership/auth/{id}/preferences"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/{id}/preferences",
            method="PUT",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def confirm_email_verification(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/email/confirm-verification"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/email/confirm-verification",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def start_email_verification(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/email/start-verification"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/email/start-verification",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def has_passkey(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/has-passkey"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/has-passkey",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def passkey_logout(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/logout"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/logout",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def passkey_authentication_options(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/passkey/authentication-options"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/passkey/authentication-options",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def passkey_registration_options(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/passkey/registration-options"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/passkey/registration-options",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def verify_passkey_authentication(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/passkey/verify-authentication"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/passkey/verify-authentication",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def verify_passkey_registration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/passkey/verify-registration"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/passkey/verify-registration",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def list_passkeys(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/userauth/passkeys"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/passkeys",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def rename_passkey(self, credential_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/passkeys/{CredentialId}/rename"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/passkeys/{CredentialId}/rename",
            method="POST",
            path_params={"CredentialId": credential_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def revoke_passkey(self, credential_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/passkeys/{CredentialId}/revoke"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/passkeys/{CredentialId}/revoke",
            method="POST",
            path_params={"CredentialId": credential_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def consume_magic_link(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/recovery/magic-link/consume"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/recovery/magic-link/consume",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def request_magic_link(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/recovery/magic-link/request"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/recovery/magic-link/request",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def use_recovery_code(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/recovery/use-code"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/recovery/use-code",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def refresh_passkey_token(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/token/refresh"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/token/refresh",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def start_link_identity(self, user_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/{UserId}/link-identity/start

        Starts linking a social provider to the signed-in user (yourself only):
        ``provider`` and optional ``returnUrl`` (not sent: the environment's
        Admin Portal ``/oauth/callback``) and ``codeChallenge``. Answers
        ``authorizeUrl``; send the browser there.
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/{UserId}/link-identity/start",
            method="POST",
            path_params={"UserId": user_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def link_identity(self, user_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/{UserId}/link-identity

        Finishes a link as the same signed-in user who started it: ``code``, the
        one-time link code from the return page (``intent=link``).
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/{UserId}/link-identity",
            method="POST",
            path_params={"UserId": user_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def exchange_social_sign_in_code(self, provider: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/social/{Provider}/exchange

        Trades the one-time ``code`` from the social sign-in return page (2
        minutes, once) for the project JWT: ``bearerToken``, ``userId``,
        ``displayName``, ``expiresAt``, ``meta.credentialVersion``. Sends no
        credentials: the gateway judges any token it gets, even here, and
        refuses an old one.
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/social/{Provider}/exchange",
            method="POST",
            path_params={"Provider": provider},
            request=request,
            scope="unauthenticated",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def sign_in_with_id_token(
        self,
        provider: str,
        *,
        id_token: str | None = None,
        access_token: str | None = None,
        raw_nonce: str | None = None,
        given_name: str | None = None,
        family_name: str | None = None,
        timeout: float | None = None,
    ) -> Any:
        """POST /{version}/membership/auth/social/{Provider}/id-token

        Native sign-in: the project's own phone app signed in with the
        provider's SDK (Sign in with Apple, Google Sign-In / Credential Manager,
        Facebook Limited Login, Microsoft, Okta) and handed the token to this
        server. Norbix checks the token's signature, issuer, audience (the app),
        expiry and nonce, uses it once, and answers the same as
        ``exchange_social_sign_in_code``: ``bearerToken``, ``userId``,
        ``displayName``, ``expiresAt``, ``meta.credentialVersion``. Sends no
        credentials.

        ``provider``: google, apple, microsoft, facebook or okta (GitHub and X
        have no ID token: use the browser sign-in). ``id_token``: the
        provider's ID token; for Facebook on Android ``access_token`` instead.
        ``raw_nonce``: the random nonce the app made (``create_nonce()``),
        required when the token carries one. ``given_name`` /
        ``family_name``: Apple only, from the user's first sign-in. Errors:
        CM-ERRORS-MEMBERSHIP-063 (token refused, ``meta.Reason``), -049
        (provider not offered), -054 (refused: ``email_in_use``,
        ``invite_only``, …).
        """
        if not id_token and not access_token:
            raise ValueError("sign_in_with_id_token needs an id_token (or, for Facebook on Android, an access_token).")
        request: dict[str, Any] = {}
        for key, value in (
            ("idToken", id_token),
            ("accessToken", access_token),
            ("rawNonce", raw_nonce),
            ("givenName", given_name),
            ("familyName", family_name),
        ):
            if value is not None:
                request[key] = value
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/social/{Provider}/id-token",
            method="POST",
            path_params={"Provider": provider},
            request=request,
            scope="unauthenticated",
            timeout=timeout,
        )

    def merge_social_sign_in(
        self,
        provider: str,
        *,
        ticket: str,
        password: str,
        code_verifier: str | None = None,
        mode: str | None = None,
        timeout: float | None = None,
    ) -> Any:
        """POST /{version}/membership/auth/social/{Provider}/merge

        The merge step of a social sign-in. A sign-in whose e-mail belongs to a
        password account of this project that never verified it stops with
        ``merge_required`` and a short-lived ``ticket`` (``result.merge`` from
        ``complete_social_sign_in``; ``read_social_merge_required(err)`` on a
        failed ``sign_in_with_id_token`` / exchange). Ask the person for that
        account's ``password`` once and call this: the e-mail is verified, the
        provider is linked, and the answer is the same as the exchange's —
        ``bearerToken``, ``userId``, ``displayName``, ``expiresAt``,
        ``meta.credentialVersion``. Sends no credentials.

        ``provider``: google, apple, facebook or github. ``code_verifier``: the
        PKCE verifier of a web start (required when the start had a challenge;
        ``merge.code_verifier`` keeps it); leave it out for a native id-token
        sign-in. ``mode``: ``token`` (default), ``session`` or
        ``browserSession``, as on the exchange. Errors (``context.Reason`` and
        ``context.NextStep`` on all): 401 CM-ERRORS-MEMBERSHIP-069
        ``wrong_password`` with ``context.AttemptsLeft`` ("4" … "0"; 5 tries per
        ticket, each also counts toward the account's lockout); 400 -070
        ``ticket_invalid`` (unknown, used up, expired, another provider, or a
        wrong / missing verifier — the ticket is spent: start the sign-in
        again); 400 -054 ``account_locked`` / ``user_blocked``; 400 -065 bad
        mode. An older gateway has no merge route (404) and still answers
        ``email_in_use``.
        """
        request: dict[str, Any] = {"ticket": ticket, "password": password}
        if code_verifier is not None:
            request["codeVerifier"] = code_verifier
        if mode is not None:
            request["mode"] = mode
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/social/{Provider}/merge",
            method="POST",
            path_params={"Provider": provider},
            request=request,
            scope="unauthenticated",
            timeout=timeout,
        )

    def social_sign_in_url(
        self, provider: str, *, return_url: str | None = None, code_challenge: str | None = None
    ) -> str:
        """The URL that starts a project social sign-in (not a call: the gateway answers a redirect).

        ``GET {api}/{version}/membership/auth/social/{provider}?projectId=…[&env=…][&returnUrl=…][&codeChallenge=…]``.
        Send the browser there (on a phone, the system browser). A navigation
        carries no headers, so the project id and a non-PROD env travel in the
        query. ``provider``: google, apple, microsoft, github, facebook, x or
        okta. ``return_url``: the app page to come back to — absolute https
        (http only on localhost) with its origin in the project's allowed
        origins, or exactly one of the project's app return addresses (e.g.
        ``myapp://auth/callback``). Not sent: the environment's Admin Portal
        ``/oauth/callback`` (CM-ERRORS-MEMBERSHIP-052 when there is no
        portal). The page gets
        ``?code=…&provider=…`` (or ``?error=…``); trade the code with
        ``exchange_social_sign_in_code`` within 2 minutes. ``code_challenge``:
        PKCE S256 from ``create_pkce_pair()``; the exchange then needs
        ``codeVerifier``.
        """
        return self._transport.navigation_url(
            target="api",
            path="/{version}/membership/auth/social/{provider}",
            path_params={"provider": provider},
            query=[("returnUrl", return_url), ("codeChallenge", code_challenge)],
        )

    def begin_social_sign_in(self, provider: str, *, return_url: str | None = None) -> SocialSignInStart:
        """Starts a social sign-in with PKCE in one step (not a call).

        A fresh verifier and the start URL (``social_sign_in_url``) carrying its
        challenge. Send the browser to ``url``; keep ``code_verifier`` where the
        return comes back to (a web server: the user's session; never a URL)
        and pass it to ``complete_social_sign_in``. ``return_url``: the return
        page, absolute https (http only on localhost) on an allowed origin, or
        one of the project's app return addresses; not sent: the environment's
        Admin Portal ``/oauth/callback``.
        """
        pair = create_pkce_pair()
        url = self.social_sign_in_url(provider, return_url=return_url, code_challenge=pair.code_challenge)
        return SocialSignInStart(url, pair.code_verifier)

    def complete_social_sign_in(
        self,
        return_url_or_query: str,
        code_verifier: str | None,
        *,
        provider: str | None = None,
        timeout: float | None = None,
    ) -> SocialSignInResult:
        """Finishes a social sign-in on the return page.

        Reads ``code``, ``provider``, ``intent`` and ``error`` from the return
        URL (or only its query), then: ``error=…`` → ``result.error``, no call;
        ``intent=link`` → ``result.link_code``, no call (finish it with
        ``link_identity``); a code → one ``exchange_social_sign_in_code`` (no
        credentials) → ``result.token``; no code and no error →
        ``result.error == "no_code"``. ``code_verifier``: from
        ``begin_social_sign_in``; ``None`` when the start had no challenge.
        ``provider`` is used only when the return names none. A refused
        exchange raises ``NorbixError`` (CM-ERRORS-MEMBERSHIP-051: code used,
        expired or unknown; -058: the verifier does not match).

        The merge step: ``error=merge_required`` with a ``ticket`` →
        ``result.error == "merge_required"`` and ``result.merge`` (provider,
        ticket, masked e-mail and this ``code_verifier``, handed back so it is
        not lost); ask for the password and call ``merge_social_sign_in``. No
        call was made.
        """
        back = parse_social_sign_in_return(return_url_or_query)
        name = back.provider or provider or None
        if back.error is not None:
            merge = merge_required_of_return(back, provider, code_verifier)
            return SocialSignInResult(provider=name, error=back.error, merge=merge)
        if back.code is None:
            return SocialSignInResult(provider=name, error="no_code")
        if back.is_link:
            return SocialSignInResult(provider=name, link_code=back.code)
        if name is None:
            raise ValueError("The return has no provider; pass the provider the sign-in started with.")
        request: dict[str, Any] = {"code": back.code}
        if code_verifier:
            request["codeVerifier"] = code_verifier
        token = self.exchange_social_sign_in_code(name, timeout=timeout, **request)
        return SocialSignInResult(provider=name, token=token)

    def change_password(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/password/change"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/password/change",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def request_password_reset(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/password/reset/request"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/password/reset/request",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def confirm_password_reset(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/password/reset/confirm"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/password/reset/confirm",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def verify_email_address(self, token: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/email-verification/confirm

        Confirm a password user's e-mail address with the token from the
        verification link (Norbix adds ``#token=…`` to the project's callback
        URL). Public: no token is demanded. Answers ``{"authId", "verifiedAtUtc"}``.
        A link that is invalid, expired, used or replaced is refused with
        ``CM-ERRORS-MEMBERSHIP-USERS-051``. Pass ``databaseIntegrationId=`` to
        pick a database integration.
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/email-verification/confirm",
            method="POST",
            path_params={},
            request={"token": token, **request},
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def resend_email_address_verification(self, email: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/email-verification/resend

        Send the e-mail verification link again. Public: no token is demanded.
        Always answers OK, whether or not the address belongs to a user. Pass
        ``databaseIntegrationId=`` to pick a database integration.
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/email-verification/resend",
            method="POST",
            path_params={},
            request={"email": email, **request},
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def map_auth_to_user(self, user_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{userId}/map-auth"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/users/{userId}/map-auth",
            method="POST",
            path_params={"userId": user_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def set_contact_roles(self, user_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/membership/users/{userId}/roles"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/users/{userId}/roles",
            method="PUT",
            path_params={"userId": user_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def grant_contact_consent(self, contact_id: str, channel: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{contactId}/marketing-state/{channel}/consent"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}/marketing-state/{channel}/consent",
            method="POST",
            path_params={"contactId": contact_id, "channel": channel},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def unsubscribe_contact(self, contact_id: str, channel: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{contactId}/marketing-state/{channel}/unsubscribe"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}/marketing-state/{channel}/unsubscribe",
            method="POST",
            path_params={"contactId": contact_id, "channel": channel},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def set_contact_tag_subscription(
        self,
        contact_id: str,
        comm_channel: str,
        channel: str,
        tag: str,
        *,
        timeout: float | None = None,
        bearer_token: str | None = None,
        **request: Any,
    ) -> Any:
        """PUT /{version}/membership/users/{contactId}/marketing-state/{commChannel}/{channel}/tags/{tag}"""
        return self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}/marketing-state/{commChannel}/{channel}/tags/{tag}",
            method="PUT",
            path_params={
                "contactId": contact_id,
                "commChannel": comm_channel,
                "channel": channel,
                "tag": tag,
            },
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_all_contacts(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/users

        Lists the contacts (users) page by page: ``startingAfter``, ``pageSize``, ``search``, ``email``, ``userName``, ``statuses``, ``types``, ``roleNames``, ``tags``, ``ids`` go on the query. ``ids``: exact contact ids (``ct_…``) or login ids (``usr_…``), at most 200, one query entry each — names for the ids a screen shows in one call. Served by the API host too, for project API keys.
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/users",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def create_contact(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users

        Creates a contact: ``primaryEmail`` or ``primaryPhone``, ``displayName``, ``firstName``, ``lastName``, ``tags``. Served by the API host too, for project API keys.
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/users",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def merge_contacts(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/merge

        Merges contacts into one: ``survivorId`` keeps, ``mergedIds`` go. Served by the API host too, for project API keys.
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/users/merge",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def repair_contact_roles(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/repair-roles

        Repairs the roles of every contact; ``dryRun=True`` reports without writing. Served by the API host too, for project API keys.
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/users/repair-roles",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_contact(self, contact_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/users/{contactId}

        Reads one contact. Served by the API host too, for project API keys.
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}",
            method="GET",
            path_params={"contactId": contact_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def update_contact(self, contact_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PATCH /{version}/membership/users/{contactId}

        Changes the profile fields of a contact (``displayName``, ``firstName``, ``company``, ``language`` …). Served by the API host too, for project API keys.
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}",
            method="PATCH",
            path_params={"contactId": contact_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def delete_contact(self, contact_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/membership/users/{contactId}

        Deletes a contact. Served by the API host too, for project API keys.
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}",
            method="DELETE",
            path_params={"contactId": contact_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def add_contact_identity(self, contact_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{contactId}/identities

        Links a sign-in identity (``authId``) to the contact. Served by the API host too, for project API keys.
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}/identities",
            method="POST",
            path_params={"contactId": contact_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def remove_contact_identity(self, contact_id: str, auth_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/membership/users/{contactId}/identities/{authId}

        Removes a sign-in identity from the contact. Served by the API host too, for project API keys.
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}/identities/{authId}",
            method="DELETE",
            path_params={"contactId": contact_id, "authId": auth_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def promote_contact_identity(self, contact_id: str, auth_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{contactId}/identities/{authId}/promote

        Makes the identity the primary one of the contact. Served by the API host too, for project API keys.
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}/identities/{authId}/promote",
            method="POST",
            path_params={"contactId": contact_id, "authId": auth_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def clear_contact_bounce(self, contact_id: str, channel: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{contactId}/marketing-state/{channel}/clear-bounce

        Clears the bounce flag of the contact on a channel (``Email``, ``Sms``, ``Push``). Served by the API host too, for project API keys.
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}/marketing-state/{channel}/clear-bounce",
            method="POST",
            path_params={"contactId": contact_id, "channel": channel},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_user_ai_plan(self, user_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/users/{userId}/ai-plan

        The AI plan the user has now and where it comes from: a role of the
        user or the project's default plan. Plans are given by role in the
        project's AI plans; there is no per-user plan to set. Served by the API host too, for project API keys.
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/users/{userId}/ai-plan",
            method="GET",
            path_params={"userId": user_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def finish_invitation(self, *, marketing_opt_in: bool | None = None, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/invitation/finish

        Finishes an invitation: ``token`` from the invitation email, ``password``, names. Sign-in is optional.

        ``marketing_opt_in``: the person agreed to news and offers. Leave it out and the person starts with marketing off.
        """
        if marketing_opt_in is not None:
            request["marketingOptIn"] = marketing_opt_in
        return self._transport.send(
            target="api",
            path="/{version}/membership/auth/invitation/finish",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def send_test_password_reset(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/password/reset/test

        Sends a test password reset email to ``email``.
        """
        return self._transport.send(
            target="api",
            path="/{version}/membership/userauth/password/reset/test",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )


class AsyncMembershipModule:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def block_user(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PATCH /{version}/membership/auth/block"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/block",
            method="PATCH",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def save_system_user_with_permissions(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/register/service"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/register/service",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def save_guest_user(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/register/guest"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/register/guest",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def save_user_name_user(self, *, marketing_opt_in: bool | None = None, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/register/user-name

        ``marketing_opt_in``: the person agreed to news and offers. Leave it out and the person starts with marketing off.
        """
        if marketing_opt_in is not None:
            request["marketingOptIn"] = marketing_opt_in
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/register/user-name",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def save_email_user(self, *, marketing_opt_in: bool | None = None, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/register/email

        ``marketing_opt_in``: the person agreed to news and offers. Leave it out and the person starts with marketing off.
        """
        if marketing_opt_in is not None:
            request["marketingOptIn"] = marketing_opt_in
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/register/email",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def save_phone_user(self, *, marketing_opt_in: bool | None = None, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/register/phone

        ``marketing_opt_in``: the person agreed to news and offers. Leave it out and the person starts with marketing off.
        """
        if marketing_opt_in is not None:
            request["marketingOptIn"] = marketing_opt_in
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/register/phone",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def save_phone_user_name_with_permissions(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/register/phone-with-permissions"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/register/phone-with-permissions",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def save_email_user_name_with_permissions(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/register/email-with-permissions"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/register/email-with-permissions",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def save_user_name_with_permissions(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/register/user-name-with-permissions"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/register/user-name-with-permissions",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def delete_user(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/membership/auth"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth",
            method="DELETE",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_user(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/auth/{id}"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_users(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/auth"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_user_preferences(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/auth/{id}/preferences"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/{id}/preferences",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def invite_user(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/invite"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/invite",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def assign_role_permissions(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/membership/auth/assign-roles"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/assign-roles",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def unblock_user(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PATCH /{version}/membership/auth/unblock"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/unblock",
            method="PATCH",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def update_user(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/membership/auth"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def update_user_preferences(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/membership/auth/{id}/preferences"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/{id}/preferences",
            method="PUT",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def confirm_email_verification(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/email/confirm-verification"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/email/confirm-verification",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def start_email_verification(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/email/start-verification"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/email/start-verification",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def has_passkey(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/has-passkey"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/has-passkey",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def passkey_logout(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/logout"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/logout",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def passkey_authentication_options(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/passkey/authentication-options"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/passkey/authentication-options",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def passkey_registration_options(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/passkey/registration-options"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/passkey/registration-options",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def verify_passkey_authentication(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/passkey/verify-authentication"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/passkey/verify-authentication",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def verify_passkey_registration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/passkey/verify-registration"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/passkey/verify-registration",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def list_passkeys(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/userauth/passkeys"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/passkeys",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def rename_passkey(self, credential_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/passkeys/{CredentialId}/rename"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/passkeys/{CredentialId}/rename",
            method="POST",
            path_params={"CredentialId": credential_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def revoke_passkey(self, credential_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/passkeys/{CredentialId}/revoke"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/passkeys/{CredentialId}/revoke",
            method="POST",
            path_params={"CredentialId": credential_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def consume_magic_link(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/recovery/magic-link/consume"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/recovery/magic-link/consume",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def request_magic_link(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/recovery/magic-link/request"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/recovery/magic-link/request",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def use_recovery_code(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/recovery/use-code"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/recovery/use-code",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def refresh_passkey_token(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/token/refresh"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/token/refresh",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def start_link_identity(self, user_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/{UserId}/link-identity/start

        Starts linking a social provider to the signed-in user (yourself only):
        ``provider`` and optional ``returnUrl`` (not sent: the environment's
        Admin Portal ``/oauth/callback``) and ``codeChallenge``. Answers
        ``authorizeUrl``; send the browser there.
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/{UserId}/link-identity/start",
            method="POST",
            path_params={"UserId": user_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def link_identity(self, user_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/{UserId}/link-identity

        Finishes a link as the same signed-in user who started it: ``code``, the
        one-time link code from the return page (``intent=link``).
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/{UserId}/link-identity",
            method="POST",
            path_params={"UserId": user_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def exchange_social_sign_in_code(self, provider: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/social/{Provider}/exchange

        Trades the one-time ``code`` from the social sign-in return page (2
        minutes, once) for the project JWT: ``bearerToken``, ``userId``,
        ``displayName``, ``expiresAt``, ``meta.credentialVersion``. Sends no
        credentials: the gateway judges any token it gets, even here, and
        refuses an old one.
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/social/{Provider}/exchange",
            method="POST",
            path_params={"Provider": provider},
            request=request,
            scope="unauthenticated",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def sign_in_with_id_token(
        self,
        provider: str,
        *,
        id_token: str | None = None,
        access_token: str | None = None,
        raw_nonce: str | None = None,
        given_name: str | None = None,
        family_name: str | None = None,
        timeout: float | None = None,
    ) -> Any:
        """POST /{version}/membership/auth/social/{Provider}/id-token

        Native sign-in: the project's own phone app signed in with the
        provider's SDK (Sign in with Apple, Google Sign-In / Credential Manager,
        Facebook Limited Login, Microsoft, Okta) and handed the token to this
        server. Norbix checks the token's signature, issuer, audience (the app),
        expiry and nonce, uses it once, and answers the same as
        ``exchange_social_sign_in_code``: ``bearerToken``, ``userId``,
        ``displayName``, ``expiresAt``, ``meta.credentialVersion``. Sends no
        credentials.

        ``provider``: google, apple, microsoft, facebook or okta (GitHub and X
        have no ID token: use the browser sign-in). ``id_token``: the
        provider's ID token; for Facebook on Android ``access_token`` instead.
        ``raw_nonce``: the random nonce the app made (``create_nonce()``),
        required when the token carries one. ``given_name`` /
        ``family_name``: Apple only, from the user's first sign-in. Errors:
        CM-ERRORS-MEMBERSHIP-063 (token refused, ``meta.Reason``), -049
        (provider not offered), -054 (refused: ``email_in_use``,
        ``invite_only``, …).
        """
        if not id_token and not access_token:
            raise ValueError("sign_in_with_id_token needs an id_token (or, for Facebook on Android, an access_token).")
        request: dict[str, Any] = {}
        for key, value in (
            ("idToken", id_token),
            ("accessToken", access_token),
            ("rawNonce", raw_nonce),
            ("givenName", given_name),
            ("familyName", family_name),
        ):
            if value is not None:
                request[key] = value
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/social/{Provider}/id-token",
            method="POST",
            path_params={"Provider": provider},
            request=request,
            scope="unauthenticated",
            timeout=timeout,
        )

    async def merge_social_sign_in(
        self,
        provider: str,
        *,
        ticket: str,
        password: str,
        code_verifier: str | None = None,
        mode: str | None = None,
        timeout: float | None = None,
    ) -> Any:
        """POST /{version}/membership/auth/social/{Provider}/merge

        The merge step of a social sign-in. A sign-in whose e-mail belongs to a
        password account of this project that never verified it stops with
        ``merge_required`` and a short-lived ``ticket`` (``result.merge`` from
        ``complete_social_sign_in``; ``read_social_merge_required(err)`` on a
        failed ``sign_in_with_id_token`` / exchange). Ask the person for that
        account's ``password`` once and call this: the e-mail is verified, the
        provider is linked, and the answer is the same as the exchange's —
        ``bearerToken``, ``userId``, ``displayName``, ``expiresAt``,
        ``meta.credentialVersion``. Sends no credentials.

        ``provider``: google, apple, facebook or github. ``code_verifier``: the
        PKCE verifier of a web start (required when the start had a challenge;
        ``merge.code_verifier`` keeps it); leave it out for a native id-token
        sign-in. ``mode``: ``token`` (default), ``session`` or
        ``browserSession``, as on the exchange. Errors (``context.Reason`` and
        ``context.NextStep`` on all): 401 CM-ERRORS-MEMBERSHIP-069
        ``wrong_password`` with ``context.AttemptsLeft`` ("4" … "0"; 5 tries per
        ticket, each also counts toward the account's lockout); 400 -070
        ``ticket_invalid`` (unknown, used up, expired, another provider, or a
        wrong / missing verifier — the ticket is spent: start the sign-in
        again); 400 -054 ``account_locked`` / ``user_blocked``; 400 -065 bad
        mode. An older gateway has no merge route (404) and still answers
        ``email_in_use``.
        """
        request: dict[str, Any] = {"ticket": ticket, "password": password}
        if code_verifier is not None:
            request["codeVerifier"] = code_verifier
        if mode is not None:
            request["mode"] = mode
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/social/{Provider}/merge",
            method="POST",
            path_params={"Provider": provider},
            request=request,
            scope="unauthenticated",
            timeout=timeout,
        )

    def social_sign_in_url(
        self, provider: str, *, return_url: str | None = None, code_challenge: str | None = None
    ) -> str:
        """The URL that starts a project social sign-in (not a call: the gateway answers a redirect).

        ``GET {api}/{version}/membership/auth/social/{provider}?projectId=…[&env=…][&returnUrl=…][&codeChallenge=…]``.
        Send the browser there (on a phone, the system browser). A navigation
        carries no headers, so the project id and a non-PROD env travel in the
        query. ``provider``: google, apple, microsoft, github, facebook, x or
        okta. ``return_url``: the app page to come back to — absolute https
        (http only on localhost) with its origin in the project's allowed
        origins, or exactly one of the project's app return addresses (e.g.
        ``myapp://auth/callback``). Not sent: the environment's Admin Portal
        ``/oauth/callback`` (CM-ERRORS-MEMBERSHIP-052 when there is no
        portal). The page gets
        ``?code=…&provider=…`` (or ``?error=…``); trade the code with
        ``exchange_social_sign_in_code`` within 2 minutes. ``code_challenge``:
        PKCE S256 from ``create_pkce_pair()``; the exchange then needs
        ``codeVerifier``.
        """
        return self._transport.navigation_url(
            target="api",
            path="/{version}/membership/auth/social/{provider}",
            path_params={"provider": provider},
            query=[("returnUrl", return_url), ("codeChallenge", code_challenge)],
        )

    def begin_social_sign_in(self, provider: str, *, return_url: str | None = None) -> SocialSignInStart:
        """Starts a social sign-in with PKCE in one step (not a call).

        A fresh verifier and the start URL (``social_sign_in_url``) carrying its
        challenge. Send the browser to ``url``; keep ``code_verifier`` where the
        return comes back to (a web server: the user's session; never a URL)
        and pass it to ``complete_social_sign_in``. ``return_url``: the return
        page, absolute https (http only on localhost) on an allowed origin, or
        one of the project's app return addresses; not sent: the environment's
        Admin Portal ``/oauth/callback``.
        """
        pair = create_pkce_pair()
        url = self.social_sign_in_url(provider, return_url=return_url, code_challenge=pair.code_challenge)
        return SocialSignInStart(url, pair.code_verifier)

    async def complete_social_sign_in(
        self,
        return_url_or_query: str,
        code_verifier: str | None,
        *,
        provider: str | None = None,
        timeout: float | None = None,
    ) -> SocialSignInResult:
        """Finishes a social sign-in on the return page.

        Reads ``code``, ``provider``, ``intent`` and ``error`` from the return
        URL (or only its query), then: ``error=…`` → ``result.error``, no call;
        ``intent=link`` → ``result.link_code``, no call (finish it with
        ``link_identity``); a code → one ``exchange_social_sign_in_code`` (no
        credentials) → ``result.token``; no code and no error →
        ``result.error == "no_code"``. ``code_verifier``: from
        ``begin_social_sign_in``; ``None`` when the start had no challenge.
        ``provider`` is used only when the return names none. A refused
        exchange raises ``NorbixError`` (CM-ERRORS-MEMBERSHIP-051: code used,
        expired or unknown; -058: the verifier does not match).

        The merge step: ``error=merge_required`` with a ``ticket`` →
        ``result.error == "merge_required"`` and ``result.merge`` (provider,
        ticket, masked e-mail and this ``code_verifier``, handed back so it is
        not lost); ask for the password and call ``merge_social_sign_in``. No
        call was made.
        """
        back = parse_social_sign_in_return(return_url_or_query)
        name = back.provider or provider or None
        if back.error is not None:
            merge = merge_required_of_return(back, provider, code_verifier)
            return SocialSignInResult(provider=name, error=back.error, merge=merge)
        if back.code is None:
            return SocialSignInResult(provider=name, error="no_code")
        if back.is_link:
            return SocialSignInResult(provider=name, link_code=back.code)
        if name is None:
            raise ValueError("The return has no provider; pass the provider the sign-in started with.")
        request: dict[str, Any] = {"code": back.code}
        if code_verifier:
            request["codeVerifier"] = code_verifier
        token = await self.exchange_social_sign_in_code(name, timeout=timeout, **request)
        return SocialSignInResult(provider=name, token=token)

    async def change_password(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/password/change"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/password/change",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def request_password_reset(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/password/reset/request"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/password/reset/request",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def confirm_password_reset(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/password/reset/confirm"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/password/reset/confirm",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def verify_email_address(self, token: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/email-verification/confirm

        Confirm a password user's e-mail address with the token from the
        verification link (Norbix adds ``#token=…`` to the project's callback
        URL). Public: no token is demanded. Answers ``{"authId", "verifiedAtUtc"}``.
        A link that is invalid, expired, used or replaced is refused with
        ``CM-ERRORS-MEMBERSHIP-USERS-051``. Pass ``databaseIntegrationId=`` to
        pick a database integration.
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/email-verification/confirm",
            method="POST",
            path_params={},
            request={"token": token, **request},
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def resend_email_address_verification(self, email: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/email-verification/resend

        Send the e-mail verification link again. Public: no token is demanded.
        Always answers OK, whether or not the address belongs to a user. Pass
        ``databaseIntegrationId=`` to pick a database integration.
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/email-verification/resend",
            method="POST",
            path_params={},
            request={"email": email, **request},
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def map_auth_to_user(self, user_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{userId}/map-auth"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/users/{userId}/map-auth",
            method="POST",
            path_params={"userId": user_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def set_contact_roles(self, user_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/membership/users/{userId}/roles"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/users/{userId}/roles",
            method="PUT",
            path_params={"userId": user_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def grant_contact_consent(self, contact_id: str, channel: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{contactId}/marketing-state/{channel}/consent"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}/marketing-state/{channel}/consent",
            method="POST",
            path_params={"contactId": contact_id, "channel": channel},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def unsubscribe_contact(self, contact_id: str, channel: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{contactId}/marketing-state/{channel}/unsubscribe"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}/marketing-state/{channel}/unsubscribe",
            method="POST",
            path_params={"contactId": contact_id, "channel": channel},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def set_contact_tag_subscription(
        self,
        contact_id: str,
        comm_channel: str,
        channel: str,
        tag: str,
        *,
        timeout: float | None = None,
        bearer_token: str | None = None,
        **request: Any,
    ) -> Any:
        """PUT /{version}/membership/users/{contactId}/marketing-state/{commChannel}/{channel}/tags/{tag}"""
        return await self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}/marketing-state/{commChannel}/{channel}/tags/{tag}",
            method="PUT",
            path_params={
                "contactId": contact_id,
                "commChannel": comm_channel,
                "channel": channel,
                "tag": tag,
            },
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_all_contacts(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/users

        Lists the contacts (users) page by page: ``startingAfter``, ``pageSize``, ``search``, ``email``, ``userName``, ``statuses``, ``types``, ``roleNames``, ``tags``, ``ids`` go on the query. ``ids``: exact contact ids (``ct_…``) or login ids (``usr_…``), at most 200, one query entry each — names for the ids a screen shows in one call. Served by the API host too, for project API keys.
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/users",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def create_contact(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users

        Creates a contact: ``primaryEmail`` or ``primaryPhone``, ``displayName``, ``firstName``, ``lastName``, ``tags``. Served by the API host too, for project API keys.
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/users",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def merge_contacts(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/merge

        Merges contacts into one: ``survivorId`` keeps, ``mergedIds`` go. Served by the API host too, for project API keys.
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/users/merge",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def repair_contact_roles(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/repair-roles

        Repairs the roles of every contact; ``dryRun=True`` reports without writing. Served by the API host too, for project API keys.
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/users/repair-roles",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_contact(self, contact_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/users/{contactId}

        Reads one contact. Served by the API host too, for project API keys.
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}",
            method="GET",
            path_params={"contactId": contact_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def update_contact(self, contact_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PATCH /{version}/membership/users/{contactId}

        Changes the profile fields of a contact (``displayName``, ``firstName``, ``company``, ``language`` …). Served by the API host too, for project API keys.
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}",
            method="PATCH",
            path_params={"contactId": contact_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def delete_contact(self, contact_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/membership/users/{contactId}

        Deletes a contact. Served by the API host too, for project API keys.
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}",
            method="DELETE",
            path_params={"contactId": contact_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def add_contact_identity(self, contact_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{contactId}/identities

        Links a sign-in identity (``authId``) to the contact. Served by the API host too, for project API keys.
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}/identities",
            method="POST",
            path_params={"contactId": contact_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def remove_contact_identity(self, contact_id: str, auth_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/membership/users/{contactId}/identities/{authId}

        Removes a sign-in identity from the contact. Served by the API host too, for project API keys.
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}/identities/{authId}",
            method="DELETE",
            path_params={"contactId": contact_id, "authId": auth_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def promote_contact_identity(self, contact_id: str, auth_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{contactId}/identities/{authId}/promote

        Makes the identity the primary one of the contact. Served by the API host too, for project API keys.
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}/identities/{authId}/promote",
            method="POST",
            path_params={"contactId": contact_id, "authId": auth_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def clear_contact_bounce(self, contact_id: str, channel: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{contactId}/marketing-state/{channel}/clear-bounce

        Clears the bounce flag of the contact on a channel (``Email``, ``Sms``, ``Push``). Served by the API host too, for project API keys.
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/users/{contactId}/marketing-state/{channel}/clear-bounce",
            method="POST",
            path_params={"contactId": contact_id, "channel": channel},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_user_ai_plan(self, user_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/users/{userId}/ai-plan

        The AI plan the user has now and where it comes from: a role of the
        user or the project's default plan. Plans are given by role in the
        project's AI plans; there is no per-user plan to set. Served by the API host too, for project API keys.
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/users/{userId}/ai-plan",
            method="GET",
            path_params={"userId": user_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def finish_invitation(self, *, marketing_opt_in: bool | None = None, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/auth/invitation/finish

        Finishes an invitation: ``token`` from the invitation email, ``password``, names. Sign-in is optional.

        ``marketing_opt_in``: the person agreed to news and offers. Leave it out and the person starts with marketing off.
        """
        if marketing_opt_in is not None:
            request["marketingOptIn"] = marketing_opt_in
        return await self._transport.send(
            target="api",
            path="/{version}/membership/auth/invitation/finish",
            method="POST",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def send_test_password_reset(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/userauth/password/reset/test

        Sends a test password reset email to ``email``.
        """
        return await self._transport.send(
            target="api",
            path="/{version}/membership/userauth/password/reset/test",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

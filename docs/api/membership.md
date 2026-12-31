# API · Membership

Access with `norbix.api.membership`.

| Method | Verb | Path | Scope |
| --- | --- | --- | --- |
| `block_user` | `PATCH` | `/{version}/membership/auth/block` | `project` |
| `save_system_user_with_permissions` | `POST` | `/{version}/membership/auth/register/service` | `project` |
| `save_guest_user` | `POST` | `/{version}/membership/auth/register/guest` | `project` |
| `save_user_name_user` | `POST` | `/{version}/membership/auth/register/user-name` | `project` |
| `save_email_user` | `POST` | `/{version}/membership/auth/register/email` | `project` |
| `save_phone_user` | `POST` | `/{version}/membership/auth/register/phone` | `project` |
| `save_phone_user_name_with_permissions` | `POST` | `/{version}/membership/auth/register/phone-with-permissions` | `project` |
| `save_email_user_name_with_permissions` | `POST` | `/{version}/membership/auth/register/email-with-permissions` | `project` |
| `save_user_name_with_permissions` | `POST` | `/{version}/membership/auth/register/user-name-with-permissions` | `project` |
| `delete_user` | `DELETE` | `/{version}/membership/auth` | `project` |
| `get_user` | `GET` | `/{version}/membership/auth/{id}` | `project` |
| `get_users` | `GET` | `/{version}/membership/auth` | `project` |
| `get_user_preferences` | `GET` | `/{version}/membership/auth/{id}/preferences` | `project` |
| `invite_user` | `POST` | `/{version}/membership/auth/invite` | `project` |
| `assign_role_permissions` | `PUT` | `/{version}/membership/auth/assign-roles` | `project` |
| `unblock_user` | `PATCH` | `/{version}/membership/auth/unblock` | `project` |
| `update_user` | `PUT` | `/{version}/membership/auth` | `project` |
| `update_user_preferences` | `PUT` | `/{version}/membership/auth/{id}/preferences` | `project` |
| `confirm_email_verification` | `POST` | `/{version}/membership/userauth/email/confirm-verification` | `project` |
| `start_email_verification` | `POST` | `/{version}/membership/userauth/email/start-verification` | `project` |
| `has_passkey` | `POST` | `/{version}/membership/userauth/has-passkey` | `project` |
| `passkey_logout` | `POST` | `/{version}/membership/userauth/logout` | `project` |
| `passkey_authentication_options` | `POST` | `/{version}/membership/userauth/passkey/authentication-options` | `project` |
| `passkey_registration_options` | `POST` | `/{version}/membership/userauth/passkey/registration-options` | `project` |
| `verify_passkey_authentication` | `POST` | `/{version}/membership/userauth/passkey/verify-authentication` | `project` |
| `verify_passkey_registration` | `POST` | `/{version}/membership/userauth/passkey/verify-registration` | `project` |
| `list_passkeys` | `GET` | `/{version}/membership/userauth/passkeys` | `project` |
| `rename_passkey` | `POST` | `/{version}/membership/userauth/passkeys/{CredentialId}/rename` | `project` |
| `revoke_passkey` | `POST` | `/{version}/membership/userauth/passkeys/{CredentialId}/revoke` | `project` |
| `consume_magic_link` | `POST` | `/{version}/membership/userauth/recovery/magic-link/consume` | `project` |
| `request_magic_link` | `POST` | `/{version}/membership/userauth/recovery/magic-link/request` | `project` |
| `use_recovery_code` | `POST` | `/{version}/membership/userauth/recovery/use-code` | `project` |
| `refresh_passkey_token` | `POST` | `/{version}/membership/userauth/token/refresh` | `project` |
| `start_link_identity` | `POST` | `/{version}/membership/auth/{UserId}/link-identity/start` | `project` |
| `link_identity` | `POST` | `/{version}/membership/auth/{UserId}/link-identity` | `project` |
| `exchange_social_sign_in_code` | `POST` | `/{version}/membership/auth/social/{Provider}/exchange` | `unauthenticated` |
| `sign_in_with_id_token` | `POST` | `/{version}/membership/auth/social/{Provider}/id-token` | `unauthenticated` |
| `merge_social_sign_in` | `POST` | `/{version}/membership/auth/social/{Provider}/merge` | `unauthenticated` |
| `social_sign_in_url` | — | builds `GET /{version}/membership/auth/social/{provider}?projectId=…` (a URL, not a call) | — |
| `begin_social_sign_in` | — | `social_sign_in_url` with a fresh PKCE pair → `SocialSignInStart(url, code_verifier)` (no call) | — |
| `complete_social_sign_in` | `POST` | reads the return URL; a sign-in code → `exchange_social_sign_in_code` | `unauthenticated` |
| `change_password` | `POST` | `/{version}/membership/userauth/password/change` | `project` |
| `request_password_reset` | `POST` | `/{version}/membership/userauth/password/reset/request` | `project` |
| `confirm_password_reset` | `POST` | `/{version}/membership/userauth/password/reset/confirm` | `project` |
| `verify_email_address` | `POST` | `/{version}/membership/userauth/email-verification/confirm` | `optional` |
| `resend_email_address_verification` | `POST` | `/{version}/membership/userauth/email-verification/resend` | `optional` |
| `map_auth_to_user` | `POST` | `/{version}/membership/users/{userId}/map-auth` | `project` |
| `set_contact_roles` | `PUT` | `/{version}/membership/users/{userId}/roles` | `project` |
| `grant_contact_consent` | `POST` | `/{version}/membership/users/{contactId}/marketing-state/{channel}/consent` | `project` |
| `unsubscribe_contact` | `POST` | `/{version}/membership/users/{contactId}/marketing-state/{channel}/unsubscribe` | `project` |
| `set_contact_tag_subscription` | `PUT` | `/{version}/membership/users/{contactId}/marketing-state/{commChannel}/{channel}/tags/{tag}` | `project` |
| `get_all_contacts` | `GET` | `/{version}/membership/users` | `project` |
| `create_contact` | `POST` | `/{version}/membership/users` | `project` |
| `merge_contacts` | `POST` | `/{version}/membership/users/merge` | `project` |
| `repair_contact_roles` | `POST` | `/{version}/membership/users/repair-roles` | `project` |
| `get_contact` | `GET` | `/{version}/membership/users/{contactId}` | `project` |
| `update_contact` | `PATCH` | `/{version}/membership/users/{contactId}` | `project` |
| `delete_contact` | `DELETE` | `/{version}/membership/users/{contactId}` | `project` |
| `add_contact_identity` | `POST` | `/{version}/membership/users/{contactId}/identities` | `project` |
| `remove_contact_identity` | `DELETE` | `/{version}/membership/users/{contactId}/identities/{authId}` | `project` |
| `promote_contact_identity` | `POST` | `/{version}/membership/users/{contactId}/identities/{authId}/promote` | `project` |
| `clear_contact_bounce` | `POST` | `/{version}/membership/users/{contactId}/marketing-state/{channel}/clear-bounce` | `project` |
| `get_user_ai_plan` | `GET` | `/{version}/membership/users/{userId}/ai-plan` | `project` |
| `finish_invitation` | `POST` | `/{version}/membership/auth/invitation/finish` | `optional` |
| `send_test_password_reset` | `POST` | `/{version}/membership/userauth/password/reset/test` | `project` |

## News and offers at sign-up

`save_email_user`, `save_user_name_user`, `save_phone_user` and
`finish_invitation` take `marketing_opt_in`: `True` when the person agreed to
news and offers (for example a ticked box on your sign-up form). Leave it out
and the person starts with marketing off. E-mails a person needs, like
password reset or verification, always go.

```python
m = client.api.membership
m.save_email_user(email="ana@example.com", password="S3cret-pass!", marketing_opt_in=True)
m.finish_invitation(token=token, password="S3cret-pass!", marketing_opt_in=False)
```

The SDK sends `marketingOptIn` only when you pass it. A person who is already
a contact keeps the choice they made before.

## Social sign-in and link identity

Project users can sign in with Google, Apple, Microsoft, GitHub, Facebook, X or
Okta. The project's enabled providers are in the public config
(`norbix.api.public.get_public_project_config(...)` → `auth.socialSignIn`:
`provider`, `displayName`, `startPath`, `startUrl`, `callbackUrl`).

How it runs: the browser goes to the **start URL** on the project's own API
host (`https://pr-<32 hex>.api.norbix.ai/v3/membership/auth/social/<provider>?projectId=…`),
the gateway sends it to the provider, the provider sends it back to the
gateway's callback, and the gateway sends it to **your return page** with
`?code=…&provider=…` (or `?error=…`). Your server trades the code for a token
with one call. The code lasts 2 minutes and works once.

### Web app with a server (Flask, Django, FastAPI)

`begin_social_sign_in` / `complete_social_sign_in` do the whole job with PKCE:

```python
from dataclasses import asdict
from flask import Flask, redirect, request, session
from norbix_python import Norbix

app = Flask(__name__)            # app.secret_key set: the session is signed
norbix = Norbix()                # NORBIX_PROJECT_ID, … from the environment

@app.get("/login/<provider>")
def login(provider: str):
    start = norbix.api.membership.begin_social_sign_in(
        provider, return_url="https://app.example.com/oauth/callback"
    )
    session["norbix_pkce"] = start.code_verifier      # server-side; never in a URL
    return redirect(start.url)

@app.get("/oauth/callback")
def oauth_callback():
    result = norbix.api.membership.complete_social_sign_in(
        request.query_string.decode(), session.pop("norbix_pkce", None)
    )
    if result.merge:                       # the merge step, below: ask for the password
        session["norbix_merge"] = asdict(result.merge)   # provider, ticket, email, code_verifier
        return redirect("/login/merge")
    if result.error:
        return redirect(f"/login?error={result.error}")
    # result.token: {"bearerToken", "userId", "displayName", "expiresAt", "meta"}
    # (14 days, no refresh token). Keep it in your own session; call Norbix as
    # the user with bearer_token=result.token["bearerToken"].
    session["norbix_token"] = result.token["bearerToken"]
    return redirect("/")
```

- `begin_social_sign_in(provider, return_url=...)` → `SocialSignInStart(url, code_verifier)`.
  The URL carries the project id, a non-PROD env, `returnUrl` and the PKCE `codeChallenge`. No call.
- `complete_social_sign_in(return_url_or_query, code_verifier, provider=None)` reads
  `code`, `provider`, `intent`, `error` from the return URL (or only its query)
  and gives a `SocialSignInResult` with exactly one of: `token` (signed in),
  `error` (no call made), or `link_code` (an `intent=link` return; no call made
  — finish it with `link_identity`, below). No code and no error is
  `error == "no_code"`. `error == "merge_required"` with a ticket also sets
  `merge` (the merge step, below). A refused exchange raises `NorbixError`
  (codes below). `AsyncNorbix` has the same pair
  (`await ...complete_social_sign_in(...)`).
- `return_url` must be absolute `https` (`http` only on `localhost`) with its
  origin in the project's allowed origins (CORS), or exactly one of the
  project's **app return addresses** (Membership → App return addresses, e.g.
  `myapp://auth/callback`; set them with
  `norbix.hub.membership.update_app_return_urls(urls=[...])`). Without it the
  gateway comes back to the environment's Admin Portal `/oauth/callback`
  (`CM-ERRORS-MEMBERSHIP-052` when the environment has no portal). A refused
  `return_url` sends the browser to the portal's `/oauth/callback` with
  `error=return_url_not_allowed`. There are no OAuth modes.
- Keep the verifier on the server (the session). The start is also tied to the
  browser by a short `HttpOnly` cookie, so the return must come back in the
  same browser.
- The building blocks are still public: `social_sign_in_url(provider, return_url=..., code_challenge=...)`,
  `create_pkce_pair()` (S256) and `exchange_social_sign_in_code(provider, code=..., codeVerifier=...)`.
  `parse_social_sign_in_return(url)` only reads a return URL.
- A plain link works too: `startUrl` from the public config plus
  `&returnUrl=…` (no PKCE). Then call `complete_social_sign_in(query, None)`: a
  code started without a challenge must be exchanged without a verifier.
- The exchange sends no credentials, even when the client has a key or a JWT:
  the gateway refuses an old token on any route, and the exchange is how a
  user signs in again.

### The merge step: the e-mail already has a password account

A person signs up with e-mail + password in a project that does not verify
e-mails, then presses "Continue with Google" with the same e-mail. Before, that
was the `email_in_use` dead end; now the gateway answers **`merge_required`**
with a short-lived ticket. The app asks for the existing account's password
once and calls `merge_social_sign_in`; the e-mail is verified, the provider is
linked, and the person is signed in with the exchange's answer.

Where the answer shows up:

- On the return page: `?error=merge_required&provider=google&ticket=…&email=o%2A%2A%2A%40example.com`.
  `complete_social_sign_in` gives `result.error == "merge_required"` **and**
  `result.merge` — a `SocialMergeRequired(provider, ticket, email, code_verifier)`.
  `code_verifier` is the one you passed in, handed back so it is not lost with
  the session value (the merge needs it when the start had a challenge).
- From `sign_in_with_id_token` or `exchange_social_sign_in_code`: a `NorbixError`
  (HTTP 409, `SOCIAL_MERGE_REQUIRED_ERROR_CODE` = `CM-ERRORS-MEMBERSHIP-068`).
  `read_social_merge_required(err)` reads it into the same
  `SocialMergeRequired` (plus `message` and `next_step`, the gateway's words), or
  gives `None` when the error is something else.

```python
from flask import render_template
from norbix_python import NorbixError, SocialMergeRequired, read_social_merge_required

# The web way: the return page stopped at the merge step (see the Flask sample).
@app.post("/login/merge")
def login_merge():
    kept = session.get("norbix_merge")            # from complete_social_sign_in
    if kept is None:
        return redirect("/login")                 # no merge in progress: start again
    merge = SocialMergeRequired(**kept)
    try:
        token = norbix.api.membership.merge_social_sign_in(
            merge.provider,
            ticket=merge.ticket,
            password=request.form["password"],    # the existing account's password
            code_verifier=merge.code_verifier,    # the web start's PKCE verifier
        )
    except NorbixError as err:                    # wrong_password, ticket_invalid, … (below)
        reason, attempts_left = err.context.get("Reason"), err.context.get("AttemptsLeft")
        if reason != "wrong_password" or attempts_left == "0":
            session.pop("norbix_merge", None)     # the ticket is spent: the sign-in starts again
        return render_template("merge.html", email=merge.email, error=reason, attempts_left=attempts_left)
    session.pop("norbix_merge", None)
    session["norbix_token"] = token["bearerToken"]
    return redirect("/")

# The native way: the phone app's ID token stopped at the merge step.
try:
    token = norbix.api.membership.sign_in_with_id_token("google", id_token=body["idToken"], raw_nonce=body["rawNonce"])
except NorbixError as err:
    merge = read_social_merge_required(err)
    if merge is None:
        raise
    # show merge.email (masked) and ask for the password, then (no verifier for a native sign-in):
    token = norbix.api.membership.merge_social_sign_in(merge.provider, ticket=merge.ticket, password=password)
```

- `merge_social_sign_in(provider, *, ticket, password, code_verifier=None, mode=None)`
  sends no credentials and answers like the exchange: `bearerToken`, `userId`,
  `displayName`, `expiresAt`, `meta.credentialVersion`. `mode` is `token`
  (default), `session` or `browserSession`, as on the exchange. Providers:
  `google`, `apple`, `facebook`, `github`. `AsyncNorbix` has the same call.
- The ticket lives a few minutes and allows 5 password tries; each try also
  counts toward the account's own lockout.
- Errors (`NorbixError`; every one carries `context["Reason"]` and
  `context["NextStep"]`): `SOCIAL_MERGE_WRONG_PASSWORD_ERROR_CODE`
  (`-069`, 401, an `AuthenticationError`) `wrong_password` with
  `context["AttemptsLeft"]` (`"4"` … `"0"`; at `"0"` the ticket is spent);
  `SOCIAL_MERGE_TICKET_INVALID_ERROR_CODE` (`-070`, 400) `ticket_invalid` —
  unknown, used up, expired, another provider, or a wrong / missing
  `code_verifier` (then the ticket is spent): start the sign-in again; `-054`
  (400) `account_locked` / `user_blocked`; `-065` (400) bad `mode`.
- An older gateway has no merge route (404) and keeps answering `email_in_use`;
  a `merge_required` return without a ticket stays a plain `error`.

### The redirect URI to register at the provider

Register the gateway's callback, not your return page, in the provider's
console (Google: "Authorized redirect URIs"; Apple: the Services ID "Return
URLs", plus that host under "Domains and Subdomains"). When the environment
has an Admin Portal address, it is the portal's address (the portal forwards
it to the gateway):

```
https://<your admin portal>/auth/social/<provider>/callback
```

Otherwise it is the project host:

```
https://pr-<32 hex>.api.norbix.ai/v3/membership/auth/social/<provider>/callback/<projectId>/<ENV>
```

One per environment that signs users in (`PROD`, `TEST`, …). Read it, ready to
copy, from Cloud (each integration), from the Hub
(`norbix.hub.membership.get_membership_integration(id)` → `item.callbackUrl`)
or from the public config (`auth.socialSignIn[].callbackUrl`). An environment
with no integration of its own uses the PROD one, so the PROD OAuth client
must also register that environment's URI.

### Errors

On the return page (`error=`): `access_denied` (or another provider error),
`merge_required` (with `ticket=` and `email=`: the merge step above),
`email_in_use`, `invite_only`, `user_blocked`, `state_mismatch` (the return
came back in another browser, or the cookie was lost),
`return_url_not_allowed`, `provider_not_available`,
`integration_not_configured`, `provider_error`, `account_not_ready`,
`no_users_database`, `sign_in_refused`, `no_code`.

At the start (JSON, the browser shows it): `-052` (no `returnUrl` and no
Admin Portal, or `returnUrl` refused and no portal), `-059` (the challenge is
not a 43-character S256).

From the exchange (`NorbixError`): `CM-ERRORS-MEMBERSHIP-051` (code used,
expired or unknown), `-058` (PKCE: `context.Reason` `verifier_missing`,
`verifier_wrong` or `challenge_missing`; the code is used up — start again),
`-068` (409, `merge_required`: `read_social_merge_required(err)`). From the
merge: `-069` (401, `wrong_password`, `context.AttemptsLeft`), `-070` (400,
`ticket_invalid`).
From the link: `-055` (409, the provider account belongs to another user),
`-056` (403, not yourself).

### Link another provider to the signed-in user

```python
link_pkce = create_pkce_pair()
start = m.start_link_identity(
    "usr_…", provider="github", returnUrl="https://app.example.com/settings", codeChallenge=link_pkce.code_challenge
)
# send the browser to start["authorizeUrl"]; it comes back with ?code=…&provider=github&intent=link
back = m.complete_social_sign_in(return_url, link_pkce.code_verifier)   # back.link_code, no call
m.link_identity("usr_…", code=back.link_code, codeVerifier=link_pkce.code_verifier)
```

`link_identity` takes `code` (the link code); `provider` / `providerToken` are gone.

### Your phone app signs in natively, your server gets the token

When your own iOS / Android app signs in with the provider's SDK (Sign in with
Apple, Google Sign-In / Credential Manager, Facebook Limited Login, Microsoft,
Okta) and sends the provider's ID token to your Python server, the server
trades it for the project JWT with one call:

```python
result = norbix.api.membership.sign_in_with_id_token(
    "apple",
    id_token=body["idToken"],
    raw_nonce=body["rawNonce"],          # the nonce the app made, when the token carries one
    given_name=body.get("givenName"),    # Apple only, first sign-in only
    family_name=body.get("familyName"),
)
# same answer as the code exchange: bearerToken, userId, displayName, expiresAt, meta
```

- Providers: `google`, `apple`, `microsoft`, `facebook`, `okta`. GitHub and X
  have no ID token: use the browser way above.
- Facebook on Android: pass `access_token=...` instead of `id_token`.
- Nonce: the app makes a random value, gives Apple its SHA-256 hex
  (`request.nonce`) and Google the raw value, and sends the raw value here.
  `create_nonce()` gives both (`NoncePair(raw_nonce, hashed_nonce)`) if your
  server hands out the nonce. A token with a nonce works once.
- Norbix checks the signature, issuer, audience (the integration's client id;
  for Google also its **native client ids**, the iOS / Android OAuth client ids
  saved on the Google integration as `nativeClientIds`; for Apple the bundle id
  or Services ID), expiry and nonce. No credentials are sent.
- Errors (`NorbixError`): `CM-ERRORS-MEMBERSHIP-063` (token refused,
  `meta.Reason`), `-049` (provider not offered), `-054` (refused:
  `email_in_use`, `invite_only`, …), `-068` (409, `merge_required`: the e-mail
  has a password account that never verified it — `read_social_merge_required(err)`
  gives the ticket, then `merge_social_sign_in`; the merge step above).
- `AsyncNorbix`: `await norbix.api.membership.sign_in_with_id_token(...)`.

An app that uses the browser way instead passes its app link as `return_url`
(saved in App return addresses); there are no OAuth modes.

## E-mail address verification

When the project requires it (Hub authorization setting
`RequireEmailVerification`, with a `UserVerificationCallback` URL), a user who
signs up with e-mail + password gets a link to the callback with
`#token=…` added. Both calls are public — no token is demanded:

```python
from norbix_python import AuthenticationError, LoginCredentials, is_email_not_verified_error

norbix.api.membership.verify_email_address(token)            # {"authId", "verifiedAtUtc"}
norbix.api.membership.resend_email_address_verification("ana@example.com")  # always OK

try:
    norbix.login(LoginCredentials(user_name="ana@example.com", password="…"))
except AuthenticationError as exc:
    if is_email_not_verified_error(exc):  # HTTP 401, CM-ERRORS-MEMBERSHIP-USERS-052
        ...  # show "check your inbox" and offer resend_email_address_verification
    else:
        raise
```

`verify_email_address` refuses a link that is invalid, expired, used or
replaced with `CM-ERRORS-MEMBERSHIP-USERS-051`. Both take
`databaseIntegrationId=` to pick a database integration. The constant
`EMAIL_NOT_VERIFIED_ERROR_CODE` holds the 052 code. These are not the passkey
sign-up code routes (`start_email_verification` / `confirm_email_verification`).

## Credential version

Every user carries a `credentialVersion`, a number that moves when the
password changes. `change_password` and `confirm_password_reset` answer
`{"authId", "credentialVersion"}`; `get_user` / `get_users` read it on each
user; and `norbix.login(...)` keeps the whole sign-in answer, so
`auth["meta"]["credentialVersion"]` is the version the token was issued for.

A token issued before the change is refused with HTTP 401 and the error code
`CM-ERRORS-MEMBERSHIP-USERS-050` ("credentials changed, sign in again"). The
SDK raises it as an `AuthenticationError` (every 401 is one); switch on
`error_code` to tell it from a plain expired token and sign in again:

```python
from norbix_python import AuthenticationError, LoginCredentials

try:
    norbix.api.membership.get_user(id="usr_1")
except AuthenticationError as exc:
    if exc.error_code == "CM-ERRORS-MEMBERSHIP-USERS-050":
        norbix.login(LoginCredentials(user_name="alice@team.io", password="…"))  # a fresh token
    else:
        raise
```

## A user's AI plan

`get_user_ai_plan(user_id)` reads the end-user AI plan one user gets now and
why: `planId`, `planName`, `reason` (`role`, `default`, `no-plans`,
`no-match` or `plans-off`) and, for `role`, the `roleId` that gave it. It is
read-only. Plans are given by role in the project's AI plans
(`hub.account.update_project_ai_plan_assignments`); there is no per-user plan
to set any more (`set_user_ai_plan` was removed).

```python
plan = norbix.membership.get_user_ai_plan("ct_123")
```

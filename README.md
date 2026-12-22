# norbix-python

[![CI](https://github.com/norbix-code/sdk-python/actions/workflows/ci.yml/badge.svg)](https://github.com/norbix-code/sdk-python/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/norbix.svg)](https://pypi.org/project/norbix/)
[![Python](https://img.shields.io/badge/python-%3E=3.10-blue)](https://python.org)
[![License](https://img.shields.io/pypi/l/norbix.svg)](./LICENSE)

Official Python SDK for [Norbix](https://norbix.ai).
Use split clients with flat module access:

- `NorbixApi` for API scope (`client.database`, `client.membership`, `client.public`, ...)
- `NorbixHub` for Hub scope (`client.database`, `client.account`, ...)

## Install

```bash
uv add norbix
```

Optional: load `.env` in apps with `python-dotenv` (`load_dotenv()` before constructing `Norbix()`).

## Quickstart

```python
from norbix_python import NorbixApi

# Service mode
norbix = NorbixApi(api_key="<api_key>", project_id="proj_123")

norbix.database.find("orders", take=20, skip=0, orderBy=[{"field": "createdAt", "direction": "desc"}])
```

```python
# User mode
from norbix_python import LoginCredentials, NorbixApi

norbix = NorbixApi(project_id="proj_123")
norbix.login(LoginCredentials(user_name="alice@team.io", password="secret"))
norbix.database.find("orders", take=10)
```

### Async client

```python
from norbix_python import AsyncNorbix

async def main() -> None:
    async with AsyncNorbix(api_key="...", project_id="proj_123") as client:
        await client.api.echo.echo()

# asyncio.run(main())
```

## Real-world examples

### 1) List recent orders (API scope)

```python
from norbix_python import DatabaseFindResult, NorbixApi, NorbixError

norbix = NorbixApi(api_key="sk_live_xxx", project_id="proj_123")

try:
    raw = norbix.database.find("orders", take=20, skip=0, orderBy=[{"field": "createdAt", "direction": "desc"}])
    typed = DatabaseFindResult.model_validate(raw) if isinstance(raw, dict) else DatabaseFindResult()
    items = typed.results
    print(f"Fetched {len(items)} orders")
except NorbixError as exc:
    print(exc.code, exc.status, exc.message)
```

### 2) Login as user and load profile

```python
from norbix_python import LoginCredentials, NorbixApi

norbix = NorbixApi(project_id="proj_123")

auth = norbix.login(LoginCredentials(user_name="alice@team.io", password="secret"))
print("Logged in, token prefix:", str(auth.get("bearerToken", ""))[:16])

users = norbix.membership.get_users()
print("Users response:", users)
```

### 3) Account Hub call (token only)

```python
from norbix_python import NorbixHub

norbix = NorbixHub(
    api_key="sk_live_xxx",
    project_id="proj_123",
)  # no account_id: the gateway takes the account from the signed-in session

account = norbix.account.get_account_profile()
print(account)
```

### 4) Preview a notification with its signed link (no sign-in)

A preview link carries a signed `hash`. The hash alone is the key: no API key
and no login are needed. If the client does have a key or a token, it is still
sent.

```python
from norbix_python import NorbixHub

norbix = NorbixHub(project_id="proj_123")  # no api_key, no bearer_token

preview = norbix.notifications.preview_push_notification(hash=signed_link)
```

`preview_email_notification` and `preview_sms_notification` work the same way.
A signed-in member can pass `projectId` + `notificationId` instead of `hash`.
The gateway answers `401` for a bad or expired link, `403` for a missing
permission and `400` for a malformed request.

## End-user AI chat and project AI settings

A signed-in project user (bearer token from login) talks to the project's AI
assistant through `norbix.api.ai`. `start_end_user_chat_turn` answers at once
with a `turnId`; the answer streams over the gateway's SSE endpoint on the
user's own channel `ai-chat:{projectId}:{authId}` (events `ai.chat.turn.*`,
`ai.chat.session.*`). A subscription to another user's channel is refused with
403 and `responseStatus.errorCode = "AiChatChannelRefused"` — do not retry it.

```python
avail = norbix.api.ai.get_end_user_chat_availability()
session = norbix.api.ai.create_end_user_chat_session(title="Help")
turn = norbix.api.ai.start_end_user_chat_turn(sessionId=session["id"], message="What can you do?")
entries = norbix.api.ai.get_end_user_chat_entries(session_id=session["id"])

for event in norbix.api.ai.ai_chat(auth_id):   # the answer, as it streams
    if event["eventName"] == "ai.chat.turn.completed":
        break
```

There is no developer chat in Cloud: developers connect their own AI tool over
MCP. The AI tool inventory an external agent can call (`get_ai_tools`,
`invoke_ai_tool`) is in [docs/hub/account.md](docs/hub/account.md#ai-tools).

Project owners configure the assistant on the Hub: `norbix.hub.account`
(`get_project_ai_settings`, `update_project_ai_settings`,
`create_project_ai_assistant`, `update_project_ai_assistant`,
`delete_project_ai_assistant`, `get_project_ai_usage`)
and `norbix.hub.ai` (`get_embedding_integrations`, `save_embedding_integration`,
`get_embedding_integration`, `delete_embedding_integration`,
`test_embedding_integration`, `set_llm_integration_as_default`). Full tables:
[docs/api/ai.md](./docs/api/ai.md), [docs/hub/ai.md](./docs/hub/ai.md),
[docs/hub/account.md](./docs/hub/account.md).

## Project settings, public pages, MCP and AI service users

Project owners manage the Admin Portal and legal pages on the Hub,
`norbix.hub.account`: `update_project_admin_url`, `update_project_legal_documents`,
`get_admin_portal_structure`, `assign_admin_portal_service_user`. The public
Admin Portal config always shows the brand, the sign-in methods and the
password policy.

Once a legal document is saved, anyone can read it — and the project's
public config — from the API host with no sign-in, `norbix.api.public`:

```python
norbix.hub.account.update_project_legal_documents("proj_123", termsMarkdown="# Terms", privacyMarkdown="# Privacy")
norbix.api.public.get_public_project_legal("proj_123", "terms")  # {"kind", "title", "body", "available"}
norbix.api.public.get_public_project_config("proj_123")
```

AI agents reach Norbix through the developer MCP endpoint with an AI service
user key: `create_ai_service_user`, `list_ai_service_users`,
`rotate_ai_service_user_key`, `revoke_ai_service_user_key`,
`delete_ai_service_user`, then `mcp` / `mcp_stream` / `mcp_end_session`.
Full tables and an MCP example: [docs/hub/account.md](./docs/hub/account.md),
[docs/api/public.md](./docs/api/public.md).

## Campaigns and triggers: the provider integration id

The server now **requires the provider integration id** when you create an
Email, Push or SMS campaign, and on every trigger action. Pick it from
`get_email_integrations` / `get_push_integrations` / `get_sms_integrations`.
Email and Push put it inside `campaign`; SMS sends it at the top level, next to
(and different from) `databaseIntegrationId`:

```python
norbix.hub.notifications.create_email_campaign(
    campaign={"templateId": "tpl_123", "integrationId": "int_email", "source": "allUsers"}
)
norbix.hub.notifications.create_push_campaign(
    campaign={"source": "allUsers", "templateId": "tpl_456", "integrationId": "int_push"}
)
norbix.hub.notifications.create_sms_campaign(
    templateId="tpl_789",
    integrationId="int_sms",
    deliveryType="PhoneNumbers",
    phoneNumbers={"recipientsSourceType": "PhoneNumbers", "phoneNumbers": ["+37060000000"]},
)
```

A trigger action (`save_schema_trigger`, `save_files_trigger`,
`save_membership_trigger`, `save_payments_trigger`) takes the same required
`integrationId`, plus the optional `language` (template language) and
`initiatorId` (who the send is attributed to) on Email, Push and SMS actions.
Two related calls:

- `trigger.order` (whole number, lower runs first) and `trigger.breakOnError`
  (stop the later triggers of the same event when this one fails) set the queue
  of one event's triggers — see [docs/hub/triggers.md](./docs/hub/triggers.md).
- `norbix.hub.triggers.get_triggers_needing_attention(triggerType="Schema")` —
  triggers that need a fix (for example, their provider is gone); `{"items": [...]}`.
- `norbix.hub.account.check_project_languages(project_id, languages=["en", "de"])` —
  a dry run before `update_project_languages`: which templates miss a language;
  `{"templates": [...]}`. Needs only a key or a token.

SMS campaigns can also go to the **account owner and team members**
(`deliveryType="AccountUsers"`, `accountUsers={"recipientsSourceType": "AccountUsers", "recipients": [...]}`);
each member gets it on the phone saved with
`norbix.hub.account.update_my_account_user_phone(phone="+370...")`
(`get_my_account_user_profile()` reads it back). `get_sms_campaigns(campaignId=...)`
returns one campaign. SMS templates have a body only (no `subject`).

Details: [docs/hub/triggers.md](./docs/hub/triggers.md),
[docs/hub/sms.md](./docs/hub/sms.md), [docs/hub/push.md](./docs/hub/push.md),
[docs/hub/account.md](./docs/hub/account.md).

## Composio listings and discovery

The Code Marketplace also lists Composio toolkits (Gmail, HubSpot, Jira …).
Find what fits a need, then enable it with your own Composio key:

```python
cats = norbix.hub.code.get_marketplace_categories()            # totalListings + categories
found = norbix.hub.code.discover_marketplace(category="email")  # ready / onConnection / notConnected
norbix.hub.code.get_marketplace_listings(sources=["Composio"])
norbix.hub.code.get_marketplace_listing_tools("ml_composio_gmail_v1", prefix="GMAIL_")  # tools before connecting: tools / total / hasMore
norbix.hub.code.save_marketplace_integration(
    integration={"listingViewId": "ml_composio_gmail_v1"},
    composioApiKey=os.environ["COMPOSIO_API_KEY"],  # write-only, never read back
)
```

Details: [docs/hub/code.md](docs/hub/code.md#composio-listings-and-discovery).

## Cloud functions

Norbix does not host code: a trigger, a scheduler task or a manual call runs a
function in **your** cloud (AWS Lambda, Azure Functions, Google Cloud Functions)
through a Code integration, and the function receives one JSON envelope — the
event, the data, a token to call Norbix back as a service user, and your
config. `parse_function_event` reads it; `client_options()` turns it into a
client for that user:

```python
from norbix_python import Norbix, parse_function_event


def handler(raw, _context):
    event = parse_function_event(raw)                 # raises on an unknown shape / specVersion
    if event.event == "database.record.updated":
        change = event.as_database_record_change()    # .old / .new as dicts, None when absent
        norbix = Norbix(**event.client_options())      # acts as the run-as user, 15 minutes
        ...
    return {"ok": True}
```

A client made from `client_options()` only ever uses the event's run-as token.
It never uses `NORBIX_API_KEY` or `NORBIX_BEARER_TOKEN` from the function's
environment: when the event has no run-as token, its calls raise
`NORBIX_NOT_AUTHENTICATED`.

From your backend: `norbix.hub.code.get_code_functions(integrationId=...)`,
`get_code_function_qualifiers(...)`, `invoke_code_function(functionRef=..., payload=..., invocationType="Sync")`,
`get_code_function_event_sample(source="database")` and
`get_code_function_runs(triggerId=...)`. Details and the typed views
(`as_user_change`, `as_file_change`, `as_payment`, `as_payment_order`, `as_scheduled_task`, `payload()`):
[docs/hub/code.md](./docs/hub/code.md).

## Errors

```python
from norbix_python import NorbixError

try:
    norbix.files.get_file_info(integration_id, path="a/b.txt")
except NorbixError as exc:
    # http_status / error_code are the names every Norbix SDK uses.
    # status / code are the same values, kept for older code.
    print(exc.http_status, exc.error_code, exc.message)
    for item in exc.errors:
        print(item.error_code, item.field_name, item.message)
    print(exc.body)  # the answer exactly as it arrived
```

The Database rules the gateway checks — `expand_references` for `{ id, display }`
references, nested documents and `array_filters`, the typed schema fields, files
by id, and the code of each refusal — are on
[docs/database-rules.md](./docs/database-rules.md).

`message` and `error_code` are the gateway's own. The gateway puts them inside
`responseStatus.errors[]`, so the SDK reads that list first, takes the first
entry for the message and the code, and keeps every entry in `errors`. Only
when the body has no `responseStatus` are the top-level `message` and
`errorCode` read. `Request failed (HTTP <status>)` with the code
`HTTP_<status>` is the last fallback, used when the body says nothing — a 500
page that is not JSON, say.

`retry_after_seconds` (`int | None`) is the answer's `Retry-After` header in
whole seconds — the number itself, or the seconds until the HTTP date it names
(never below 0); `None` when the header is absent or unreadable. A 429
`RateLimitError` carries it, for example `CM-ERRORS-LOGGING-003` from
`api.logs.write_logs` when the project's per-minute log quota is used up:

```python
from norbix_python import RateLimitError

try:
    norbix.api.logs.write_logs(entries=[{"title": "Order paid"}])
except RateLimitError as exc:
    time.sleep(exc.retry_after_seconds or 60)  # then send the entries again
```

### Breaking change — a refused call now raises

The gateway answers a business refusal (an unknown id, a rule that says no)
with **HTTP 200** and `responseStatus.isSuccess = False`. The SDK used to hand
that answer back as a normal value, so code carried on as if the call had
worked. It now raises a `NorbixError` with `http_status` 200 and the gateway's
message and error code.

If your code checked `result["responseStatus"]["isSuccess"]` itself, move that
check into a `try / except`. Endpoints that answer with raw bytes rather than a
document (file download, the public file link) are not JSON and are unchanged.
Both the sync and the async client follow the same rule.

## Breaking changes (recent major-style refresh)

- Methods use **snake_case** (`find_one`, `get_database_schemas`) instead of camelCase.
- Path parameters are **positional or keyword** arguments (for example `find("orders", ...)`,
  `find_one("orders", id)`). Remaining query/body fields are passed as keyword args.
- Use **typed errors** where helpful: `AuthenticationError`, `NotFoundError`, `RateLimitError`,
  `ValidationError` (all subclass `NorbixError`).

## Authentication

- API key: set `api_key` or `NORBIX_API_KEY`
- JWT bearer: set `bearer_token`, `NORBIX_BEARER_TOKEN`, or call `norbix.login(...)`
- If both are configured, bearer token wins
- If neither is configured, SDK raises `NORBIX_NOT_AUTHENTICATED`
- Signing a person out does not switch the client to the API key. After
  `norbix.logout()`, or `set_bearer_token(None)` / `set_bearer_token("")` on a
  client that holds a token (`AsyncNorbix` has no `logout()`, so use that), a
  call that needs a sign-in raises `NORBIX_NOT_AUTHENTICATED` and sends
  nothing, also when `api_key` or `NORBIX_API_KEY` is set, and
  `is_authenticated()` is `False`. Open routes still go out, with no
  `Authorization` header. To use a key again, call `set_api_key(...)`; a new
  `login(...)` or `set_bearer_token(token)` works as before.
- A client that never held a token is not changed: `logout()` on a key-only
  client keeps the key working.

API keys and JWTs are sent as `Authorization: Bearer ...` (document your backend expectations).

### Sessions

- A project user's sign-in lasts 12 hours and slides: each call keeps it
  alive. With `remember_me=True` it slides 30 days. It never lasts past 90
  days from the sign-in.
- `LoginCredentials(user_name=..., password=..., remember_me=True)` asks for
  the long session. The default is `False`; `login` always sends it.
- When the session is past half its window, an answer carries a fresh JWT in
  the `norbix-session-token` header. If the call sent the client's stored
  bearer token, the client swaps it for the new one and calls
  `on_session_token(token)` so your app can save it. Calls with an API key,
  or with a per-call `bearer_token=`, never swap. An empty header is ignored.

```python
def save_token(token: str) -> None:
    store["norbix_token"] = token  # your own storage

norbix = NorbixApi(project_id="proj_123", on_session_token=save_token)
norbix.login(LoginCredentials(user_name="alice@team.io", password="secret", remember_me=True))
```

### Sign-in code

A project can ask every password sign-in for a 6-digit code sent to the user's
e-mail address (project setting `RequireSignInEmailCode`:
`norbix.hub.membership.update_authorization_settings(setting="RequireSignInEmailCode", requireSignInEmailCode=True)`).
There are no extra routes. The first `login` (right password, no code) raises
`SignInCodeError` with `kind == "code_needed"`: nobody is signed in, a code is
in the mailbox, and `sent_to` is the masked address to show. Send the same user
name and password again with `sign_in_code`. The same call without a code sends
a new one (nothing new is sent within 30 seconds). The SDK never keeps the
password: hold it in memory only while the code screen is open. `Norbix` and
`AsyncNorbix` work the same way.

```python
from norbix_python import LoginCredentials, SignInCodeError

try:
    norbix.login(LoginCredentials(user_name="tom.baker@bookclub.example", password=password))
except SignInCodeError as exc:
    # exc.kind: "code_needed" | "wrong_code" | "locked" | "too_many_codes" | "cannot_send"
    if exc.kind != "code_needed":
        raise
    show_code_screen(exc.sent_to)  # "to•••@bookclub.example"

# later, with the code the user typed:
norbix.login(
    LoginCredentials(user_name="tom.baker@bookclub.example", password=password, sign_in_code="123456")
)
```

`SignInCodeError` is an `AuthenticationError` (HTTP 401), so an older
`except AuthenticationError` still catches it. The code is sent as
`meta.signInCode`, next to any `meta` you pass. The five codes are exported as
`SIGN_IN_CODE_NEEDED_ERROR_CODE`, `SIGN_IN_CODE_WRONG_ERROR_CODE`,
`SIGN_IN_CODE_LOCKED_ERROR_CODE`, `SIGN_IN_CODE_TOO_MANY_ERROR_CODE` and
`SIGN_IN_CODE_CANNOT_SEND_ERROR_CODE`.

| `kind` | gateway code (HTTP 401) | what to do |
| --- | --- | --- |
| `code_needed` | `CM-ERRORS-MEMBERSHIP-USERS-055` | ask for the code; `method` is `EmailCode`, `sent_to` the masked address |
| `wrong_code` | `…-056` | wrong, used or older than 10 minutes: let the user type again or ask for a new code |
| `locked` | `…-057` | five wrong codes: code sign-in is locked for 30 minutes |
| `too_many_codes` | `…-058` | five codes sent within 30 minutes: wait before asking for another |
| `cannot_send` | `…-059` | the project cannot send the e-mail right now |

Social sign-in (Google, Apple, Microsoft, GitHub, Facebook, X, Okta) and linking a provider to the signed-in user: `api.membership.begin_social_sign_in` / `complete_social_sign_in` (the server-side pair), `social_sign_in_url`, `exchange_social_sign_in_code`, `start_link_identity` and `link_identity`. A server that receives an ID token from its own phone app (Sign in with Apple, Google, Facebook, Microsoft, Okta) calls `api.membership.sign_in_with_id_token` (`create_nonce()` makes the nonce pair). No OAuth modes: the browser way takes `return_url` (an allowed origin or one of the app return addresses, `hub.membership.update_app_return_urls`). See [docs/api/membership.md](docs/api/membership.md#social-sign-in-and-link-identity).

E-mail address verification for e-mail + password users: `api.membership.verify_email_address(token)` and `resend_email_address_verification(email)` (public, no token); a sign-in refused because the address is not verified is told apart with `is_email_not_verified_error(err)` (`EMAIL_NOT_VERIFIED_ERROR_CODE`). See [docs/api/membership.md](docs/api/membership.md#e-mail-address-verification).

## Configuration from environment

```bash
NORBIX_API_KEY=sk_live_...
NORBIX_PROJECT_ID=proj_123
NORBIX_ACCOUNT_ID=acc_456
NORBIX_API_URL=https://api.norbix.ai
NORBIX_HUB_URL=https://hub.norbix.ai
NORBIX_REGION=nb-eu-germany
NORBIX_LANGUAGE=lt
```

```python
norbix = NorbixApi()  # reads from environment when values omitted
```

## Multi-region support

Norbix can run a project in one or more regions (region codes like
`nb-eu-germany`). The SDK has **no default region**: when no region is
configured, no region header is sent and the standard base URLs are used.

### Selecting a region

Resolution order: explicit `region=` on the client → `NORBIX_REGION`
environment variable → unset (no header).

```python
from norbix_python import Norbix

norbix = Norbix(api_key="sk_live_xxx", project_id="proj_123", region="nb-eu-germany")
```

`region=` is accepted by all clients: `Norbix`, `NorbixApi`, `NorbixHub`,
and `AsyncNorbix`. Every request then carries the `nb-region` header.

### Switching at runtime

```python
norbix.set_region("nb-eu-germany")   # subsequent requests target this region
norbix.get_region()                  # "nb-eu-germany"
norbix.set_region(None)              # clear — no nb-region header is sent
```

Available on the sync clients and `AsyncNorbix` alike.

### Per-call override (header only)

The `client.hub.regions` methods accept a per-call `region=` that overrides
the client default **for that request's `nb-region` header only** — the
request URL is never changed by a per-call region:

```python
norbix.hub.regions.list(region="nb-us-east")
```

### Regional base URLs

When a region is set and you are using the SDK-default Hub base URL
(`https://hub.norbix.ai`), the SDK prefixes the region as a subdomain:

```text
region="nb-eu-germany"  →  https://nb-eu-germany.hub.norbix.ai
```

API calls do **not** get the region label: they go to the project's own
host (see [Project host](#project-host)), and that host already points at
the project's region. Only a client whose project id is not a Norbix
project id (a test id such as `p1`) keeps the shared API host, with the
region label when a region is set (`https://nb-eu-germany.api.norbix.ai`).

Custom base URLs (`base_url_api=`, `base_url_hub=`, `NORBIX_API_URL`,
`NORBIX_HUB_URL`) **never get a region label**; the `nb-region` header is
still sent when a region is configured. A custom Hub URL is used as given; for
a custom API URL see [Project host](#project-host).

### Managing regions (Hub)

`regions.list()` needs no token at all; `update_project_regions` needs a key
or a bearer token (see [Project vs account scope](#project-vs-account-scope)).

```python
from norbix_python import NorbixHub

norbix = NorbixHub(api_key="sk_live_xxx", project_id="proj_123")

# Regions available to the account.
# Response shape: {"items": [{"id": ..., "continent": ..., "name": ...}, ...]}
# where "id" is the region code (e.g. "nb-eu-germany").
regions = norbix.regions.list()

# Update the regions a project runs in (omitted fields are left unchanged)
norbix.regions.update_project_regions(
    "proj_123",
    primary_region="nb-eu-germany",
    additional_regions=["nb-us-east"],
)

# Pin a new project to regions at creation time
norbix.account.create_project(
    name="my-project",
    primary_region="nb-eu-germany",
    additional_regions=["nb-us-east"],
)
```

With the combined client the same modules live under `client.hub`
(`norbix.hub.regions.list()`, `norbix.hub.account.create_project(...)`).

## Project host

Every API call of a project goes to the project's own host wherever the
address serves one:

```text
project_id="pr_5XvmrTA6JVggZdmEE5bGdm"  →  https://pr-022c4aca9f9e4df787ab0a20c83c44b6.api.norbix.ai
```

The host is worked out from the project id, with no extra call, at the time
of each request — after `set_scope(project_id=...)` the host and the
`norbix-project-id` header name the same project.

Which address a project's API calls use, from the API base URL the client has
(the SDK default, `base_url_api=` or `NORBIX_API_URL`):

| base URL | calls go to |
| --- | --- |
| none (the default), `https://api.norbix.ai`, `https://nb-eu-germany.api.norbix.ai` | `https://pr-<hex>.api.norbix.ai` |
| a template, `https://{projectHostLabel}.api.example.com` | `https://pr-<hex>.api.example.com` |
| a project's host already, `https://pr-<hex>.api.example.com` | the same, with the current project's label |
| anything else (`https://api.example.com`, staging, localhost, `http://`) | as given |

An install on its own domain gives its template in `GET /v3/echo` →
`apiUrlTemplate` when it serves project hosts; put that as `base_url_api=`
(or `NORBIX_API_URL`). Without it the install's plain address is used as given.

- API calls (data, files, membership, login, notifications, payments, code,
  logs) on norbix.ai use `https://pr-<32 hex>.api.norbix.ai`, with no region
  label, whatever the region setting is.
- The social sign-in link from `social_sign_in_url(...)` /
  `begin_social_sign_in(...)` starts on the project host too: the gateway runs
  the start and its callback there. (Before 2026-12 it was on the shared host,
  whose region gate refused a project of another region with
  `CM-ERRORS-PROJECTS-040`.)
- If your network filters outgoing traffic, allow `*.api.norbix.ai` (or
  `*.api.<your domain>`).

What does not change:

- Hub calls stay on `https://hub.norbix.ai` (or `https://<region>.hub.norbix.ai`,
  or your own Hub URL).
- The `norbix-project-id` header is still sent, and `nb-region` too when a
  region is set.
- A project id that is not a Norbix project id (for example `p1` in a test)
  keeps the shared host (a template loses its label: `https://api.example.com`).

The label and the rule are available as functions:

```python
from norbix_python import PROJECT_HOST_LABEL_PLACEHOLDER, project_api_base_url, project_host_label

project_host_label("pr_5XvmrTA6JVggZdmEE5bGdm")  # "pr-022c4aca9f9e4df787ab0a20c83c44b6"
project_host_label("p1")                         # None — never raises

project_api_base_url("https://{projectHostLabel}.api.example.com", "pr_5XvmrTA6JVggZdmEE5bGdm")
# ProjectApiBaseUrl(project='https://pr-022c….api.example.com', shared='https://api.example.com')
PROJECT_HOST_LABEL_PLACEHOLDER                   # "{projectHostLabel}"
```

## Response language (Accept-Language)

The gateway picks the response language **only** from the standard
`Accept-Language` header (q-values are honoured; the project default language
is used when nothing matches) and reports the chosen one in the
`Content-Language` response header. The old `cultureCode` field and the
`CultureCode` / `norbix-language` headers are gone.

The SDK has **no default language**: when none is configured, no
`Accept-Language` header is sent. Resolution order: explicit `language=` on
the client → `NORBIX_LANGUAGE` environment variable → unset.

```python
norbix = Norbix(api_key="sk_live_xxx", project_id="proj_123", language="lt")
norbix = Norbix(api_key="sk_live_xxx", project_id="proj_123", language="lt-LT, en;q=0.8")

norbix.set_language("en")   # subsequent requests send Accept-Language: en
norbix.get_language()       # "en"
norbix.set_language(None)   # clear — no Accept-Language header is sent

# Per-call override, wherever a per-call region= is accepted:
norbix.hub.regions.list(language="de")
```

`language=` is accepted by `Norbix`, `NorbixApi`, `NorbixHub` and
`AsyncNorbix`.

### Async

```python
from norbix_python import AsyncNorbix

async def main() -> None:
    async with AsyncNorbix(
        api_key="sk_live_xxx",
        project_id="proj_123",
        region="nb-eu-germany",
    ) as client:
        regions = await client.hub.regions.list()
        await client.hub.regions.update_project_regions(
            "proj_123",
            primary_region="nb-eu-germany",
            region="nb-us-east",  # per-call header override
        )
        client.set_region(None)  # clear at runtime
```

## Project vs account scope

- `project_id` is required (set explicitly or via env).
- `account_id` is optional, and no Hub account method needs it: the gateway takes the account from the signed-in session or the project id in the path
- Account routes (profile, projects, project settings, team, …) need only a key or a bearer token
- Sign-up (`hub.account.create_account`), accepting an invitation (`hub.account.create_team_member_from_invitation`), the region list (`hub.account.get_account_regions`, `hub.regions.list`) and `hub.account.verify_account(accountId=..., token=...)` need no token at all — they are public on the gateway, and no `Authorization` header is sent
- Optional-scope methods (the signed notification preview links) send auth when the client has a token and never require one

## SDK maintenance

Regenerate API and Hub modules from DTO stubs:

```bash
uv run python scripts/generate_endpoints.py
```

This refreshes `src/norbix_python/api/`, `hub/`, matching tests under `tests/api` and `tests/hub`, and docs under `docs/`.

Some methods are **hand-written** and marked `HAND-WRITTEN` in the source
(`hub/triggers.py`, its registration in `hub/__init__.py`, and
`account.check_project_languages`). Keep them when you regenerate.

## Development

```bash
uv sync
uv run ruff check .
uv run mypy src
uv run pytest
```

## Versioning

The major version is frozen at **v3** until the public launch.

- A breaking change is released as a **minor** (for example v3.2.0 → v3.3.0), never as a new major.
- Write it as `feat(<scope>): <what>` and add a line `Breaking: <what changed and what callers must do>` in plain words, in the pull-request body and in the commit message.
- Never mark it the conventional-commits way: no `!` in the title (`feat!:`), no BREAKING CHANGE footer. The `PR title` check fails a pull request that does.
- As a safety net, the release config (`pyproject.toml` → `commit_parser`, see `scripts/release_parser.py`) maps breaking commits to a minor, so one that slips through still does not bump the major.

## Releases

Pushes to `main`, `next`, and `beta` run
[python-semantic-release](https://python-semantic-release.readthedocs.io/)
and publish to PyPI.

## License

MIT

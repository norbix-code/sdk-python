# HUB · Account

Access with `norbix.hub.account`.

Every method here needs only a key or a bearer token (scope `project`): the
gateway takes the account from the signed-in session, or from the project id
in the path, and never reads the `norbix-account-id` header. Four routes are
public on the gateway and need no token and no `account_id` at all (scope
`unauthenticated`, no `Authorization` header is sent): sign-up
(`create_account`), accepting an invitation
(`create_team_member_from_invitation`), the region list (`get_account_regions`,
also `norbix.hub.regions.list`) and `verify_account`, which takes the account
id once, in the request: `verify_account(accountId="acc_456", token="...")`.
Sync and async clients behave the same. Tests:
`tests/hub/test_account_token_only.py`.

| Method | Verb | Path | Scope |
| --- | --- | --- | --- |
| `get_account_profile` | `GET` | `/{version}/account/profile` | `project` |
| `update_account_profile` | `PUT` | `/{version}/account/profile` | `project` |
| `resend_account_verification_token` | `GET` | `/{version}/account/verify/resend` | `project` |
| `get_account_status` | `GET` | `/{version}/account/status` | `project` |
| `create_stripe_checkout_session` | `POST` | `/{version}/account/stripe/create-checkout-session` | `project` |
| `get_stripe_billing_portal_url` | `POST` | `/{version}/account/stripe/get-portal-url` | `project` |
| `get_managed_service_bundles` | `GET` | `/{version}/account/stripe/bundles` | `project` |
| `change_managed_service_bundle` | `POST` | `/{version}/account/stripe/change-bundle` | `project` |
| `get_flex_clusters` | `GET` | `/{version}/account/flex-clusters` | `project` |
| `upgrade_flex_cluster` | `POST` | `/{version}/account/flex-clusters/{flexClusterId}/upgrade` | `project` |
| `check_bundle_discount` | `POST` | `/{version}/account/stripe/discount/check` | `project` |
| `apply_bundle_discount` | `POST` | `/{version}/account/stripe/discount` | `project` |
| `get_trial_availability` | `GET` | `/{version}/account/trial-availability` | `project` |
| `join_trial_waitlist` | `POST` | `/{version}/account/trial-waitlist` | `project` |
| `create_team_member_from_invitation` | `POST` | `/{version}/account/team/member` | `unauthenticated` |
| `verify_account` | `GET` | `/{version}/account/verify` | `unauthenticated` |
| `delete_notifications_group` | `DELETE` | `/{version}/account/projects/{projectId}/notifications/settings/group` | `project` |
| `delete_notifications_tag` | `DELETE` | `/{version}/account/projects/{projectId}/notifications/settings/tag` | `project` |
| `remove_tag_from_notifications_group` | `DELETE` | `/{version}/account/projects/{projectId}/notifications/settings/group/tag` | `project` |
| `save_notifications_group` | `POST` | `/{version}/account/projects/{projectId}/notifications/settings/group` | `project` |
| `save_notifications_tag` | `POST` | `/{version}/account/projects/{projectId}/notifications/settings/tag` | `project` |
| `create_project` | `POST` | `/{version}/account/projects` | `project` |
| `delete_project` | `DELETE` | `/{version}/account/projects/{projectId}` | `project` |
| `get_project` | `GET` | `/{version}/account/projects/{projectId}` | `project` |
| `get_projects` | `GET` | `/{version}/account/projects` | `project` |
| `get_account_regions` | `GET` | `/{version}/account/regions` | `unauthenticated` |
| `get_project_tokens` | `GET` | `/{version}/account/projects/{projectId}/tokens` | `project` |
| `update_project_accent_color` | `PATCH` | `/{version}/account/projects/{projectId}/settings/accent-color` | `project` |
| `update_project_icon` | `PATCH` | `/{version}/account/projects/{projectId}/settings/icon` | `project` |
| `update_project_logo` | `PATCH` | `/{version}/account/projects/{projectId}/settings/logo` | `project` |
| `update_project_main_color` | `PATCH` | `/{version}/account/projects/{projectId}/settings/main-color` | `project` |
| `update_project_allowed_origins` | `PATCH` | `/{version}/account/projects/{projectId}/settings/origins` | `project` |
| `update_project_default_language` | `PATCH` | `/{version}/account/projects/{projectId}/settings/default-language` | `project` |
| `update_project_description` | `PATCH` | `/{version}/account/projects/{projectId}/settings/description` | `project` |
| `disable_project` | `PATCH` | `/{version}/account/projects/{projectId}/disable` | `project` |
| `enable_project` | `PATCH` | `/{version}/account/projects/{projectId}/enable` | `project` |
| `check_project_languages` | `POST` | `/{version}/account/projects/{projectId}/settings/languages/check` | `project` |
| `update_project_languages` | `PATCH` | `/{version}/account/projects/{projectId}/settings/languages` | `project` |
| `update_project_url` | `PATCH` | `/{version}/account/projects/{projectId}/settings/url` | `project` |
| `update_project_name` | `PATCH` | `/{version}/account/projects/{projectId}/settings/name` | `project` |
| `update_project_regions` | `PATCH` | `/{version}/account/projects/{projectId}/settings/regions` | `project` |
| `create_account` | `POST` | `/{version}/account` | `unauthenticated` |
| `get_account_collaborators` | `GET` | `/{version}/account/collaborators` | `project` |
| `get_my_account_user_profile` | `GET` | `/{version}/account/me` | `project` |
| `update_my_account_user_phone` | `PUT` | `/{version}/account/me/phone` | `project` |
| `get_my_email_preferences` | `GET` | `/{version}/account/me/email-preferences` | `project` |
| `update_my_email_preferences` | `PUT` | `/{version}/account/me/email-preferences` | `project` |
| `send_invite_to_team_member` | `POST` | `/{version}/account/team/member/invite` | `project` |
| `get_team_member` | `GET` | `/{version}/account/team/member/{MemberId}` | `project` |
| `get_project_ai_settings` | `GET` | `/{version}/account/projects/{projectId}/ai/settings` | `project` |
| `update_project_ai_settings` | `PUT` | `/{version}/account/projects/{projectId}/ai/settings` | `project` |
| `create_project_ai_assistant` | `POST` | `/{version}/account/projects/{projectId}/ai/assistants` | `project` |
| `update_project_ai_assistant` | `PUT` | `/{version}/account/projects/{projectId}/ai/assistants/{assistantId}` | `project` |
| `delete_project_ai_assistant` | `DELETE` | `/{version}/account/projects/{projectId}/ai/assistants/{assistantId}` | `project` |
| `get_project_ai_usage` | `GET` | `/{version}/account/projects/{projectId}/ai/usage` | `project` |
| `update_project_admin_url` | `PATCH` | `/{version}/account/projects/{projectId}/settings/admin-url` | `project` |
| `update_project_legal_documents` | `PATCH` | `/{version}/account/projects/{projectId}/settings/legal` | `project` |
| `get_admin_portal_structure` | `GET` | `/{version}/account/projects/{projectId}/admin-portal/structure` | `project` |
| `assign_admin_portal_service_user` | `PUT` | `/{version}/account/projects/{projectId}/settings/admin-portal/service-user` | `project` |
| `create_ai_service_user` | `POST` | `/{version}/account/ai/service-users` | `project` |
| `list_ai_service_users` | `GET` | `/{version}/account/ai/service-users` | `project` |
| `rotate_ai_service_user_key` | `POST` | `/{version}/account/ai/service-users/{Id}/keys` | `project` |
| `revoke_ai_service_user_key` | `DELETE` | `/{version}/account/ai/service-users/{Id}/keys/{KeyId}` | `project` |
| `delete_ai_service_user` | `DELETE` | `/{version}/account/ai/service-users/{Id}` | `project` |
| `get_account_usage_billing` | `GET` | `/{version}/account/usage-billing` | `project` |
| `get_account_current_month_costs` | `GET` | `/{version}/account/costs/current-month` | `project` |
| `set_extra_regions` | `POST` | `/{version}/account/stripe/extra-regions` | `project` |
| `get_project_health` | `GET` | `/{version}/account/projects/{projectId}/health` | `project` |
| `wait_for_project_active` | `GET` | `/{version}/account/projects/{projectId}/wait-active` | `project` |
| `set_environment_rank` | `PATCH` | `/{version}/account/projects/environments/{environmentName}/rank` | `project` |
| `promote_environment` | `POST` | `/{version}/account/projects/environments/promote` | `project` |
| `rollback_promotion` | `POST` | `/{version}/account/projects/environments/promote/rollback` | `project` |
| `repair_environment_built_ins` | `POST` | `/{version}/account/projects/environments/built-ins/repair` | `project` |
| `get_environment_admin_url` | `GET` | `/{version}/account/projects/environments/{environmentName}/admin-url` | `project` |
| `update_environment_admin_url` | `PATCH` | `/{version}/account/projects/environments/{environmentName}/admin-url` | `project` |
| `update_project_ai_knowledge` | `PUT` | `/{version}/account/projects/{projectId}/ai/knowledge` | `project` |
| `get_project_ai_plans` | `GET` | `/{version}/account/projects/{projectId}/ai/plans` | `project` |
| `update_project_ai_plans` | `PUT` | `/{version}/account/projects/{projectId}/ai/plans` | `project` |
| `update_project_ai_plan_assignments` | `PUT` | `/{version}/account/projects/{projectId}/ai/plans/assignments` | `project` |
| `create_ai_credit_pack_checkout` | `POST` | `/{version}/account/projects/{projectId}/ai/credits/checkout` | `project` |
| `mcp` | `POST` | `/{version}/account/mcp` | `project` |
| `mcp_stream` | `GET` | `/{version}/account/mcp` | `project` |
| `mcp_end_session` | `DELETE` | `/{version}/account/mcp` | `project` |

## Project health, environments and AI plans

Every project settings route above (the project, its settings, environments,
admin portal, legal and expose switches, AI, termination and the billing
routes) is tested with host, verb, exact path, query and body in
`tests/hub/test_project_settings_routes.py`, sync and async.

- `wait_for_project_active(project_id, timeoutSeconds=60)` — call it once after
  `create_project`: the new project provisions its database in the background.
  A timeout is not an error; read `isActive` in the answer.
- `get_project_health(project_id, refresh=True, periodDays=7)` — the problems,
  each with a Cloud fix path, and the user / e-mail / API call numbers.
  Errors come first. Narrow the list with `severity` (`Warning` or `Error`)
  and `module` (`Email`, `Files`, …), and page it with `pageNumber` (from 0)
  and `pageSize` (1 to 100; leave it out for every problem). The answer's
  `warningsTotal` counts every match; `pageNumber` and `pageSize` say which
  page you got:
  `get_project_health(project_id, severity="Error", pageNumber=0, pageSize=20)`.
- Environments: `norbix.hub.environments` lists, creates and deletes them;
  the ladder (`set_environment_rank`), promotion (`promote_environment`,
  `rollback_promotion`), the built-in repair and the per-environment admin
  address are here. Preview a promotion with `dryRun=True` first; the answer's
  `fromVersion` is the anchor `rollback_promotion` takes.
- `update_project_ai_plans(project_id, plans=[...])` replaces the whole list
  (a plan left out is removed), and `update_project_ai_plan_assignments`
  replaces `roles` and `defaultPlanId` together: read `get_project_ai_plans`
  first and send the list back with your change. Plans are given by role
  only; read the plan one user gets with `membership.get_user_ai_plan(user_id)`.
- `create_ai_credit_pack_checkout(project_id, pack="pack-10")` gives back a
  Stripe checkout address; nothing is charged until the payer completes it.
- `get_account_current_month_costs()` — this month's costs for the account:
  `period`, the bundle `plan`, `extraUsage`, the database `clusters` (each
  with its `databases`), `addOns` and `otherRegions`.
- `set_extra_regions` changes the Managed Service subscription through Stripe
  (pro rata); the account shows the change when Stripe's webhook arrives.
  Discount codes (`check_bundle_discount`, `apply_bundle_discount`): see
  below.

## Your account user and the team

`get_my_account_user_profile`, `update_my_account_user_phone`,
`get_my_email_preferences`, `update_my_email_preferences` and
`get_account_collaborators` act on the signed-in account user and their
account. The gateway takes the account from the session, so they need only a
key or a bearer token — no `account_id`. Sync and async clients have the same
methods. Tests: `tests/hub/test_account_me.py`.

The phone (E.164 format, `+` and the country code; an empty value clears it)
is the number "Account users" SMS campaigns send to (see
[sms.md](./sms.md#choosing-who-a-campaign-goes-to)):

```python
norbix.hub.account.update_my_account_user_phone(phone="+37060000000")
me = norbix.hub.account.get_my_account_user_profile()
print(me["item"]["generalInfo"]["phone"])
```

The e-mail preferences are two switches — `gettingStartedTips` (the
onboarding e-mails) and `newsAndOffers`; `alwaysSent` lists the e-mails that
always go out. Send only the switch you change; a field left out keeps its
value:

```python
norbix.hub.account.update_my_email_preferences(newsAndOffers=False)
prefs = norbix.hub.account.get_my_email_preferences()["item"]
```

The team list pages with flat fields — `pageSize` (default 20),
`startingAfter`, `endingBefore` — and `projectId` (without
`includeAccountOwner`) narrows it to one project's collaborators:

```python
team = norbix.hub.account.get_account_collaborators(projectId="proj_123", pageSize=50)
```

`get_team_member(member_id)` reads one team member (`usr_…`, from the team
list): display name, full name, e-mail, phone, account roles (with the
environments and projects each applies to) and their push devices. The
answer's `item` holds them:

```python
member = norbix.hub.account.get_team_member("usr_123")["item"]
```

## Subscription, bundles and Flex clusters

The Managed Service is sold as three bundles — `Starter`, `Growth`, `Scale` —
paid `Monthly` or `Annual`. Each bundle has a limit of enabled projects.
Sync and async clients have the same methods. Tests:
`tests/hub/test_account_bundles_flex.py`.

- `get_managed_service_bundles()` lists the bundles: `bundle`, `projectCap`
  (the project limit) and the `monthly` and `annual` price. `amount` is in
  minor units (cents), `currency` is lower case (`"usd"`).
- `create_stripe_checkout_session(...)` for the Managed Service needs `bundle`
  and `billingPeriod`. The gateway no longer reads `projectCap`.
- `change_managed_service_bundle(bundle=..., billingPeriod=...)` moves the
  account to another bundle or billing period. The gateway refuses with
  `CM-ERRORS-ACCOUNT-023` when the account has more enabled projects than the
  new bundle allows.
- `get_account_status()` also returns `bundle`, `billingPeriod`, `isTrial`,
  `renewsOn` and `enabledProjects`.
- `create_stripe_checkout_session(...)` also takes an optional `discountCode`;
  see [Discount codes](#discount-codes).
- `get_account_status()` also returns `discount` (the discount on the
  subscription, empty when there is none).

```python
bundles = norbix.hub.account.get_managed_service_bundles()["bundles"]

checkout = norbix.hub.account.create_stripe_checkout_session(
    subscriptionType="ManagedService", bundle="Starter", billingPeriod="Monthly"
)

norbix.hub.account.change_managed_service_bundle(bundle="Growth", billingPeriod="Annual")
```

`get_flex_clusters()` lists the account's Norbix-managed Atlas clusters. Each
cluster has `id`, `displayName`, `atlasClusterName`, `norbixRegionCode`,
`tierCode` (`FLEX`, `M10` … `M40`), `nextTierCode` (the next upgrade step,
empty when there is none), `topTierCode` (the highest tier the plan allows), `status` (`Empty`, `Provisioning`, `Active`,
`Failed`), its `databases` (project, environment, integration), its `usage`
and `nearLimits`. `canCreateNew` says whether the account can add a cluster;
when it cannot, `cannotCreateReason` is `TrialOneCluster` or
`ClusterLimitReached`. `upgrade_flex_cluster(id, tierCode=...)` queues the
upgrade of one cluster by one step on the ladder FLEX → M10 → M20 → M30 → M40,
within the plan (trial: FLEX only · Starter: up to M20 · Growth: up to M30 ·
Scale: up to M40); send the cluster's `nextTierCode`.

```python
answer = norbix.hub.account.get_flex_clusters()
cluster = answer["clusters"][0]
if cluster.get("nextTierCode"):
    norbix.hub.account.upgrade_flex_cluster(cluster["id"], tierCode=cluster["nextTierCode"])
```

To put a new managed database on a cluster that already exists, send its id
as `flexClusterId` when you save the integration; see
[database.md](./database.md#database-integrations-per-environment).

### Discount codes

A discount code lowers the price of the Managed Service bundle. Sync and async
clients have the same methods. Tests:
`tests/hub/test_account_bundle_discounts.py`.

- `check_bundle_discount(code=..., bundle=..., billingPeriod=...)` checks a
  code without using it; `bundle` and `billingPeriod` are optional. It answers
  `{"discount": {...}}` with `code`, `percentOff`, `amountOff` (minor units),
  `currency`, `months` (`None` = forever) and `endsAt`.
- `apply_bundle_discount(code=...)` puts the code on the account's
  subscription, which changes what the account pays. With no subscription
  the gateway answers `CM-ERRORS-PROJECTS-039`.
- `create_stripe_checkout_session(..., discountCode=...)` uses a code at
  checkout.

A refused code is a `ValidationError` (HTTP 400) with `error_code`
`CM-ERRORS-ACCOUNT-027`; `context["reason"]` is one of `not_found`,
`not_started`, `expired`, `not_for_bundle`, `monthly_only`,
`wrong_billing_period`, `already_has_discount`, `already_used`.

```python
from norbix_python import ValidationError

try:
    offer = norbix.hub.account.check_bundle_discount(
        code="LAUNCH20", bundle="Growth", billingPeriod="Monthly"
    )["discount"]
    norbix.hub.account.apply_bundle_discount(code="LAUNCH20")
except ValidationError as err:
    if err.error_code == "CM-ERRORS-ACCOUNT-027":
        print("Code refused:", err.context.get("reason"))
```

### Trial limits

Before opening a checkout, ask whether a free Managed Service trial can start
in a region now. Sync and async clients have the same methods. Tests:
`tests/hub/test_account_trial_limits.py`.

- `get_trial_availability(region=...)` answers `limitsOn`, `region`,
  `trialsOpen`, `waitlistOpen`, `onWaitlist` and `refusal`; `region` is
  optional and goes in the query string.
  - `limitsOn` false: this installation has no trial limits; start the trial
    as before.
  - `trialsOpen` false: the region's trials are full. Offer to buy now
    without a trial (checkout with `withoutTrial=True`), or to join the
    waiting list when `waitlistOpen` is true.
  - `onWaitlist`: the owner email is already on the list.
  - `refusal`: why this account's trial was refused after checkout
    (`CardAlreadyHadTrial`), or empty.
- `join_trial_waitlist(region=..., consent=True, consentVersion=...)` puts the
  account owner's email on the trial waiting list for a region. `consent`
  must be true; `consentVersion` names the consent text shown. When a slot
  frees, Norbix emails an invitation link that is valid for a few days. It
  answers `status` (`added`, `alreadyListed` or `alreadyCustomer`; an email
  that already had a trial or pays is never added) and a `message` you can
  show as is.
- `create_stripe_checkout_session(...)` also takes `region`, `withoutTrial`
  and `trialInvite`. A trial checkout in a full region fails with
  `CM-ERRORS-ACCOUNT-040`. The invitation token from the waiting-list email
  goes in `trialInvite` and starts the trial once even when the region is
  full; an expired invitation, or someone else's, fails with
  `CM-ERRORS-ACCOUNT-042`.

`join_trial_waitlist` errors: `CM-ERRORS-ACCOUNT-044` when the list is
switched off, `CM-ERRORS-ACCOUNT-043` for an unknown region, and a validation
error when `consent` is not true.

The gateway route `POST /account/trial-waitlist/intake` gets no method: only
the Norbix website's server calls it, with a shared key header.

```python
from norbix_python import ValidationError

seen = norbix.hub.account.get_trial_availability(region="nb-eu-germany")
if not seen["limitsOn"] or seen["trialsOpen"]:
    norbix.hub.account.create_stripe_checkout_session(
        subscriptionType="ManagedService", bundle="Starter",
        billingPeriod="Monthly", region="nb-eu-germany",
    )
elif seen["waitlistOpen"] and not seen["onWaitlist"]:
    joined = norbix.hub.account.join_trial_waitlist(
        region="nb-eu-germany", consent=True, consentVersion="2026-11"
    )
    print(joined["message"])
```

## The developer MCP endpoint

`mcp`, `mcp_stream` and `mcp_end_session` speak MCP Streamable HTTP
(revision 2025-11-25). They give back `{"status", "sessionId", "body", "events"}`:
`sessionId` is read from the `Mcp-Session-Id` answer header of `initialize`
and must be passed as `session_id` on every later call; `body` is the JSON-RPC
answer; `events` holds the messages of an SSE answer (a streamed `tools/call`,
or the `mcp_stream` server stream). `mcp_stream` does not stream: it returns
when the server closes the stream or `timeout` runs out.

```python
init = norbix.hub.account.mcp({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                               "params": {"protocolVersion": "2025-11-25", "capabilities": {},
                                          "clientInfo": {"name": "my-agent", "version": "1.0"}}})
sid = init["sessionId"]
norbix.hub.account.mcp({"jsonrpc": "2.0", "method": "notifications/initialized"}, session_id=sid)
tools = norbix.hub.account.mcp({"jsonrpc": "2.0", "id": 2, "method": "tools/list"}, session_id=sid)
norbix.hub.account.mcp_end_session(sid)
```

An AI service user key (`nbsu_…`, from `create_ai_service_user` or
`rotate_ai_service_user_key`) works as the client's `api_key` / `bearer_token`
and narrows the tools the agent sees to the service user's scope.

## AI tools

The AI tool inventory on the Hub, for an account user or service user — the
tools an external agent can call. There is no developer chat in Cloud:
developers connect their own AI tool over MCP (see
[The developer MCP endpoint](#the-developer-mcp-endpoint)), and the product chat is the
end-user chat on the API host (`norbix.api.ai`). Tests:
`tests/hub/test_ai_cluster_routes.py`.

`get_ai_tools` lists the tools (shaped like MCP `tools/list`); `toolset` narrows
it. `invoke_ai_tool` sends `argumentsJson`, the arguments as a JSON object
string, and runs the tool under the caller's identity; the env comes from an
`env` argument, then the `norbix-env` header, and a PROD write needs
`"env": "PROD"` in the arguments.

| Method | Verb | Path | Scope |
| --- | --- | --- | --- |
| `get_ai_tools` | `GET` | `/{version}/account/ai/tools` | `project` |
| `invoke_ai_tool` | `POST` | `/{version}/account/ai/tools/{ToolName}` | `project` |

```python
tools = norbix.hub.account.get_ai_tools(toolset="ai:database-read")
result = norbix.hub.account.invoke_ai_tool("get_schemas", argumentsJson='{"take":5}')
```

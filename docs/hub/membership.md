# HUB · Membership

Access with `norbix.hub.membership`.

| Method | Verb | Path | Scope |
| --- | --- | --- | --- |
| `delete_membership_trigger` | `DELETE` | `/{version}/membership/triggers/{triggerId}` | `project` |
| `disable_membership_trigger` | `PATCH` | `/{version}/membership/triggers/{triggerId}/disable` | `project` |
| `enable_membership_trigger` | `PATCH` | `/{version}/membership/triggers/{triggerId}/enable` | `project` |
| `get_membership_trigger` | `GET` | `/{version}/membership/triggers/{id}` | `project` |
| `get_membership_triggers` | `GET` | `/{version}/membership/triggers` | `project` |
| `get_membership_trigger_event_values` | `GET` | `/{version}/membership/triggers/event-values` | `project` |
| `get_execution_identities` | `GET` | `/{version}/membership/execution-identities` | `project` |
| `create_execution_identity` | `POST` | `/{version}/membership/execution-identities` | `project` |
| `save_membership_trigger` | `POST` | `/{version}/membership/triggers` | `project` |
| `create_role` | `POST` | `/{version}/membership/roles` | `project` |
| `delete_role` | `DELETE` | `/{version}/membership/roles` | `project` |
| `get_role` | `GET` | `/{version}/membership/roles/{Id}` | `project` |
| `get_roles` | `GET` | `/{version}/membership/roles` | `project` |
| `update_role_policies` | `PATCH` | `/{version}/membership/roles` | `project` |
| `create_policy` | `POST` | `/{version}/membership/policies` | `project` |
| `delete_policy` | `DELETE` | `/{version}/membership/policies` | `project` |
| `get_policy` | `GET` | `/{version}/membership/policies/{Id}` | `project` |
| `get_policies` | `GET` | `/{version}/membership/policies` | `project` |
| `update_policy` | `PUT` | `/{version}/membership/policies` | `project` |
| `delete_membership_integration` | `DELETE` | `/{version}/membership/integrations/{Id}` | `project` |
| `disable_membership_integration` | `PUT` | `/{version}/membership/integrations/{Id}/disable` | `project` |
| `enable_membership_integration` | `PUT` | `/{version}/membership/integrations/{Id}/enable` | `project` |
| `get_membership_integration` | `GET` | `/{version}/membership/integrations/{id}` | `project` |
| `get_membership_integrations` | `GET` | `/{version}/membership/integrations` | `project` |
| `save_membership_integration` | `POST` | `/{version}/membership/integrations` | `project` |
| `get_passkey_settings` | `GET` | `/{version}/membership/passkey/settings` | `project` |
| `save_passkey_settings` | `POST` | `/{version}/membership/passkey/settings` | `project` |
| `create_contact` | `POST` | `/{version}/membership/users` | `project` |
| `get_all_contacts` | `GET` | `/{version}/membership/users` | `project` |
| `get_contact` | `GET` | `/{version}/membership/users/{contactId}` | `project` |
| `delete_contact` | `DELETE` | `/{version}/membership/users/{contactId}` | `project` |
| `merge_contacts` | `POST` | `/{version}/membership/users/merge` | `project` |
| `add_contact_identity` | `POST` | `/{version}/membership/users/{contactId}/identities` | `project` |
| `remove_contact_identity` | `DELETE` | `/{version}/membership/users/{contactId}/identities/{authId}` | `project` |
| `promote_contact_identity` | `POST` | `/{version}/membership/users/{contactId}/identities/{authId}/promote` | `project` |
| `update_authentication_settings` | `PUT` | `/{version}/membership/authentication` | `project` |
| `update_app_return_urls` | `PUT` | `/{version}/membership/authentication/app-return-urls` | `project` |
| `update_password_complexity` | `PUT` | `/{version}/membership/authorization/password-complexity` | `project` |
| `import_users` | `POST` | `/{version}/membership/users/import` | `project` |
| `repair_login_project_ids` | `POST` | `/{version}/membership/users/repair-logins` | `project` |
| `get_authentication_settings` | `GET` | `/{version}/membership/authentication` | `project` |
| `get_authorization_settings` | `GET` | `/{version}/membership/authorization` | `project` |
| `get_membership_email_bindings` | `GET` | `/{version}/membership/settings/email-bindings` | `project` |
| `update_authorization_settings` | `PUT` | `/{version}/membership/authorization` | `project` |
| `list_service_user_api_keys` | `GET` | `/{version}/membership/users/{Id}/api-keys` | `project` |
| `issue_service_user_api_key` | `POST` | `/{version}/membership/users/{Id}/api-keys` | `project` |
| `delete_service_user_api_key` | `DELETE` | `/{version}/membership/users/{Id}/api-keys/{KeyId}` | `project` |
| `repair_contact_roles` | `POST` | `/{version}/membership/users/repair-roles` | `project` |
| `update_contact` | `PATCH` | `/{version}/membership/users/{contactId}` | `project` |
| `clear_contact_bounce` | `POST` | `/{version}/membership/users/{contactId}/marketing-state/{channel}/clear-bounce` | `project` |
| `get_user_ai_plan` | `GET` | `/{version}/membership/users/{userId}/ai-plan` | `project` |

## Social sign-in settings

- `update_app_return_urls(urls=["myapp://auth/callback"])` replaces the app
  return addresses a social sign-in may come back to (besides the allowed
  origins). Full replacement, exact match: read the list first from
  `get_authentication_settings()` → `result.appReturnUrls`. A bad address is
  `CM-ERRORS-MEMBERSHIP-062`.
- `save_membership_integration(...)` for Google takes `nativeClientIds` — the
  iOS / Android OAuth client ids of your phone apps, so their ID tokens are
  accepted by `api.membership.sign_in_with_id_token`. The read gives them back.
- There are no OAuth modes: `oAuthModes` is gone from every integration save
  and read. The integration read's `callbackUrl` is the Admin Portal address
  when the environment has one, else the project host address.

## Service-user API keys

`issue_service_user_api_key(user_id, name="ci", scopes=["database:read"], expiresInDays=30)`
issues a key for a service user; the key text is in the answer once. `list_service_user_api_keys(user_id)`
lists the keys (without their text) and `delete_service_user_api_key(user_id, key_id)` deletes one.

## Contacts on both hosts

The contact routes (`/membership/users…`) are served by the Hub and by the API host. The same methods
live on `norbix.hub.membership` and `norbix.api.membership`; a project API key calls the API host.
`import_users` and `repair_login_project_ids` are Hub only.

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

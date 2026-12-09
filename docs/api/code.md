# API · Code — Workflows (beta) and Marketplace functions

Access with `norbix.api.code` (or `NorbixApi(...).code`; the same methods,
awaited, on `AsyncNorbix`). Workflows are in beta; bugs may occur. The last
row calls an installed Marketplace function as the signed-in project user —
see [Marketplace functions](#marketplace-functions).

An app user (project-user login) reads the workflow runs that wait on them
and answers them; an app's backend starts runs and reads, retries and stops
them on the same host (the last seven rows). The team's view of the same routes, and every other
workflow route, is on [HUB · Code](../hub/code.md#workflows-beta).

| Method | Verb | Path | Scope | Parameters go in |
| --- | --- | --- | --- | --- |
| `get_code_workflow_waiting_runs` | `GET` | `/{version}/code/workflows/runs` | `project` | query: `status?`, `waitingKind?`, `assignee?` (absent = `me` for an app user), `workflowId?`, `key?`, `pageSize`, `startingAfter`, `endingBefore` |
| `resume_code_workflow_run` | `POST` | `/{version}/code/workflows/runs/{RunId}/resume` | `project` | path: `run_id`; JSON body: `stepId?`, `decision?` (`"approved"` / `"rejected"`), `payload?` |
| `open_code_workflow_resume_link` | `GET` | `/{version}/code/workflows/resume/{Token}` | `optional` | path: `token` (checks the link, changes nothing) |
| `use_code_workflow_resume_link` | `POST` | `/{version}/code/workflows/resume/{Token}` | `optional` | path: `token` (answers the link) |
| `invoke_code_workflow` | `POST` | `/{version}/code/workflows/{Id}/invoke` | `project` | path: `id`; JSON body: `payload?`, `waitSeconds?` (0–30), `runVersion?` |
| `get_code_workflow_runs` | `GET` | `/{version}/code/workflows/{Id}/runs` | `project` | path: `id`; query: `status?`, `from?`, `to?`, `workflowVersion?`, `pageSize`, `startingAfter`, `endingBefore` |
| `get_code_workflow_run` | `GET` | `/{version}/code/workflows/runs/{RunId}` | `project` | path: `run_id` |
| `get_code_workflow_run_logs` | `GET` | `/{version}/code/workflows/runs/{RunId}/logs` | `project` | path: `run_id`; query: `stepId?`, `level?`, `pageSize`, `startingAfter`, `endingBefore` |
| `resume_code_workflow_run_by_key` | `POST` | `/{version}/code/workflows/{Id}/resume` | `project` | path: `id`; JSON body: `key`, `stepId?`, `decision?`, `payload?` |
| `retry_code_workflow_run_step` | `POST` | `/{version}/code/workflows/runs/{RunId}/retry` | `project` | path: `run_id`; JSON body: `stepId?` |
| `cancel_code_workflow_run` | `POST` | `/{version}/code/workflows/runs/{RunId}/cancel` | `project` | path: `run_id`; JSON body: `reason?` |
| `invoke_marketplace_function` | `POST` | `/{version}/code/marketplace/functions/{FunctionViewId}/invoke` | `project` | path: `function_view_id`; JSON body: `payload` |

The two resume-link routes need no session: the signed token in the link is
the key, so a client with no credentials can call them. Auth is still sent
when the client has a token.

```python
inbox = norbix.api.code.get_code_workflow_waiting_runs(waitingKind="approval")
for row in inbox["list"]["items"]:
    norbix.api.code.resume_code_workflow_run(row["runId"], decision="approved")

link = norbix.api.code.open_code_workflow_resume_link(token)   # what the link would do
done = norbix.api.code.use_code_workflow_resume_link(token)    # answer it
```

## Marketplace functions

`invoke_marketplace_function` calls an installed Marketplace function by its
`func_…` id (the function's id in this environment) and answers in the same
request: `{"isSuccess", "output", "vendorRequestId"}`. A signed-in project
user may call it when one of their roles holds `marketplace:execute` on the
function (or on its connection) — for example the connection's "Functions
only" package. The team's twin is `norbix.hub.code.invoke_marketplace_function`.

A built-in can limit how often one user calls it. Over the limit the call
raises `RateLimitError`: `http_status` 429, `error_code`
`CM-ERRORS-MARKETPLACE-055`, and `retry_after_seconds` from the `Retry-After`
header. The SDK never resends the POST, so the call is not paid twice.

```python
from norbix_python import RateLimitError

try:
    result = norbix.api.code.invoke_marketplace_function(
        "func_…",
        payload={"text": "house", "target": "lt"},
    )
    # result["output"] → {"translatedText": "namas", "detectedSourceLanguage": "en", "sourceLanguage": "en", "targetLanguage": "lt"}
except RateLimitError as e:
    if e.error_code == "CM-ERRORS-MARKETPLACE-055":
        ...  # this user's limit: try again in e.retry_after_seconds seconds
```

Every method, its verb, path, query and body are asserted in
`tests/api/test_code.py`, for the sync and the async client.
The 429 is asserted there too, sync and async.

from __future__ import annotations

import json
from typing import Any
from urllib.parse import urlparse

import httpx
import pytest

from norbix_python import Norbix

from ..helpers import make_client

"""The "Code call", "Workflow call" and "Webhook call" scheduler task bodies.

The task goes on the wire under ``task`` with the discriminator the gateway's
SchedulerTaskRequestJsonConverter reads (``CodeFunctionalCall``,
``WorkflowCall``, ``WebhookCall``) and the field names of
Hub.Scheduler/Tasks/Save.Code.cs, Save.Workflow.cs and Save.Webhook.cs. A
WebhookCall run's ``answer`` (Contracts/Scheduler/SchedulerTaskRunDto.cs) comes
back as sent. Twins: sdk-go TestSaveSchedulerTaskSendsCodeAndWorkflowTasks
(norbix/hub/scheduler_task_bodies_test.go), sdk-ts
tests/hub/scheduler-task-bodies.test.ts. Every call goes to a capture
transport, so nothing leaves the process.
"""

CODE_TASK: dict[str, Any] = {
    "type": "CodeFunctionalCall",
    "functionRef": {"integrationId": "int_lambda", "functionId": "nightly-report", "qualifier": "live"},
    "invocationType": "Async",
    "config": '{"source":"python"}',
}

WORKFLOW_TASK: dict[str, Any] = {
    "type": "WorkflowCall",
    "workflowRef": "wf_3kQ9mZ2vXc8LpR4wT7yH1n",
    "payload": {"source": "python"},
}


WEBHOOK_TASK: dict[str, Any] = {
    "type": "WebhookCall",
    "destinationId": "whd_7Hq2LmP9xVc4RtY8nB3kZ1",
    "payload": {"job": "cleanup"},
}


@pytest.mark.parametrize(
    "task",
    [CODE_TASK, WORKFLOW_TASK, WEBHOOK_TASK],
    ids=["CodeFunctionalCall", "WorkflowCall", "WebhookCall"],
)
def test_save_scheduler_task_sends_code_and_workflow_tasks(task: dict[str, Any]) -> None:
    client, transport = make_client()
    request = {
        "initiatorUserId": "usr_1",
        "name": "Nightly",
        "cron": "0 2 * * *",
        "isEnabled": True,
        "stopOnError": False,
        "task": task,
    }
    client.hub.scheduler.save_scheduler_task(**request)

    assert transport.last_request is not None
    url = urlparse(transport.last_request["url"])
    assert transport.last_request["method"] == "POST"
    assert url.path == "/v3/scheduler/tasks"
    assert url.query == ""
    assert json.loads(transport.last_request["body"]) == request


RUNS_WITH_ANSWER: dict[str, Any] = {
    "logsEnabled": True,
    "runs": [
        {
            "logId": "log_1",
            "atUtc": "2026-12-09T03:00:01Z",
            "atUnix": 1796785201,
            "outcome": "Fired",
            "answer": {
                "destinationId": "whd_7Hq2LmP9xVc4RtY8nB3kZ1",
                "statusCode": 202,
                "body": '{"received":true}',
                "try": 1,
                "delivered": True,
                "final": True,
                "durationMs": 84,
                "atUtc": "2026-12-09T03:00:01Z",
                "atUnix": 1796785201,
            },
        }
    ],
}


def test_get_scheduler_task_runs_reads_the_webhook_answer() -> None:
    def answer(request: httpx.Request) -> httpx.Response:
        assert request.method == "GET"
        assert urlparse(str(request.url)).path == "/v3/scheduler/tasks/tsk_1/runs"
        return httpx.Response(200, json=RUNS_WITH_ANSWER)

    client = Norbix(
        project_id="test-project",
        bearer_token="test-token",
        http_client=httpx.Client(transport=httpx.MockTransport(answer)),
    )
    runs = client.hub.scheduler.get_scheduler_task_runs(id="tsk_1")

    got = runs["runs"][0]["answer"]
    assert got["destinationId"] == "whd_7Hq2LmP9xVc4RtY8nB3kZ1"
    assert got["statusCode"] == 202
    assert got["body"] == '{"received":true}'
    assert json.loads(got["body"]) == {"received": True}
    assert got["try"] == 1
    assert got["delivered"] is True
    assert got["final"] is True
    assert "nextTryAtUnix" not in got

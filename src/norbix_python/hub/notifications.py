from __future__ import annotations

from typing import Any

from ..transport import AsyncTransport, Transport


class NotificationsModule:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def get_user_notification_preferences(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/user/preferences"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/user/preferences",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def update_user_notifications_preferences(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/user/preferences"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/user/preferences",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def disable_email(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/email/disable"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/disable",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_disable_dependencies(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/disable-dependencies

        Lists what depends on the Email module (campaigns, triggers) before you turn it off.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/disable-dependencies",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def enable_email(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/email/enable"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/enable",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def attach_file_to_template(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/templates/attachments"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/attachments",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def create_email_template(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/templates"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def delete_email_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/email/templates/{Id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/templates/{id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_templates(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/templates"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_mjml(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/templates/mjml"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/mjml",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_system_email_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/system-templates/{id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/system-templates/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_system_email_templates(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/system-templates"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/system-templates",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_template_available_tokens(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/templates/{id}/tokens"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/{id}/tokens",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def update_email_template(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/email/templates"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def delete_email_signature(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/email/signatures/{id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/signatures/{id}",
            method="DELETE",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_signature(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/signatures/{id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/signatures/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_signatures(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/signatures"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/signatures",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def save_email_signature(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/signatures"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/signatures",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_settings(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/settings"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/settings",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def update_email_click_tracking(
        self,
        *,
        enabled: bool,
        timeout: float | None = None,
        bearer_token: str | None = None,
        **request: Any,
    ) -> Any:
        """PATCH /{version}/notifications/email/settings/click-tracking

        Switches the project's email click ids on or off (off by default). When on,
        every web link of a marketing email gets ``?nblid=<id>``; clicks come back only
        from sites the project owns, through ``record_email_clicks``. The current value
        is the project's ``emailClickTracking``. ``enabled`` is always sent, ``False``
        included. Answers an empty response.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/settings/click-tracking",
            method="PATCH",
            path_params={},
            request={"enabled": enabled, **request},
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def record_email_clicks(
        self,
        clicks: list[dict[str, Any]],
        *,
        timeout: float | None = None,
        bearer_token: str | None = None,
        **request: Any,
    ) -> Any:
        """POST /{version}/notifications/email/clicks

        Records clicks handed back with their click ids. ``clicks`` is a list of 1 to
        500 dicts ``{"nblid", "url"?, "clickedAt"?, "userAgent"?}``; 0 or more than
        500 is ``CM-ERRORS-EMAILS-030``. Idempotent: the same click (nblid + url +
        clickedAt) again answers ``duplicate``. Answers ``{"recorded", "duplicates",
        "flagged", "rejected", "clicks": [{"index", "status", "reason"?, "flag"?,
        "flagReason"?, "campaignId"?, "notificationId"?, "linkIndex"?, "to"?}]}`` —
        status ``recorded`` | ``duplicate`` | ``rejected`` (reason ``not-valid`` |
        ``not-found`` | ``in-future``), flag ``suspected-scanner`` (flagReason
        ``user-agent`` | ``too-soon`` | ``burst``). A click id that is not valid is a
        rejected row, not an error.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/clicks",
            method="POST",
            path_params={},
            request={"clicks": clicks, **request},
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def confirm_email_integration_human_delivery(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/integrations/confirm-human-delivery"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations/confirm-human-delivery",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def check_email_integration_domain_health(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/integrations/domain-health

        Informational only: returns the SPF / DMARC / DKIM records found in DNS for the
        integration's sender domain (pass ``integrationId=...``). It never blocks the integration.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations/domain-health",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def delete_email_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/email/integrations/{Id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def disable_email_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/email/integrations/{Id}/disable"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations/{Id}/disable",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def enable_email_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/email/integrations/{Id}/enable"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations/{Id}/enable",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/integrations/{id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_integrations(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/integrations"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def save_email_integration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/integrations"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def set_emails_integration_as_default(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/email/integrations/{Id}/default"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations/{Id}/default",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def test_email_integration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/integrations/test"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations/test",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def archive_email_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/email/templates/{Id}/archive"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/{Id}/archive",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def clone_email_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/templates/{Id}/clone

        Answers the new copy's id: ``{"id": "..."}``.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/{Id}/clone",
            method="POST",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def un_archive_email_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/email/templates/{Id}/unarchive"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/{Id}/unarchive",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def delete_email_footer(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/email/footers/{id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/footers/{id}",
            method="DELETE",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_footer(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/footers/{id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/footers/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_footers(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/footers"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/footers",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def save_email_footer(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/footers"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/footers",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def create_email_campaign(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/campaigns"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def delete_email_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/email/campaigns/{Id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def stop_email_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/campaigns/{Id}/stop

        The campaign stops at its next batch; batches already sent stay sent.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns/{Id}/stop",
            method="POST",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def retry_failed_email_notifications(
        self,
        campaign_id: str,
        *,
        idempotency_key: str,
        notification_ids: list[str] | None = None,
        include_ambiguous: bool | None = None,
        categories: list[str] | None = None,
        database_integration_id: str | None = None,
        timeout: float | None = None,
        bearer_token: str | None = None,
        **request: Any,
    ) -> Any:
        """POST /{version}/notifications/email/campaigns/{Id}/retry-failed

        Sends the campaign's failed recipients again. Only recipients whose last
        attempt failed are selected; ``notification_ids`` narrows them to those
        rows, ``categories`` (``Transient`` | ``Permanent`` | ``Unknown``) to those
        failure kinds, and ``include_ambiguous=True`` also takes the rows whose
        provider answer never said whether the message went out — the answer then
        carries a ``warning`` that a duplicate may be sent. ``idempotency_key``
        (at most 64 characters) de-duplicates the request: the same key on the
        same campaign replays the first answer instead of selecting again.
        Answers ``{"retryRequestId", "selected", "skipped": {reason: count},
        "replayed", "warning"?}``. Unset options are not sent.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns/{Id}/retry-failed",
            method="POST",
            path_params={"Id": campaign_id},
            request={
                "idempotencyKey": idempotency_key,
                "notificationIds": notification_ids,
                "includeAmbiguous": include_ambiguous,
                "categories": categories,
                "databaseIntegrationId": database_integration_id,
                **request,
            },
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/campaigns/{id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_campaigns(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/campaigns"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_campaign_batches(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/campaigns/{id}/batches"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns/{id}/batches",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_campaign_batch_notification(self, id: str, batch_id: str, notification_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/campaigns/{id}/batches/{batchId}/{notificationId}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns/{id}/batches/{batchId}/{notificationId}",
            method="GET",
            path_params={"id": id, "batchId": batch_id, "notificationId": notification_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_campaign_batch_notifications(self, id: str, batch_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/campaigns/{id}/batches/{batchId}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns/{id}/batches/{batchId}",
            method="GET",
            path_params={"id": id, "batchId": batch_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_campaign_statistics(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/campaigns/{id}/stats"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns/{id}/stats",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def preview_email_notification(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/preview

        Opens with a signed link alone: pass ``hash=...`` and no credentials
        are needed. Auth is still sent when the client has a token.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/preview",
            method="GET",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_email_campaign_messages(self, campaign_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/emails/campaigns/{campaignId}/messages"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/emails/campaigns/{campaignId}/messages",
            method="GET",
            path_params={"campaignId": campaign_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def disable_push(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/push/disable"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/disable",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def enable_push(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/push/enable"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/enable",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_push_disable_dependencies(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/disable-dependencies"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/disable-dependencies",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def archive_push_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/push/templates/{Id}/archive"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates/{Id}/archive",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def clone_push_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/templates/{Id}/clone

        Answers the new copy's id: ``{"id": "..."}``.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates/{Id}/clone",
            method="POST",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def create_push_template(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/templates"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def delete_push_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/push/templates/{Id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_push_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/templates/{id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_push_templates(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/templates"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_push_message_content_tokens(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/templates/{id}/tokens"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates/{id}/tokens",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def un_archive_push_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/push/templates/{Id}/unarchive"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates/{Id}/unarchive",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def update_push_template(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/push/templates"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def render_push(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/templates/render"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates/render",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def confirm_push_integration_human_delivery(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/integrations/confirm-human-delivery"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations/confirm-human-delivery",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def delete_push_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/push/integrations/{Id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def disable_push_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/push/integrations/{Id}/disable"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations/{Id}/disable",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def enable_push_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/push/integrations/{Id}/enable"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations/{Id}/enable",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_push_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/integrations/{id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_push_integrations(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/integrations"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def save_push_integration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/integrations"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def set_push_integration_as_default(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/push/integrations/{Id}/default"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations/{Id}/default",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def test_push_integration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/integrations/test"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations/test",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def register_device(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/devices"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/devices",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_push_devices(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/devices

        Narrow the list with userId, deviceKey (the provider token),
        platform (ios, android, chrome, safari, expo) or integrationId (only
        the devices that push integration can deliver to).
        """
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/devices",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_push_device(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/devices/{id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/devices/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def delete_push_device(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/push/devices/{Id}

        Removes one registered device from whichever user holds it, so it gets
        no more push notifications (an admin route: the caller needs
        ``push:delete`` on ``push:device:all``). ``databaseIntegrationId`` is
        optional; the answer is empty.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/devices/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_all_contacts(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/users

        Deprecated: contacts moved to the membership routes. This method now
        calls the same route as ``client.hub.membership.get_all_contacts``.
        """
        return self._transport.send(
            target="hub",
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

        Deprecated: contacts moved to the membership routes. This method now
        calls the same route as ``client.hub.membership.create_contact``.
        """
        return self._transport.send(
            target="hub",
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

        Deprecated: contacts moved to the membership routes. This method now
        calls the same route as ``client.hub.membership.merge_contacts``.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/membership/users/merge",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def delete_contact(self, contact_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/membership/users/{contactId}

        Deprecated: contacts moved to the membership routes. This method now
        calls the same route as ``client.hub.membership.delete_contact``.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/membership/users/{contactId}",
            method="DELETE",
            path_params={"contactId": contact_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_contact(self, contact_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/users/{contactId}

        Deprecated: contacts moved to the membership routes. This method now
        calls the same route as ``client.hub.membership.get_contact``.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/membership/users/{contactId}",
            method="GET",
            path_params={"contactId": contact_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def add_contact_identity(self, contact_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{contactId}/identities

        Deprecated: contacts moved to the membership routes. This method now
        calls the same route as ``client.hub.membership.add_contact_identity``.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/membership/users/{contactId}/identities",
            method="POST",
            path_params={"contactId": contact_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def remove_contact_identity(self, contact_id: str, identity_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/membership/users/{contactId}/identities/{authId}

        Deprecated: contacts moved to the membership routes. This method now
        calls the same route as ``client.hub.membership.remove_contact_identity``.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/membership/users/{contactId}/identities/{authId}",
            method="DELETE",
            path_params={"contactId": contact_id, "authId": identity_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def promote_contact_identity(self, contact_id: str, identity_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{contactId}/identities/{authId}/promote

        Deprecated: contacts moved to the membership routes. This method now
        calls the same route as ``client.hub.membership.promote_contact_identity``.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/membership/users/{contactId}/identities/{authId}/promote",
            method="POST",
            path_params={"contactId": contact_id, "authId": identity_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def grant_contact_consent(self, contact_id: str, channel: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{contactId}/marketing-state/{channel}/consent

        Deprecated: served by the API, not the Hub. This method now calls the
        API route; prefer ``client.api.membership.grant_contact_consent``.
        """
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
        """POST /{version}/membership/users/{contactId}/marketing-state/{channel}/unsubscribe

        Deprecated: served by the API, not the Hub. This method now calls the
        API route; prefer ``client.api.membership.unsubscribe_contact``.
        """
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

    def razor_syntax_check(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/templates/razor-syntax-check"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/razor-syntax-check",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def save_email_validation_integration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/validation/integrations"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/validation/integrations",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def test_email_validation_integration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/validation/integrations/test"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/email/validation/integrations/test",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_push_campaigns(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/campaigns"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def create_push_campaign(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/campaigns"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_push_campaign_audience_count(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/campaigns/audience-count

        Counts the devices a campaign audience would reach before the campaign
        is created; nothing is sent. Pass the audience under ``campaign`` in the
        same shape ``create_push_campaign`` reads (``source`` plus that
        audience's own fields — the template and send options are ignored) and
        an optional ``databaseIntegrationId``. Answers ``{"result": {"devices",
        "recipients", "skippedUserIds", "isCapped"}}``.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/audience-count",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def delete_push_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/push/campaigns/{Id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def stop_push_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/campaigns/{Id}/stop"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{Id}/stop",
            method="POST",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def retry_failed_push_notifications(
        self,
        campaign_id: str,
        *,
        idempotency_key: str,
        notification_ids: list[str] | None = None,
        include_ambiguous: bool | None = None,
        categories: list[str] | None = None,
        database_integration_id: str | None = None,
        timeout: float | None = None,
        bearer_token: str | None = None,
        **request: Any,
    ) -> Any:
        """POST /{version}/notifications/push/campaigns/{Id}/retry-failed

        Sends the campaign's failed recipients again. Only recipients whose last
        attempt failed are selected; ``notification_ids`` narrows them to those
        rows, ``categories`` (``Transient`` | ``Permanent`` | ``Unknown``) to those
        failure kinds, and ``include_ambiguous=True`` also takes the rows whose
        provider answer never said whether the message went out — the answer then
        carries a ``warning`` that a duplicate may be sent. ``idempotency_key``
        (at most 64 characters) de-duplicates the request: the same key on the
        same campaign replays the first answer instead of selecting again.
        Answers ``{"retryRequestId", "selected", "skipped": {reason: count},
        "replayed", "warning"?}``. Unset options are not sent.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{Id}/retry-failed",
            method="POST",
            path_params={"Id": campaign_id},
            request={
                "idempotencyKey": idempotency_key,
                "notificationIds": notification_ids,
                "includeAmbiguous": include_ambiguous,
                "categories": categories,
                "databaseIntegrationId": database_integration_id,
                **request,
            },
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_push_campaign_messages(self, campaign_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/campaigns/{campaignId}/messages"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{campaignId}/messages",
            method="GET",
            path_params={"campaignId": campaign_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_push_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/campaigns/{id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_push_campaign_batches(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/campaigns/{id}/batches"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{id}/batches",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_push_campaign_batch_notifications(self, id: str, batch_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/campaigns/{id}/batches/{batchId}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{id}/batches/{batchId}",
            method="GET",
            path_params={"id": id, "batchId": batch_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_push_campaign_batch_notification(self, id: str, batch_id: str, notification_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/campaigns/{id}/batches/{batchId}/{notificationId}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{id}/batches/{batchId}/{notificationId}",
            method="GET",
            path_params={"id": id, "batchId": batch_id, "notificationId": notification_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_push_campaign_statistics(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/campaigns/{id}/stats"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{id}/stats",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def preview_push_notification(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/preview

        Opens with a signed link alone: pass ``hash=...`` and no credentials
        are needed. Auth is still sent when the client has a token.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/preview",
            method="GET",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_push_settings(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/settings"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/push/settings",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_sms_campaigns(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/campaigns"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def create_sms_campaign(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/sms/campaigns"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def stop_sms_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/sms/campaigns/{Id}/stop"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{Id}/stop",
            method="POST",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def retry_failed_sms_notifications(
        self,
        campaign_id: str,
        *,
        idempotency_key: str,
        notification_ids: list[str] | None = None,
        include_ambiguous: bool | None = None,
        categories: list[str] | None = None,
        database_integration_id: str | None = None,
        timeout: float | None = None,
        bearer_token: str | None = None,
        **request: Any,
    ) -> Any:
        """POST /{version}/notifications/sms/campaigns/{Id}/retry-failed

        Sends the campaign's failed recipients again. Only recipients whose last
        attempt failed are selected; ``notification_ids`` narrows them to those
        rows, ``categories`` (``Transient`` | ``Permanent`` | ``Unknown``) to those
        failure kinds, and ``include_ambiguous=True`` also takes the rows whose
        provider answer never said whether the message went out — the answer then
        carries a ``warning`` that a duplicate may be sent. ``idempotency_key``
        (at most 64 characters) de-duplicates the request: the same key on the
        same campaign replays the first answer instead of selecting again.
        Answers ``{"retryRequestId", "selected", "skipped": {reason: count},
        "replayed", "warning"?}``. Unset options are not sent.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{Id}/retry-failed",
            method="POST",
            path_params={"Id": campaign_id},
            request={
                "idempotencyKey": idempotency_key,
                "notificationIds": notification_ids,
                "includeAmbiguous": include_ambiguous,
                "categories": categories,
                "databaseIntegrationId": database_integration_id,
                **request,
            },
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_sms_campaign_messages(self, campaign_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/campaigns/{campaignId}/messages"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{campaignId}/messages",
            method="GET",
            path_params={"campaignId": campaign_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def delete_sms_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/sms/campaigns/{id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{id}",
            method="DELETE",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_sms_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/campaigns/{id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_sms_campaign_batches(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/campaigns/{id}/batches"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{id}/batches",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_sms_campaign_batch_notifications(self, id: str, batch_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/campaigns/{id}/batches/{batchId}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{id}/batches/{batchId}",
            method="GET",
            path_params={"id": id, "batchId": batch_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_sms_campaign_batch_notification(self, id: str, batch_id: str, notification_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/campaigns/{id}/batches/{batchId}/{notificationId}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{id}/batches/{batchId}/{notificationId}",
            method="GET",
            path_params={"id": id, "batchId": batch_id, "notificationId": notification_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_sms_campaign_statistics(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/campaigns/{id}/stats"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{id}/stats",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def disable_sms(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/sms/disable"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/disable",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_sms_disable_dependencies(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/disable-dependencies"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/disable-dependencies",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def enable_sms(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/sms/enable"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/enable",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_sms_integrations(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/integrations"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def save_sms_integration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/sms/integrations"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def confirm_sms_integration_human_delivery(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/sms/integrations/confirm-human-delivery"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations/confirm-human-delivery",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def test_sms_integration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/sms/integrations/test"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations/test",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def delete_sms_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/sms/integrations/{Id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def set_sms_integration_as_default(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/sms/integrations/{Id}/default"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations/{Id}/default",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def disable_sms_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/sms/integrations/{Id}/disable"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations/{Id}/disable",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def enable_sms_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/sms/integrations/{Id}/enable"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations/{Id}/enable",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_sms_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/integrations/{id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def preview_sms_notification(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/preview

        Opens with a signed link alone: pass ``hash=...`` and no credentials
        are needed. Auth is still sent when the client has a token.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/preview",
            method="GET",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_sms_settings(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/settings"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/settings",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_sms_templates(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/templates"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def create_sms_template(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/sms/templates"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def update_sms_template(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/sms/templates"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def render_sms(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/sms/templates/render"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates/render",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def delete_sms_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/sms/templates/{Id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def archive_sms_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/sms/templates/{Id}/archive"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates/{Id}/archive",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def clone_sms_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/sms/templates/{Id}/clone

        Answers the new copy's id: ``{"id": "..."}``.
        """
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates/{Id}/clone",
            method="POST",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def un_archive_sms_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/sms/templates/{Id}/unarchive"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates/{Id}/unarchive",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_sms_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/templates/{id}"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    def get_sms_message_content_tokens(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/templates/{id}/tokens"""
        return self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates/{id}/tokens",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )


class AsyncNotificationsModule:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def get_user_notification_preferences(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/user/preferences"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/user/preferences",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def update_user_notifications_preferences(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/user/preferences"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/user/preferences",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def disable_email(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/email/disable"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/disable",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_disable_dependencies(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/disable-dependencies

        Lists what depends on the Email module (campaigns, triggers) before you turn it off.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/disable-dependencies",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def enable_email(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/email/enable"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/enable",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def attach_file_to_template(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/templates/attachments"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/attachments",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def create_email_template(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/templates"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def delete_email_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/email/templates/{Id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/templates/{id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_templates(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/templates"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_mjml(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/templates/mjml"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/mjml",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_system_email_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/system-templates/{id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/system-templates/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_system_email_templates(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/system-templates"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/system-templates",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_template_available_tokens(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/templates/{id}/tokens"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/{id}/tokens",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def update_email_template(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/email/templates"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def delete_email_signature(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/email/signatures/{id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/signatures/{id}",
            method="DELETE",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_signature(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/signatures/{id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/signatures/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_signatures(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/signatures"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/signatures",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def save_email_signature(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/signatures"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/signatures",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_settings(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/settings"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/settings",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def update_email_click_tracking(
        self,
        *,
        enabled: bool,
        timeout: float | None = None,
        bearer_token: str | None = None,
        **request: Any,
    ) -> Any:
        """PATCH /{version}/notifications/email/settings/click-tracking

        Switches the project's email click ids on or off (off by default). When on,
        every web link of a marketing email gets ``?nblid=<id>``; clicks come back only
        from sites the project owns, through ``record_email_clicks``. The current value
        is the project's ``emailClickTracking``. ``enabled`` is always sent, ``False``
        included. Answers an empty response.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/settings/click-tracking",
            method="PATCH",
            path_params={},
            request={"enabled": enabled, **request},
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def record_email_clicks(
        self,
        clicks: list[dict[str, Any]],
        *,
        timeout: float | None = None,
        bearer_token: str | None = None,
        **request: Any,
    ) -> Any:
        """POST /{version}/notifications/email/clicks

        Records clicks handed back with their click ids. ``clicks`` is a list of 1 to
        500 dicts ``{"nblid", "url"?, "clickedAt"?, "userAgent"?}``; 0 or more than
        500 is ``CM-ERRORS-EMAILS-030``. Idempotent: the same click (nblid + url +
        clickedAt) again answers ``duplicate``. Answers ``{"recorded", "duplicates",
        "flagged", "rejected", "clicks": [{"index", "status", "reason"?, "flag"?,
        "flagReason"?, "campaignId"?, "notificationId"?, "linkIndex"?, "to"?}]}`` —
        status ``recorded`` | ``duplicate`` | ``rejected`` (reason ``not-valid`` |
        ``not-found`` | ``in-future``), flag ``suspected-scanner`` (flagReason
        ``user-agent`` | ``too-soon`` | ``burst``). A click id that is not valid is a
        rejected row, not an error.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/clicks",
            method="POST",
            path_params={},
            request={"clicks": clicks, **request},
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def confirm_email_integration_human_delivery(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/integrations/confirm-human-delivery"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations/confirm-human-delivery",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def check_email_integration_domain_health(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/integrations/domain-health

        Informational only: returns the SPF / DMARC / DKIM records found in DNS for the
        integration's sender domain (pass ``integrationId=...``). It never blocks the integration.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations/domain-health",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def delete_email_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/email/integrations/{Id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def disable_email_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/email/integrations/{Id}/disable"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations/{Id}/disable",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def enable_email_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/email/integrations/{Id}/enable"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations/{Id}/enable",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/integrations/{id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_integrations(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/integrations"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def save_email_integration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/integrations"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def set_emails_integration_as_default(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/email/integrations/{Id}/default"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations/{Id}/default",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def test_email_integration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/integrations/test"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/integrations/test",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def archive_email_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/email/templates/{Id}/archive"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/{Id}/archive",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def clone_email_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/templates/{Id}/clone

        Answers the new copy's id: ``{"id": "..."}``.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/{Id}/clone",
            method="POST",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def un_archive_email_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/email/templates/{Id}/unarchive"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/{Id}/unarchive",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def delete_email_footer(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/email/footers/{id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/footers/{id}",
            method="DELETE",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_footer(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/footers/{id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/footers/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_footers(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/footers"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/footers",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def save_email_footer(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/footers"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/footers",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def create_email_campaign(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/campaigns"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def delete_email_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/email/campaigns/{Id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def stop_email_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/campaigns/{Id}/stop

        The campaign stops at its next batch; batches already sent stay sent.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns/{Id}/stop",
            method="POST",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def retry_failed_email_notifications(
        self,
        campaign_id: str,
        *,
        idempotency_key: str,
        notification_ids: list[str] | None = None,
        include_ambiguous: bool | None = None,
        categories: list[str] | None = None,
        database_integration_id: str | None = None,
        timeout: float | None = None,
        bearer_token: str | None = None,
        **request: Any,
    ) -> Any:
        """POST /{version}/notifications/email/campaigns/{Id}/retry-failed

        Sends the campaign's failed recipients again. Only recipients whose last
        attempt failed are selected; ``notification_ids`` narrows them to those
        rows, ``categories`` (``Transient`` | ``Permanent`` | ``Unknown``) to those
        failure kinds, and ``include_ambiguous=True`` also takes the rows whose
        provider answer never said whether the message went out — the answer then
        carries a ``warning`` that a duplicate may be sent. ``idempotency_key``
        (at most 64 characters) de-duplicates the request: the same key on the
        same campaign replays the first answer instead of selecting again.
        Answers ``{"retryRequestId", "selected", "skipped": {reason: count},
        "replayed", "warning"?}``. Unset options are not sent.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns/{Id}/retry-failed",
            method="POST",
            path_params={"Id": campaign_id},
            request={
                "idempotencyKey": idempotency_key,
                "notificationIds": notification_ids,
                "includeAmbiguous": include_ambiguous,
                "categories": categories,
                "databaseIntegrationId": database_integration_id,
                **request,
            },
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/campaigns/{id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_campaigns(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/campaigns"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_campaign_batches(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/campaigns/{id}/batches"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns/{id}/batches",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_campaign_batch_notification(self, id: str, batch_id: str, notification_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/campaigns/{id}/batches/{batchId}/{notificationId}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns/{id}/batches/{batchId}/{notificationId}",
            method="GET",
            path_params={"id": id, "batchId": batch_id, "notificationId": notification_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_campaign_batch_notifications(self, id: str, batch_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/campaigns/{id}/batches/{batchId}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns/{id}/batches/{batchId}",
            method="GET",
            path_params={"id": id, "batchId": batch_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_campaign_statistics(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/campaigns/{id}/stats"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/campaigns/{id}/stats",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def preview_email_notification(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/email/preview

        Opens with a signed link alone: pass ``hash=...`` and no credentials
        are needed. Auth is still sent when the client has a token.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/preview",
            method="GET",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_email_campaign_messages(self, campaign_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/emails/campaigns/{campaignId}/messages"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/emails/campaigns/{campaignId}/messages",
            method="GET",
            path_params={"campaignId": campaign_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def disable_push(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/push/disable"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/disable",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def enable_push(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/push/enable"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/enable",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_push_disable_dependencies(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/disable-dependencies"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/disable-dependencies",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def archive_push_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/push/templates/{Id}/archive"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates/{Id}/archive",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def clone_push_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/templates/{Id}/clone

        Answers the new copy's id: ``{"id": "..."}``.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates/{Id}/clone",
            method="POST",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def create_push_template(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/templates"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def delete_push_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/push/templates/{Id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_push_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/templates/{id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_push_templates(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/templates"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_push_message_content_tokens(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/templates/{id}/tokens"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates/{id}/tokens",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def un_archive_push_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/push/templates/{Id}/unarchive"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates/{Id}/unarchive",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def update_push_template(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/push/templates"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def render_push(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/templates/render"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/templates/render",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def confirm_push_integration_human_delivery(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/integrations/confirm-human-delivery"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations/confirm-human-delivery",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def delete_push_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/push/integrations/{Id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def disable_push_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/push/integrations/{Id}/disable"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations/{Id}/disable",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def enable_push_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/push/integrations/{Id}/enable"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations/{Id}/enable",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_push_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/integrations/{id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_push_integrations(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/integrations"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def save_push_integration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/integrations"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def set_push_integration_as_default(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/push/integrations/{Id}/default"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations/{Id}/default",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def test_push_integration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/integrations/test"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/integrations/test",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def register_device(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/devices"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/devices",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_push_devices(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/devices

        Narrow the list with userId, deviceKey (the provider token),
        platform (ios, android, chrome, safari, expo) or integrationId (only
        the devices that push integration can deliver to).
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/devices",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_push_device(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/devices/{id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/devices/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def delete_push_device(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/push/devices/{Id}

        Removes one registered device from whichever user holds it, so it gets
        no more push notifications (an admin route: the caller needs
        ``push:delete`` on ``push:device:all``). ``databaseIntegrationId`` is
        optional; the answer is empty.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/devices/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_all_contacts(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/users

        Deprecated: contacts moved to the membership routes. This method now
        calls the same route as ``client.hub.membership.get_all_contacts``.
        """
        return await self._transport.send(
            target="hub",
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

        Deprecated: contacts moved to the membership routes. This method now
        calls the same route as ``client.hub.membership.create_contact``.
        """
        return await self._transport.send(
            target="hub",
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

        Deprecated: contacts moved to the membership routes. This method now
        calls the same route as ``client.hub.membership.merge_contacts``.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/membership/users/merge",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def delete_contact(self, contact_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/membership/users/{contactId}

        Deprecated: contacts moved to the membership routes. This method now
        calls the same route as ``client.hub.membership.delete_contact``.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/membership/users/{contactId}",
            method="DELETE",
            path_params={"contactId": contact_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_contact(self, contact_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/membership/users/{contactId}

        Deprecated: contacts moved to the membership routes. This method now
        calls the same route as ``client.hub.membership.get_contact``.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/membership/users/{contactId}",
            method="GET",
            path_params={"contactId": contact_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def add_contact_identity(self, contact_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{contactId}/identities

        Deprecated: contacts moved to the membership routes. This method now
        calls the same route as ``client.hub.membership.add_contact_identity``.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/membership/users/{contactId}/identities",
            method="POST",
            path_params={"contactId": contact_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def remove_contact_identity(self, contact_id: str, identity_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/membership/users/{contactId}/identities/{authId}

        Deprecated: contacts moved to the membership routes. This method now
        calls the same route as ``client.hub.membership.remove_contact_identity``.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/membership/users/{contactId}/identities/{authId}",
            method="DELETE",
            path_params={"contactId": contact_id, "authId": identity_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def promote_contact_identity(self, contact_id: str, identity_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{contactId}/identities/{authId}/promote

        Deprecated: contacts moved to the membership routes. This method now
        calls the same route as ``client.hub.membership.promote_contact_identity``.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/membership/users/{contactId}/identities/{authId}/promote",
            method="POST",
            path_params={"contactId": contact_id, "authId": identity_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def grant_contact_consent(self, contact_id: str, channel: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/membership/users/{contactId}/marketing-state/{channel}/consent

        Deprecated: served by the API, not the Hub. This method now calls the
        API route; prefer ``client.api.membership.grant_contact_consent``.
        """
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
        """POST /{version}/membership/users/{contactId}/marketing-state/{channel}/unsubscribe

        Deprecated: served by the API, not the Hub. This method now calls the
        API route; prefer ``client.api.membership.unsubscribe_contact``.
        """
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

    async def razor_syntax_check(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/templates/razor-syntax-check"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/templates/razor-syntax-check",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def save_email_validation_integration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/validation/integrations"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/validation/integrations",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def test_email_validation_integration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/email/validation/integrations/test"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/email/validation/integrations/test",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_push_campaigns(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/campaigns"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def create_push_campaign(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/campaigns"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_push_campaign_audience_count(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/campaigns/audience-count

        Counts the devices a campaign audience would reach before the campaign
        is created; nothing is sent. Pass the audience under ``campaign`` in the
        same shape ``create_push_campaign`` reads (``source`` plus that
        audience's own fields — the template and send options are ignored) and
        an optional ``databaseIntegrationId``. Answers ``{"result": {"devices",
        "recipients", "skippedUserIds", "isCapped"}}``.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/audience-count",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def delete_push_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/push/campaigns/{Id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def stop_push_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/push/campaigns/{Id}/stop"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{Id}/stop",
            method="POST",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def retry_failed_push_notifications(
        self,
        campaign_id: str,
        *,
        idempotency_key: str,
        notification_ids: list[str] | None = None,
        include_ambiguous: bool | None = None,
        categories: list[str] | None = None,
        database_integration_id: str | None = None,
        timeout: float | None = None,
        bearer_token: str | None = None,
        **request: Any,
    ) -> Any:
        """POST /{version}/notifications/push/campaigns/{Id}/retry-failed

        Sends the campaign's failed recipients again. Only recipients whose last
        attempt failed are selected; ``notification_ids`` narrows them to those
        rows, ``categories`` (``Transient`` | ``Permanent`` | ``Unknown``) to those
        failure kinds, and ``include_ambiguous=True`` also takes the rows whose
        provider answer never said whether the message went out — the answer then
        carries a ``warning`` that a duplicate may be sent. ``idempotency_key``
        (at most 64 characters) de-duplicates the request: the same key on the
        same campaign replays the first answer instead of selecting again.
        Answers ``{"retryRequestId", "selected", "skipped": {reason: count},
        "replayed", "warning"?}``. Unset options are not sent.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{Id}/retry-failed",
            method="POST",
            path_params={"Id": campaign_id},
            request={
                "idempotencyKey": idempotency_key,
                "notificationIds": notification_ids,
                "includeAmbiguous": include_ambiguous,
                "categories": categories,
                "databaseIntegrationId": database_integration_id,
                **request,
            },
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_push_campaign_messages(self, campaign_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/campaigns/{campaignId}/messages"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{campaignId}/messages",
            method="GET",
            path_params={"campaignId": campaign_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_push_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/campaigns/{id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_push_campaign_batches(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/campaigns/{id}/batches"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{id}/batches",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_push_campaign_batch_notifications(self, id: str, batch_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/campaigns/{id}/batches/{batchId}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{id}/batches/{batchId}",
            method="GET",
            path_params={"id": id, "batchId": batch_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_push_campaign_batch_notification(self, id: str, batch_id: str, notification_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/campaigns/{id}/batches/{batchId}/{notificationId}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{id}/batches/{batchId}/{notificationId}",
            method="GET",
            path_params={"id": id, "batchId": batch_id, "notificationId": notification_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_push_campaign_statistics(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/campaigns/{id}/stats"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/campaigns/{id}/stats",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def preview_push_notification(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/preview

        Opens with a signed link alone: pass ``hash=...`` and no credentials
        are needed. Auth is still sent when the client has a token.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/preview",
            method="GET",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_push_settings(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/push/settings"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/push/settings",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_sms_campaigns(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/campaigns"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def create_sms_campaign(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/sms/campaigns"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def stop_sms_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/sms/campaigns/{Id}/stop"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{Id}/stop",
            method="POST",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def retry_failed_sms_notifications(
        self,
        campaign_id: str,
        *,
        idempotency_key: str,
        notification_ids: list[str] | None = None,
        include_ambiguous: bool | None = None,
        categories: list[str] | None = None,
        database_integration_id: str | None = None,
        timeout: float | None = None,
        bearer_token: str | None = None,
        **request: Any,
    ) -> Any:
        """POST /{version}/notifications/sms/campaigns/{Id}/retry-failed

        Sends the campaign's failed recipients again. Only recipients whose last
        attempt failed are selected; ``notification_ids`` narrows them to those
        rows, ``categories`` (``Transient`` | ``Permanent`` | ``Unknown``) to those
        failure kinds, and ``include_ambiguous=True`` also takes the rows whose
        provider answer never said whether the message went out — the answer then
        carries a ``warning`` that a duplicate may be sent. ``idempotency_key``
        (at most 64 characters) de-duplicates the request: the same key on the
        same campaign replays the first answer instead of selecting again.
        Answers ``{"retryRequestId", "selected", "skipped": {reason: count},
        "replayed", "warning"?}``. Unset options are not sent.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{Id}/retry-failed",
            method="POST",
            path_params={"Id": campaign_id},
            request={
                "idempotencyKey": idempotency_key,
                "notificationIds": notification_ids,
                "includeAmbiguous": include_ambiguous,
                "categories": categories,
                "databaseIntegrationId": database_integration_id,
                **request,
            },
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_sms_campaign_messages(self, campaign_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/campaigns/{campaignId}/messages"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{campaignId}/messages",
            method="GET",
            path_params={"campaignId": campaign_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def delete_sms_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/sms/campaigns/{id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{id}",
            method="DELETE",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_sms_campaign(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/campaigns/{id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_sms_campaign_batches(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/campaigns/{id}/batches"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{id}/batches",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_sms_campaign_batch_notifications(self, id: str, batch_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/campaigns/{id}/batches/{batchId}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{id}/batches/{batchId}",
            method="GET",
            path_params={"id": id, "batchId": batch_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_sms_campaign_batch_notification(self, id: str, batch_id: str, notification_id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/campaigns/{id}/batches/{batchId}/{notificationId}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{id}/batches/{batchId}/{notificationId}",
            method="GET",
            path_params={"id": id, "batchId": batch_id, "notificationId": notification_id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_sms_campaign_statistics(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/campaigns/{id}/stats"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/campaigns/{id}/stats",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def disable_sms(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/sms/disable"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/disable",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_sms_disable_dependencies(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/disable-dependencies"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/disable-dependencies",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def enable_sms(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/sms/enable"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/enable",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_sms_integrations(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/integrations"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def save_sms_integration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/sms/integrations"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def confirm_sms_integration_human_delivery(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/sms/integrations/confirm-human-delivery"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations/confirm-human-delivery",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def test_sms_integration(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/sms/integrations/test"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations/test",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def delete_sms_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/sms/integrations/{Id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def set_sms_integration_as_default(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/sms/integrations/{Id}/default"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations/{Id}/default",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def disable_sms_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/sms/integrations/{Id}/disable"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations/{Id}/disable",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def enable_sms_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/sms/integrations/{Id}/enable"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations/{Id}/enable",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_sms_integration(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/integrations/{id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/integrations/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def preview_sms_notification(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/preview

        Opens with a signed link alone: pass ``hash=...`` and no credentials
        are needed. Auth is still sent when the client has a token.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/preview",
            method="GET",
            path_params={},
            request=request,
            scope="optional",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_sms_settings(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/settings"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/settings",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_sms_templates(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/templates"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates",
            method="GET",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def create_sms_template(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/sms/templates"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def update_sms_template(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/sms/templates"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates",
            method="PUT",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def render_sms(self, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/sms/templates/render"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates/render",
            method="POST",
            path_params={},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def delete_sms_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """DELETE /{version}/notifications/sms/templates/{Id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates/{Id}",
            method="DELETE",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def archive_sms_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/sms/templates/{Id}/archive"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates/{Id}/archive",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def clone_sms_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """POST /{version}/notifications/sms/templates/{Id}/clone

        Answers the new copy's id: ``{"id": "..."}``.
        """
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates/{Id}/clone",
            method="POST",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def un_archive_sms_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """PUT /{version}/notifications/sms/templates/{Id}/unarchive"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates/{Id}/unarchive",
            method="PUT",
            path_params={"Id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_sms_template(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/templates/{id}"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates/{id}",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

    async def get_sms_message_content_tokens(self, id: str, *, timeout: float | None = None, bearer_token: str | None = None, **request: Any) -> Any:
        """GET /{version}/notifications/sms/templates/{id}/tokens"""
        return await self._transport.send(
            target="hub",
            path="/{version}/notifications/sms/templates/{id}/tokens",
            method="GET",
            path_params={"id": id},
            request=request,
            scope="project",
            timeout=timeout,
            bearer_token=bearer_token,
        )

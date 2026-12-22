from __future__ import annotations

import os
from collections.abc import Callable
from typing import Any

import httpx
from pydantic import BaseModel, ConfigDict, Field

from .api import ApiNamespace, AsyncApiNamespace
from .hub import AsyncHubNamespace, HubNamespace
from .transport import (
    AsyncTransport,
    Transport,
    TransportConfig,
    _credentials,
    _RunAsToken,
    _set_api_key,
    _set_bearer_token,
)

DEFAULT_BASE_URL_API = "https://api.norbix.ai"
DEFAULT_BASE_URL_HUB = "https://hub.norbix.ai"
DEFAULT_VERSION = "v3"
DEFAULT_TIMEOUT = 30.0


def _compose_regional_url(default_url: str, region: str | None) -> str:
    """Prefix the region code as a subdomain of an SDK-default base URL.

    e.g. ("https://api.norbix.ai", "nb-eu-germany") →
    "https://nb-eu-germany.api.norbix.ai". Only ever applied to the SDK
    defaults — user-supplied base URLs never get a region label (API calls
    still follow the project host rule, see ``project_api_base_url``).
    """
    if not region:
        return default_url
    scheme, _, host = default_url.partition("://")
    return f"{scheme}://{region}.{host}"


class LoginCredentials(BaseModel):
    """Login payload; serializes to camelCase keys expected by the API."""

    model_config = ConfigDict(populate_by_name=True)

    user_name: str = Field(alias="userName")
    password: str
    provider: str = "credentials"
    # False: the session slides 12 hours. True: it slides 30 days. Never past
    # 90 days from sign-in. Always sent.
    remember_me: bool = Field(default=False, alias="rememberMe")
    # The 6-digit code of the second sign-in step, for a project that asks for
    # an e-mailed code after the password. The first login (no code) raises
    # SignInCodeError (kind "code_needed"); send the same user name and password
    # again with the code. Sent as meta.signInCode, never at the top level.
    sign_in_code: str | None = Field(default=None, alias="signInCode", exclude=True)
    # Extra values for the sign-in request's meta. Left out when None.
    meta: dict[str, str] | None = None


def _login_payload(credentials: LoginCredentials) -> dict[str, Any]:
    """The /auth body. Without a sign-in code it is the same as before the code existed."""
    payload = credentials.model_dump(by_alias=True, exclude_none=True)
    payload.setdefault("provider", "credentials")
    if credentials.sign_in_code:
        payload["meta"] = {**(credentials.meta or {}), "signInCode": credentials.sign_in_code}
    return payload


def _build_config(
    *,
    project_id: str | None,
    api_key: str | None,
    bearer_token: str | None,
    account_id: str | None,
    env: str | None,
    region: str | None,
    base_url_api: str | None,
    base_url_hub: str | None,
    api_version: str | None,
    hub_version: str | None,
    timeout: float | None,
    default_headers: dict[str, str] | None,
    client_name: str,
    language: str | None = None,
    on_session_token: Callable[[str], None] | None = None,
) -> TransportConfig:
    resolved_project_id = project_id or os.getenv("NORBIX_PROJECT_ID")
    if not resolved_project_id:
        raise ValueError(
            f"{client_name}: project_id is required "
            "(set NORBIX_PROJECT_ID or pass project_id=...)."
        )
    resolved_base_url_api = base_url_api or os.getenv("NORBIX_API_URL") or DEFAULT_BASE_URL_API
    resolved_base_url_hub = base_url_hub or os.getenv("NORBIX_HUB_URL") or DEFAULT_BASE_URL_HUB
    resolved_api_version = api_version or os.getenv("NORBIX_API_VERSION") or DEFAULT_VERSION
    resolved_hub_version = hub_version or os.getenv("NORBIX_HUB_VERSION") or DEFAULT_VERSION
    # Region: explicit setting → NORBIX_REGION env var → unset (no header).
    resolved_region = region or os.getenv("NORBIX_REGION") or None
    base_url_api_is_default = resolved_base_url_api == DEFAULT_BASE_URL_API
    base_url_hub_is_default = resolved_base_url_hub == DEFAULT_BASE_URL_HUB
    if resolved_region:
        # Regional base URL auto-compose applies only to the SDK-default
        # base URLs; user-supplied base URLs never get a region label. API
        # calls then go to the project host (``project_api_base_url``) on any
        # address that serves one, user-supplied or not.
        if base_url_api_is_default:
            resolved_base_url_api = _compose_regional_url(DEFAULT_BASE_URL_API, resolved_region)
        if base_url_hub_is_default:
            resolved_base_url_hub = _compose_regional_url(DEFAULT_BASE_URL_HUB, resolved_region)
    # A function event's run-as client (FunctionEvent.client_options()): only
    # the run-as token, never NORBIX_BEARER_TOKEN, and never an API key.
    run_as_only = isinstance(bearer_token, _RunAsToken)
    resolved_bearer_token = (
        str(bearer_token) or None
        if run_as_only
        else bearer_token or os.getenv("NORBIX_BEARER_TOKEN")
    )
    return TransportConfig(
        api_key=api_key or os.getenv("NORBIX_API_KEY"),
        bearer_token=resolved_bearer_token,
        project_id=resolved_project_id,
        account_id=account_id or os.getenv("NORBIX_ACCOUNT_ID"),
        base_url_api=resolved_base_url_api,
        base_url_hub=resolved_base_url_hub,
        api_version=resolved_api_version,
        hub_version=resolved_hub_version,
        timeout=timeout or DEFAULT_TIMEOUT,
        env=env or os.getenv("NORBIX_ENV") or "PROD",
        region=resolved_region,
        # Language: explicit setting → NORBIX_LANGUAGE env var → unset (no
        # Accept-Language header).
        language=language or os.getenv("NORBIX_LANGUAGE") or None,
        base_url_api_is_default=base_url_api_is_default,
        base_url_hub_is_default=base_url_hub_is_default,
        default_headers=default_headers or {},
        on_session_token=on_session_token,
        key_blocked=run_as_only,
    )


class _AuthMixin:
    _transport: Transport

    def login(self, credentials: LoginCredentials) -> dict[str, Any]:
        """Sign a user in with a password and keep the bearer token.

        A project that asks for an e-mailed code after the password answers the
        first call with ``SignInCodeError`` (``kind == "code_needed"``,
        ``sent_to``): nobody is signed in yet. Call again with the same user name
        and password plus ``sign_in_code``. The same call without a code sends a
        new one. The SDK never keeps the credentials.
        """
        payload = _login_payload(credentials)
        result = self._transport.send(
            target="api",
            path="/auth",
            method="POST",
            path_params={},
            request=payload,
            scope="unauthenticated",
        )
        if isinstance(result, dict) and result.get("bearerToken"):
            self.set_bearer_token(str(result["bearerToken"]))
        return result if isinstance(result, dict) else {}

    def logout(self) -> None:
        """Clear the bearer token.

        A client that held a person's token does not fall back to its API key
        (``api_key`` or ``NORBIX_API_KEY``): the next call raises
        ``NORBIX_NOT_AUTHENTICATED`` until ``login``, ``set_bearer_token`` or
        ``set_api_key``. A client that never held a token is not changed.
        """
        _set_bearer_token(self._transport._cfg, None)

    def set_bearer_token(self, token: str | None) -> None:
        """Set the bearer token. ``None`` or "" on a client that holds one is a ``logout``."""
        _set_bearer_token(self._transport._cfg, token)

    def set_api_key(self, api_key: str | None) -> None:
        """Set the API key. After a sign-out it is what makes the client use a key again."""
        _set_api_key(self._transport._cfg, api_key)

    def set_scope(self, *, project_id: str, account_id: str | None = None) -> None:
        self._transport._cfg.project_id = project_id
        self._transport._cfg.account_id = account_id

    def set_env(self, env: str | None) -> None:
        """Switch the project environment for subsequent requests (norbix-env header).

        Pass "PROD" or None to return to production.
        """
        self._transport._cfg.env = env or "PROD"

    def get_env(self) -> str:
        """Current project environment the client targets (defaults to "PROD")."""
        return self._transport._cfg.env

    def set_region(self, region: str | None) -> None:
        """Switch the Norbix region for subsequent requests (nb-region header).

        Pass None to clear the region (no header is sent). SDK-default base
        URLs are recomposed (e.g. https://nb-eu-germany.hub.norbix.ai; API
        calls of a Norbix project id stay on the project's own host, which
        has no region label); user-supplied base URLs never get a region
        label.
        """
        cfg = self._transport._cfg
        cfg.region = region or None
        if cfg.base_url_api_is_default:
            cfg.base_url_api = _compose_regional_url(DEFAULT_BASE_URL_API, cfg.region)
        if cfg.base_url_hub_is_default:
            cfg.base_url_hub = _compose_regional_url(DEFAULT_BASE_URL_HUB, cfg.region)

    def get_region(self) -> str | None:
        """Current Norbix region the client targets (None when unset)."""
        return self._transport._cfg.region

    def set_language(self, language: str | None) -> None:
        """Set the preferred response language for subsequent requests (Accept-Language header).

        Accepts a single tag ("lt") or a full Accept-Language value
        ("lt-LT, en;q=0.8"). Pass None to clear it (no header is sent).
        """
        self._transport._cfg.language = language or None

    def get_language(self) -> str | None:
        """Current Accept-Language value the client sends (None when unset)."""
        return self._transport._cfg.language

    def is_authenticated(self) -> bool:
        """Whether the next call would carry a bearer token or an API key."""
        return bool(_credentials(self._transport._cfg))


class Norbix(_AuthMixin):
    def __init__(
        self,
        *,
        project_id: str | None = None,
        api_key: str | None = None,
        bearer_token: str | None = None,
        account_id: str | None = None,
        env: str | None = None,
        region: str | None = None,
        language: str | None = None,
        base_url_api: str | None = None,
        base_url_hub: str | None = None,
        api_version: str | None = None,
        hub_version: str | None = None,
        timeout: float | None = None,
        default_headers: dict[str, str] | None = None,
        on_session_token: Callable[[str], None] | None = None,
        http_client: httpx.Client | None = None,
    ) -> None:
        cfg = _build_config(
            project_id=project_id,
            api_key=api_key,
            bearer_token=bearer_token,
            account_id=account_id,
            env=env,
            region=region,
            language=language,
            base_url_api=base_url_api,
            base_url_hub=base_url_hub,
            api_version=api_version,
            hub_version=hub_version,
            timeout=timeout,
            default_headers=default_headers,
            on_session_token=on_session_token,
            client_name="Norbix",
        )

        self._transport = Transport(cfg=cfg, client=http_client)
        self.api = ApiNamespace(self._transport)
        self.hub = HubNamespace(self._transport)

    def close(self) -> None:
        self._transport.close()

    def __enter__(self) -> Norbix:
        return self

    def __exit__(self, *_exc: object) -> None:
        self.close()

class NorbixApi(_AuthMixin):
    """API-only client with flat module access (e.g. client.database, client.membership)."""

    def __init__(
        self,
        *,
        project_id: str | None = None,
        api_key: str | None = None,
        bearer_token: str | None = None,
        account_id: str | None = None,
        env: str | None = None,
        region: str | None = None,
        language: str | None = None,
        base_url_api: str | None = None,
        api_version: str | None = None,
        timeout: float | None = None,
        default_headers: dict[str, str] | None = None,
        on_session_token: Callable[[str], None] | None = None,
        http_client: httpx.Client | None = None,
    ) -> None:
        cfg = _build_config(
            project_id=project_id,
            api_key=api_key,
            bearer_token=bearer_token,
            account_id=account_id,
            env=env,
            region=region,
            language=language,
            base_url_api=base_url_api,
            base_url_hub=None,
            api_version=api_version,
            hub_version=None,
            timeout=timeout,
            default_headers=default_headers,
            on_session_token=on_session_token,
            client_name="NorbixApi",
        )
        self._transport = Transport(cfg=cfg, client=http_client)
        api = ApiNamespace(self._transport)
        self.code = api.code
        self.database = api.database
        self.membership = api.membership
        self.echo = api.echo
        self.files = api.files
        self.logs = api.logs
        self.notifications = api.notifications
        self.payments = api.payments
        self.public = api.public
        self.Code = self.code
        self.Database = self.database
        self.Membership = self.membership
        self.Echo = self.echo
        self.Files = self.files
        self.Logs = self.logs
        self.Notifications = self.notifications
        self.Payments = self.payments
        self.Public = self.public

    def close(self) -> None:
        self._transport.close()


class NorbixHub(_AuthMixin):
    """Hub-only client with flat module access (e.g. client.database, client.account)."""

    def __init__(
        self,
        *,
        project_id: str | None = None,
        api_key: str | None = None,
        bearer_token: str | None = None,
        account_id: str | None = None,
        env: str | None = None,
        region: str | None = None,
        language: str | None = None,
        base_url_hub: str | None = None,
        hub_version: str | None = None,
        timeout: float | None = None,
        default_headers: dict[str, str] | None = None,
        on_session_token: Callable[[str], None] | None = None,
        http_client: httpx.Client | None = None,
    ) -> None:
        cfg = _build_config(
            project_id=project_id,
            api_key=api_key,
            bearer_token=bearer_token,
            account_id=account_id,
            env=env,
            region=region,
            language=language,
            base_url_api=None,
            base_url_hub=base_url_hub,
            api_version=None,
            hub_version=hub_version,
            timeout=timeout,
            default_headers=default_headers,
            on_session_token=on_session_token,
            client_name="NorbixHub",
        )
        self._transport = Transport(cfg=cfg, client=http_client)
        hub = HubNamespace(self._transport)
        self.account = hub.account
        self.ai = hub.ai
        self.code = hub.code
        self.database = hub.database
        self.echo = hub.echo
        self.email = hub.email
        self.environments = hub.environments
        self.files = hub.files
        self.logs = hub.logs
        self.membership = hub.membership
        self.notifications = hub.notifications
        self.payments = hub.payments
        self.regions = hub.regions
        self.resources = hub.resources
        self.scheduler = hub.scheduler
        self.webhooks = hub.webhooks
        self.Account = self.account
        self.Ai = self.ai
        self.Code = self.code
        self.Database = self.database
        self.Echo = self.echo
        self.Email = self.email
        self.Environments = self.environments
        self.Files = self.files
        self.Logs = self.logs
        self.Membership = self.membership
        self.Notifications = self.notifications
        self.Payments = self.payments
        self.Regions = self.regions
        self.Resources = self.resources
        self.Scheduler = self.scheduler
        self.Webhooks = self.webhooks

    def close(self) -> None:
        self._transport.close()


class AsyncNorbix:
    """Async client using ``httpx.AsyncClient`` (same scopes as :class:`Norbix`)."""

    def __init__(
        self,
        *,
        project_id: str | None = None,
        api_key: str | None = None,
        bearer_token: str | None = None,
        account_id: str | None = None,
        env: str | None = None,
        region: str | None = None,
        language: str | None = None,
        base_url_api: str | None = None,
        base_url_hub: str | None = None,
        api_version: str | None = None,
        hub_version: str | None = None,
        timeout: float | None = None,
        default_headers: dict[str, str] | None = None,
        on_session_token: Callable[[str], None] | None = None,
        http_client: httpx.AsyncClient | None = None,
    ) -> None:
        cfg = _build_config(
            project_id=project_id,
            api_key=api_key,
            bearer_token=bearer_token,
            account_id=account_id,
            env=env,
            region=region,
            language=language,
            base_url_api=base_url_api,
            base_url_hub=base_url_hub,
            api_version=api_version,
            hub_version=hub_version,
            timeout=timeout,
            default_headers=default_headers,
            on_session_token=on_session_token,
            client_name="AsyncNorbix",
        )

        self._transport = AsyncTransport(cfg=cfg, client=http_client)
        self.api = AsyncApiNamespace(self._transport)
        self.hub = AsyncHubNamespace(self._transport)

    async def aclose(self) -> None:
        await self._transport.aclose()

    async def __aenter__(self) -> AsyncNorbix:
        return self

    async def __aexit__(self, *_exc: object) -> None:
        await self.aclose()

    async def login(self, credentials: LoginCredentials) -> dict[str, Any]:
        """Sign a user in with a password and keep the bearer token.

        A project that asks for an e-mailed code after the password answers the
        first call with ``SignInCodeError`` (``kind == "code_needed"``,
        ``sent_to``): nobody is signed in yet. Call again with the same user name
        and password plus ``sign_in_code``. The same call without a code sends a
        new one. The SDK never keeps the credentials.
        """
        payload = _login_payload(credentials)
        result = await self._transport.send(
            target="api",
            path="/auth",
            method="POST",
            path_params={},
            request=payload,
            scope="unauthenticated",
        )
        if isinstance(result, dict) and result.get("bearerToken"):
            self.set_bearer_token(str(result["bearerToken"]))
        return result if isinstance(result, dict) else {}

    def set_bearer_token(self, token: str | None) -> None:
        """Set the bearer token. ``None`` or "" on a client that holds one signs the person out.

        A signed-out client does not fall back to its API key (``api_key`` or
        ``NORBIX_API_KEY``): the next call raises ``NORBIX_NOT_AUTHENTICATED``
        until ``login``, ``set_bearer_token`` or ``set_api_key``. A client that
        never held a token is not changed.
        """
        _set_bearer_token(self._transport._cfg, token)

    def set_api_key(self, api_key: str | None) -> None:
        """Set the API key. After a sign-out it is what makes the client use a key again."""
        _set_api_key(self._transport._cfg, api_key)

    def set_env(self, env: str | None) -> None:
        """Switch the project environment for subsequent requests (norbix-env header)."""
        self._transport._cfg.env = env or "PROD"

    def get_env(self) -> str:
        """Current project environment the client targets (defaults to "PROD")."""
        return self._transport._cfg.env

    def set_region(self, region: str | None) -> None:
        """Switch the Norbix region for subsequent requests (nb-region header).

        Pass None to clear the region (no header is sent). SDK-default base
        URLs are recomposed; user-supplied base URLs never get a region label.
        """
        cfg = self._transport._cfg
        cfg.region = region or None
        if cfg.base_url_api_is_default:
            cfg.base_url_api = _compose_regional_url(DEFAULT_BASE_URL_API, cfg.region)
        if cfg.base_url_hub_is_default:
            cfg.base_url_hub = _compose_regional_url(DEFAULT_BASE_URL_HUB, cfg.region)

    def get_region(self) -> str | None:
        """Current Norbix region the client targets (None when unset)."""
        return self._transport._cfg.region

    def set_language(self, language: str | None) -> None:
        """Set the preferred response language for subsequent requests (Accept-Language header).

        Accepts a single tag ("lt") or a full Accept-Language value
        ("lt-LT, en;q=0.8"). Pass None to clear it (no header is sent).
        """
        self._transport._cfg.language = language or None

    def get_language(self) -> str | None:
        """Current Accept-Language value the client sends (None when unset)."""
        return self._transport._cfg.language

    def is_authenticated(self) -> bool:
        """Whether the next call would carry a bearer token or an API key."""
        return bool(_credentials(self._transport._cfg))

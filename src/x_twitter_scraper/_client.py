# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import os
from typing import TYPE_CHECKING, Any, Mapping
from typing_extensions import Self, override

import httpx

from . import _exceptions
from ._qs import Querystring
from ._types import (
    Omit,
    Headers,
    Timeout,
    NotGiven,
    Transport,
    ProxiesTypes,
    RequestOptions,
    not_given,
)
from ._utils import (
    is_given,
    get_async_library,
)
from ._compat import cached_property
from ._models import SecurityOptions
from ._version import __version__
from ._constants import DEFAULT_BASE_URL
from ._streaming import Stream as Stream, AsyncStream as AsyncStream
from ._exceptions import APIStatusError, XTwitterScraperError
from ._base_client import (
    DEFAULT_MAX_RETRIES,
    SyncAPIClient,
    AsyncAPIClient,
)

if TYPE_CHECKING:
    from .resources import (
        x as x_resources,
        draws as draws_resources,
        radar as radar_resources,
        drafts as drafts_resources,
        events as events_resources,
        styles as styles_resources,
        trends as trends_resources,
        account as account_resources,
        compose as compose_resources,
        credits as credits_resources,
        support as support_resources,
        activity as activity_resources,
        monitors as monitors_resources,
        webhooks as webhooks_resources,
        subscribe as subscribe_resources,
        extractions as extractions_resources,
        guest_wallets as guest_wallets_resources,
    )
    from .resources.x.x import XResource, AsyncXResource
    from .resources.draws import DrawsResource, AsyncDrawsResource
    from .resources.radar import RadarResource, AsyncRadarResource
    from .resources.drafts import DraftsResource, AsyncDraftsResource
    from .resources.events import EventsResource, AsyncEventsResource
    from .resources.styles import StylesResource, AsyncStylesResource
    from .resources.trends import TrendsResource, AsyncTrendsResource
    from .resources.account import AccountResource, AsyncAccountResource
    from .resources.compose import ComposeResource, AsyncComposeResource
    from .resources.credits import CreditsResource, AsyncCreditsResource
    from .resources.activity import ActivityResource, AsyncActivityResource
    from .resources.webhooks import WebhooksResource, AsyncWebhooksResource
    from .resources.subscribe import SubscribeResource, AsyncSubscribeResource
    from .resources.extractions import ExtractionsResource, AsyncExtractionsResource
    from .resources.guest_wallets import GuestWalletsResource, AsyncGuestWalletsResource
    from .resources.support.support import SupportResource, AsyncSupportResource
    from .resources.monitors.monitors import MonitorsResource, AsyncMonitorsResource

__all__ = [
    "Timeout",
    "Transport",
    "ProxiesTypes",
    "RequestOptions",
    "XTwitterScraper",
    "AsyncXTwitterScraper",
    "Client",
    "AsyncClient",
]


def _credential(name: str, value: str | None) -> str | None:
    """Trim a credential and check that an HTTP header can hold it."""
    if value is None:
        return None
    value = value.strip()
    if not (value.isascii() and value.isprintable()):
        raise XTwitterScraperError(f"`{name}` contains a line break or another character that HTTP headers reject")
    return value


class XTwitterScraper(SyncAPIClient):
    api_key: str | None
    bearer_token: str | None

    def __init__(
        self,
        *,
        api_key: str | None = None,
        bearer_token: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        http_client: httpx.Client | None = None,
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new synchronous XTwitterScraper client instance.

        This automatically infers the following arguments from their corresponding environment variables if they are not provided:
        - `api_key` from `X_TWITTER_SCRAPER_API_KEY`
        - `bearer_token` from `X_TWITTER_SCRAPER_BEARER_TOKEN`
        """
        if api_key is None:
            api_key = os.environ.get("X_TWITTER_SCRAPER_API_KEY")
        self.api_key = _credential("api_key", api_key)

        if bearer_token is None:
            bearer_token = os.environ.get("X_TWITTER_SCRAPER_BEARER_TOKEN")
        self.bearer_token = _credential("bearer_token", bearer_token)

        if base_url is None:
            base_url = os.environ.get("X_TWITTER_SCRAPER_BASE_URL")
        if base_url is None:
            base_url = DEFAULT_BASE_URL

        custom_headers_env = os.environ.get("X_TWITTER_SCRAPER_CUSTOM_HEADERS")
        if custom_headers_env is not None:
            parsed: dict[str, str] = {}
            for line in custom_headers_env.split("\n"):
                colon = line.find(":")
                if colon >= 0:
                    parsed[line[:colon].strip()] = line[colon + 1 :].strip()
            if isinstance(default_headers, Mapping):
                parsed.update(default_headers)
            default_headers = parsed

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

    @cached_property
    def account(self) -> AccountResource:
        """Account info and settings"""
        from .resources.account import AccountResource

        return AccountResource(self)

    @cached_property
    def activity(self) -> ActivityResource:
        """Account activity log"""
        from .resources.activity import ActivityResource

        return ActivityResource(self)

    @cached_property
    def subscribe(self) -> SubscribeResource:
        """Subscription, billing, and credits"""
        from .resources.subscribe import SubscribeResource

        return SubscribeResource(self)

    @cached_property
    def compose(self) -> ComposeResource:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.compose import ComposeResource

        return ComposeResource(self)

    @cached_property
    def drafts(self) -> DraftsResource:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.drafts import DraftsResource

        return DraftsResource(self)

    @cached_property
    def styles(self) -> StylesResource:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.styles import StylesResource

        return StylesResource(self)

    @cached_property
    def radar(self) -> RadarResource:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.radar import RadarResource

        return RadarResource(self)

    @cached_property
    def monitors(self) -> MonitorsResource:
        """X account monitoring with 1-second checks"""
        from .resources.monitors import MonitorsResource

        return MonitorsResource(self)

    @cached_property
    def events(self) -> EventsResource:
        """Activity events from monitored accounts"""
        from .resources.events import EventsResource

        return EventsResource(self)

    @cached_property
    def extractions(self) -> ExtractionsResource:
        """Saved or bulk data extraction (23 tool types)"""
        from .resources.extractions import ExtractionsResource

        return ExtractionsResource(self)

    @cached_property
    def draws(self) -> DrawsResource:
        """Giveaway draws from tweet replies"""
        from .resources.draws import DrawsResource

        return DrawsResource(self)

    @cached_property
    def webhooks(self) -> WebhooksResource:
        """Webhook endpoint management and delivery"""
        from .resources.webhooks import WebhooksResource

        return WebhooksResource(self)

    @cached_property
    def x(self) -> XResource:
        from .resources.x import XResource

        return XResource(self)

    @cached_property
    def trends(self) -> TrendsResource:
        """Trending topics and hashtags by region"""
        from .resources.trends import TrendsResource

        return TrendsResource(self)

    @cached_property
    def support(self) -> SupportResource:
        from .resources.support import SupportResource

        return SupportResource(self)

    @cached_property
    def credits(self) -> CreditsResource:
        """Subscription, billing, and credits"""
        from .resources.credits import CreditsResource

        return CreditsResource(self)

    @cached_property
    def guest_wallets(self) -> GuestWalletsResource:
        """Accountless prepaid access for paid read endpoints"""
        from .resources.guest_wallets import GuestWalletsResource

        return GuestWalletsResource(self)

    @cached_property
    def with_raw_response(self) -> XTwitterScraperWithRawResponse:
        return XTwitterScraperWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> XTwitterScraperWithStreamedResponse:
        return XTwitterScraperWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="comma")

    @override
    def _auth_headers(self, security: SecurityOptions) -> dict[str, str]:
        headers: dict[str, str] = {}
        if security.get("api_key", False):
            for key, value in self._api_key.items():
                headers.setdefault(key, value)
        if security.get("oauth_bearer", False):
            for key, value in self._oauth_bearer.items():
                headers.setdefault(key, value)
        return headers

    @property
    def _api_key(self) -> dict[str, str]:
        api_key = self.api_key
        if api_key is None:
            return {}
        return {"x-api-key": api_key}

    @property
    def _oauth_bearer(self) -> dict[str, str]:
        bearer_token = self.bearer_token
        if bearer_token is None:
            return {}
        return {"Authorization": f"Bearer {bearer_token}"}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Stainless-Async": "false",
            **self._custom_headers,
        }

    @override
    def _validate_headers(self, headers: Headers, custom_headers: Headers) -> None:
        if headers.get("x-api-key") or isinstance(custom_headers.get("x-api-key"), Omit):
            return

        if headers.get("Authorization") or isinstance(custom_headers.get("Authorization"), Omit):
            return

        raise TypeError(
            '"Could not resolve authentication method. Expected either api_key or bearer_token to be set. Or for one of the `x-api-key` or `Authorization` headers to be explicitly omitted"'
        )

    def copy(
        self,
        *,
        api_key: str | None = None,
        bearer_token: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.Client | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """
        Create a new client instance re-using the same options given to the current client with optional overriding.
        """
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        return self.__class__(
            api_key=api_key or self.api_key,
            bearer_token=bearer_token or self.bearer_token,
            base_url=base_url or self.base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )

    with_options = copy

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)

        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)

        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)

        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)

        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)

        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)

        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)

        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class AsyncXTwitterScraper(AsyncAPIClient):
    api_key: str | None
    bearer_token: str | None

    def __init__(
        self,
        *,
        api_key: str | None = None,
        bearer_token: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        http_client: httpx.AsyncClient | None = None,
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new async AsyncXTwitterScraper client instance.

        This automatically infers the following arguments from their corresponding environment variables if they are not provided:
        - `api_key` from `X_TWITTER_SCRAPER_API_KEY`
        - `bearer_token` from `X_TWITTER_SCRAPER_BEARER_TOKEN`
        """
        if api_key is None:
            api_key = os.environ.get("X_TWITTER_SCRAPER_API_KEY")
        self.api_key = _credential("api_key", api_key)

        if bearer_token is None:
            bearer_token = os.environ.get("X_TWITTER_SCRAPER_BEARER_TOKEN")
        self.bearer_token = _credential("bearer_token", bearer_token)

        if base_url is None:
            base_url = os.environ.get("X_TWITTER_SCRAPER_BASE_URL")
        if base_url is None:
            base_url = DEFAULT_BASE_URL

        custom_headers_env = os.environ.get("X_TWITTER_SCRAPER_CUSTOM_HEADERS")
        if custom_headers_env is not None:
            parsed: dict[str, str] = {}
            for line in custom_headers_env.split("\n"):
                colon = line.find(":")
                if colon >= 0:
                    parsed[line[:colon].strip()] = line[colon + 1 :].strip()
            if isinstance(default_headers, Mapping):
                parsed.update(default_headers)
            default_headers = parsed

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

    @cached_property
    def account(self) -> AsyncAccountResource:
        """Account info and settings"""
        from .resources.account import AsyncAccountResource

        return AsyncAccountResource(self)

    @cached_property
    def activity(self) -> AsyncActivityResource:
        """Account activity log"""
        from .resources.activity import AsyncActivityResource

        return AsyncActivityResource(self)

    @cached_property
    def subscribe(self) -> AsyncSubscribeResource:
        """Subscription, billing, and credits"""
        from .resources.subscribe import AsyncSubscribeResource

        return AsyncSubscribeResource(self)

    @cached_property
    def compose(self) -> AsyncComposeResource:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.compose import AsyncComposeResource

        return AsyncComposeResource(self)

    @cached_property
    def drafts(self) -> AsyncDraftsResource:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.drafts import AsyncDraftsResource

        return AsyncDraftsResource(self)

    @cached_property
    def styles(self) -> AsyncStylesResource:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.styles import AsyncStylesResource

        return AsyncStylesResource(self)

    @cached_property
    def radar(self) -> AsyncRadarResource:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.radar import AsyncRadarResource

        return AsyncRadarResource(self)

    @cached_property
    def monitors(self) -> AsyncMonitorsResource:
        """X account monitoring with 1-second checks"""
        from .resources.monitors import AsyncMonitorsResource

        return AsyncMonitorsResource(self)

    @cached_property
    def events(self) -> AsyncEventsResource:
        """Activity events from monitored accounts"""
        from .resources.events import AsyncEventsResource

        return AsyncEventsResource(self)

    @cached_property
    def extractions(self) -> AsyncExtractionsResource:
        """Saved or bulk data extraction (23 tool types)"""
        from .resources.extractions import AsyncExtractionsResource

        return AsyncExtractionsResource(self)

    @cached_property
    def draws(self) -> AsyncDrawsResource:
        """Giveaway draws from tweet replies"""
        from .resources.draws import AsyncDrawsResource

        return AsyncDrawsResource(self)

    @cached_property
    def webhooks(self) -> AsyncWebhooksResource:
        """Webhook endpoint management and delivery"""
        from .resources.webhooks import AsyncWebhooksResource

        return AsyncWebhooksResource(self)

    @cached_property
    def x(self) -> AsyncXResource:
        from .resources.x import AsyncXResource

        return AsyncXResource(self)

    @cached_property
    def trends(self) -> AsyncTrendsResource:
        """Trending topics and hashtags by region"""
        from .resources.trends import AsyncTrendsResource

        return AsyncTrendsResource(self)

    @cached_property
    def support(self) -> AsyncSupportResource:
        from .resources.support import AsyncSupportResource

        return AsyncSupportResource(self)

    @cached_property
    def credits(self) -> AsyncCreditsResource:
        """Subscription, billing, and credits"""
        from .resources.credits import AsyncCreditsResource

        return AsyncCreditsResource(self)

    @cached_property
    def guest_wallets(self) -> AsyncGuestWalletsResource:
        """Accountless prepaid access for paid read endpoints"""
        from .resources.guest_wallets import AsyncGuestWalletsResource

        return AsyncGuestWalletsResource(self)

    @cached_property
    def with_raw_response(self) -> AsyncXTwitterScraperWithRawResponse:
        return AsyncXTwitterScraperWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncXTwitterScraperWithStreamedResponse:
        return AsyncXTwitterScraperWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="comma")

    @override
    def _auth_headers(self, security: SecurityOptions) -> dict[str, str]:
        headers: dict[str, str] = {}
        if security.get("api_key", False):
            for key, value in self._api_key.items():
                headers.setdefault(key, value)
        if security.get("oauth_bearer", False):
            for key, value in self._oauth_bearer.items():
                headers.setdefault(key, value)
        return headers

    @property
    def _api_key(self) -> dict[str, str]:
        api_key = self.api_key
        if api_key is None:
            return {}
        return {"x-api-key": api_key}

    @property
    def _oauth_bearer(self) -> dict[str, str]:
        bearer_token = self.bearer_token
        if bearer_token is None:
            return {}
        return {"Authorization": f"Bearer {bearer_token}"}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Stainless-Async": f"async:{get_async_library()}",
            **self._custom_headers,
        }

    @override
    def _validate_headers(self, headers: Headers, custom_headers: Headers) -> None:
        if headers.get("x-api-key") or isinstance(custom_headers.get("x-api-key"), Omit):
            return

        if headers.get("Authorization") or isinstance(custom_headers.get("Authorization"), Omit):
            return

        raise TypeError(
            '"Could not resolve authentication method. Expected either api_key or bearer_token to be set. Or for one of the `x-api-key` or `Authorization` headers to be explicitly omitted"'
        )

    def copy(
        self,
        *,
        api_key: str | None = None,
        bearer_token: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.AsyncClient | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """
        Create a new client instance re-using the same options given to the current client with optional overriding.
        """
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        return self.__class__(
            api_key=api_key or self.api_key,
            bearer_token=bearer_token or self.bearer_token,
            base_url=base_url or self.base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )

    with_options = copy

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)

        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)

        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)

        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)

        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)

        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)

        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)

        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class XTwitterScraperWithRawResponse:
    _client: XTwitterScraper

    def __init__(self, client: XTwitterScraper) -> None:
        self._client = client

    @cached_property
    def account(self) -> account_resources.AccountResourceWithRawResponse:
        """Account info and settings"""
        from .resources.account import AccountResourceWithRawResponse

        return AccountResourceWithRawResponse(self._client.account)

    @cached_property
    def activity(self) -> activity_resources.ActivityResourceWithRawResponse:
        """Account activity log"""
        from .resources.activity import ActivityResourceWithRawResponse

        return ActivityResourceWithRawResponse(self._client.activity)

    @cached_property
    def subscribe(self) -> subscribe_resources.SubscribeResourceWithRawResponse:
        """Subscription, billing, and credits"""
        from .resources.subscribe import SubscribeResourceWithRawResponse

        return SubscribeResourceWithRawResponse(self._client.subscribe)

    @cached_property
    def compose(self) -> compose_resources.ComposeResourceWithRawResponse:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.compose import ComposeResourceWithRawResponse

        return ComposeResourceWithRawResponse(self._client.compose)

    @cached_property
    def drafts(self) -> drafts_resources.DraftsResourceWithRawResponse:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.drafts import DraftsResourceWithRawResponse

        return DraftsResourceWithRawResponse(self._client.drafts)

    @cached_property
    def styles(self) -> styles_resources.StylesResourceWithRawResponse:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.styles import StylesResourceWithRawResponse

        return StylesResourceWithRawResponse(self._client.styles)

    @cached_property
    def radar(self) -> radar_resources.RadarResourceWithRawResponse:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.radar import RadarResourceWithRawResponse

        return RadarResourceWithRawResponse(self._client.radar)

    @cached_property
    def monitors(self) -> monitors_resources.MonitorsResourceWithRawResponse:
        """X account monitoring with 1-second checks"""
        from .resources.monitors import MonitorsResourceWithRawResponse

        return MonitorsResourceWithRawResponse(self._client.monitors)

    @cached_property
    def events(self) -> events_resources.EventsResourceWithRawResponse:
        """Activity events from monitored accounts"""
        from .resources.events import EventsResourceWithRawResponse

        return EventsResourceWithRawResponse(self._client.events)

    @cached_property
    def extractions(self) -> extractions_resources.ExtractionsResourceWithRawResponse:
        """Saved or bulk data extraction (23 tool types)"""
        from .resources.extractions import ExtractionsResourceWithRawResponse

        return ExtractionsResourceWithRawResponse(self._client.extractions)

    @cached_property
    def draws(self) -> draws_resources.DrawsResourceWithRawResponse:
        """Giveaway draws from tweet replies"""
        from .resources.draws import DrawsResourceWithRawResponse

        return DrawsResourceWithRawResponse(self._client.draws)

    @cached_property
    def webhooks(self) -> webhooks_resources.WebhooksResourceWithRawResponse:
        """Webhook endpoint management and delivery"""
        from .resources.webhooks import WebhooksResourceWithRawResponse

        return WebhooksResourceWithRawResponse(self._client.webhooks)

    @cached_property
    def x(self) -> x_resources.XResourceWithRawResponse:
        from .resources.x import XResourceWithRawResponse

        return XResourceWithRawResponse(self._client.x)

    @cached_property
    def trends(self) -> trends_resources.TrendsResourceWithRawResponse:
        """Trending topics and hashtags by region"""
        from .resources.trends import TrendsResourceWithRawResponse

        return TrendsResourceWithRawResponse(self._client.trends)

    @cached_property
    def support(self) -> support_resources.SupportResourceWithRawResponse:
        from .resources.support import SupportResourceWithRawResponse

        return SupportResourceWithRawResponse(self._client.support)

    @cached_property
    def credits(self) -> credits_resources.CreditsResourceWithRawResponse:
        """Subscription, billing, and credits"""
        from .resources.credits import CreditsResourceWithRawResponse

        return CreditsResourceWithRawResponse(self._client.credits)

    @cached_property
    def guest_wallets(self) -> guest_wallets_resources.GuestWalletsResourceWithRawResponse:
        """Accountless prepaid access for paid read endpoints"""
        from .resources.guest_wallets import GuestWalletsResourceWithRawResponse

        return GuestWalletsResourceWithRawResponse(self._client.guest_wallets)


class AsyncXTwitterScraperWithRawResponse:
    _client: AsyncXTwitterScraper

    def __init__(self, client: AsyncXTwitterScraper) -> None:
        self._client = client

    @cached_property
    def account(self) -> account_resources.AsyncAccountResourceWithRawResponse:
        """Account info and settings"""
        from .resources.account import AsyncAccountResourceWithRawResponse

        return AsyncAccountResourceWithRawResponse(self._client.account)

    @cached_property
    def activity(self) -> activity_resources.AsyncActivityResourceWithRawResponse:
        """Account activity log"""
        from .resources.activity import AsyncActivityResourceWithRawResponse

        return AsyncActivityResourceWithRawResponse(self._client.activity)

    @cached_property
    def subscribe(self) -> subscribe_resources.AsyncSubscribeResourceWithRawResponse:
        """Subscription, billing, and credits"""
        from .resources.subscribe import AsyncSubscribeResourceWithRawResponse

        return AsyncSubscribeResourceWithRawResponse(self._client.subscribe)

    @cached_property
    def compose(self) -> compose_resources.AsyncComposeResourceWithRawResponse:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.compose import AsyncComposeResourceWithRawResponse

        return AsyncComposeResourceWithRawResponse(self._client.compose)

    @cached_property
    def drafts(self) -> drafts_resources.AsyncDraftsResourceWithRawResponse:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.drafts import AsyncDraftsResourceWithRawResponse

        return AsyncDraftsResourceWithRawResponse(self._client.drafts)

    @cached_property
    def styles(self) -> styles_resources.AsyncStylesResourceWithRawResponse:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.styles import AsyncStylesResourceWithRawResponse

        return AsyncStylesResourceWithRawResponse(self._client.styles)

    @cached_property
    def radar(self) -> radar_resources.AsyncRadarResourceWithRawResponse:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.radar import AsyncRadarResourceWithRawResponse

        return AsyncRadarResourceWithRawResponse(self._client.radar)

    @cached_property
    def monitors(self) -> monitors_resources.AsyncMonitorsResourceWithRawResponse:
        """X account monitoring with 1-second checks"""
        from .resources.monitors import AsyncMonitorsResourceWithRawResponse

        return AsyncMonitorsResourceWithRawResponse(self._client.monitors)

    @cached_property
    def events(self) -> events_resources.AsyncEventsResourceWithRawResponse:
        """Activity events from monitored accounts"""
        from .resources.events import AsyncEventsResourceWithRawResponse

        return AsyncEventsResourceWithRawResponse(self._client.events)

    @cached_property
    def extractions(self) -> extractions_resources.AsyncExtractionsResourceWithRawResponse:
        """Saved or bulk data extraction (23 tool types)"""
        from .resources.extractions import AsyncExtractionsResourceWithRawResponse

        return AsyncExtractionsResourceWithRawResponse(self._client.extractions)

    @cached_property
    def draws(self) -> draws_resources.AsyncDrawsResourceWithRawResponse:
        """Giveaway draws from tweet replies"""
        from .resources.draws import AsyncDrawsResourceWithRawResponse

        return AsyncDrawsResourceWithRawResponse(self._client.draws)

    @cached_property
    def webhooks(self) -> webhooks_resources.AsyncWebhooksResourceWithRawResponse:
        """Webhook endpoint management and delivery"""
        from .resources.webhooks import AsyncWebhooksResourceWithRawResponse

        return AsyncWebhooksResourceWithRawResponse(self._client.webhooks)

    @cached_property
    def x(self) -> x_resources.AsyncXResourceWithRawResponse:
        from .resources.x import AsyncXResourceWithRawResponse

        return AsyncXResourceWithRawResponse(self._client.x)

    @cached_property
    def trends(self) -> trends_resources.AsyncTrendsResourceWithRawResponse:
        """Trending topics and hashtags by region"""
        from .resources.trends import AsyncTrendsResourceWithRawResponse

        return AsyncTrendsResourceWithRawResponse(self._client.trends)

    @cached_property
    def support(self) -> support_resources.AsyncSupportResourceWithRawResponse:
        from .resources.support import AsyncSupportResourceWithRawResponse

        return AsyncSupportResourceWithRawResponse(self._client.support)

    @cached_property
    def credits(self) -> credits_resources.AsyncCreditsResourceWithRawResponse:
        """Subscription, billing, and credits"""
        from .resources.credits import AsyncCreditsResourceWithRawResponse

        return AsyncCreditsResourceWithRawResponse(self._client.credits)

    @cached_property
    def guest_wallets(self) -> guest_wallets_resources.AsyncGuestWalletsResourceWithRawResponse:
        """Accountless prepaid access for paid read endpoints"""
        from .resources.guest_wallets import AsyncGuestWalletsResourceWithRawResponse

        return AsyncGuestWalletsResourceWithRawResponse(self._client.guest_wallets)


class XTwitterScraperWithStreamedResponse:
    _client: XTwitterScraper

    def __init__(self, client: XTwitterScraper) -> None:
        self._client = client

    @cached_property
    def account(self) -> account_resources.AccountResourceWithStreamingResponse:
        """Account info and settings"""
        from .resources.account import AccountResourceWithStreamingResponse

        return AccountResourceWithStreamingResponse(self._client.account)

    @cached_property
    def activity(self) -> activity_resources.ActivityResourceWithStreamingResponse:
        """Account activity log"""
        from .resources.activity import ActivityResourceWithStreamingResponse

        return ActivityResourceWithStreamingResponse(self._client.activity)

    @cached_property
    def subscribe(self) -> subscribe_resources.SubscribeResourceWithStreamingResponse:
        """Subscription, billing, and credits"""
        from .resources.subscribe import SubscribeResourceWithStreamingResponse

        return SubscribeResourceWithStreamingResponse(self._client.subscribe)

    @cached_property
    def compose(self) -> compose_resources.ComposeResourceWithStreamingResponse:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.compose import ComposeResourceWithStreamingResponse

        return ComposeResourceWithStreamingResponse(self._client.compose)

    @cached_property
    def drafts(self) -> drafts_resources.DraftsResourceWithStreamingResponse:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.drafts import DraftsResourceWithStreamingResponse

        return DraftsResourceWithStreamingResponse(self._client.drafts)

    @cached_property
    def styles(self) -> styles_resources.StylesResourceWithStreamingResponse:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.styles import StylesResourceWithStreamingResponse

        return StylesResourceWithStreamingResponse(self._client.styles)

    @cached_property
    def radar(self) -> radar_resources.RadarResourceWithStreamingResponse:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.radar import RadarResourceWithStreamingResponse

        return RadarResourceWithStreamingResponse(self._client.radar)

    @cached_property
    def monitors(self) -> monitors_resources.MonitorsResourceWithStreamingResponse:
        """X account monitoring with 1-second checks"""
        from .resources.monitors import MonitorsResourceWithStreamingResponse

        return MonitorsResourceWithStreamingResponse(self._client.monitors)

    @cached_property
    def events(self) -> events_resources.EventsResourceWithStreamingResponse:
        """Activity events from monitored accounts"""
        from .resources.events import EventsResourceWithStreamingResponse

        return EventsResourceWithStreamingResponse(self._client.events)

    @cached_property
    def extractions(self) -> extractions_resources.ExtractionsResourceWithStreamingResponse:
        """Saved or bulk data extraction (23 tool types)"""
        from .resources.extractions import ExtractionsResourceWithStreamingResponse

        return ExtractionsResourceWithStreamingResponse(self._client.extractions)

    @cached_property
    def draws(self) -> draws_resources.DrawsResourceWithStreamingResponse:
        """Giveaway draws from tweet replies"""
        from .resources.draws import DrawsResourceWithStreamingResponse

        return DrawsResourceWithStreamingResponse(self._client.draws)

    @cached_property
    def webhooks(self) -> webhooks_resources.WebhooksResourceWithStreamingResponse:
        """Webhook endpoint management and delivery"""
        from .resources.webhooks import WebhooksResourceWithStreamingResponse

        return WebhooksResourceWithStreamingResponse(self._client.webhooks)

    @cached_property
    def x(self) -> x_resources.XResourceWithStreamingResponse:
        from .resources.x import XResourceWithStreamingResponse

        return XResourceWithStreamingResponse(self._client.x)

    @cached_property
    def trends(self) -> trends_resources.TrendsResourceWithStreamingResponse:
        """Trending topics and hashtags by region"""
        from .resources.trends import TrendsResourceWithStreamingResponse

        return TrendsResourceWithStreamingResponse(self._client.trends)

    @cached_property
    def support(self) -> support_resources.SupportResourceWithStreamingResponse:
        from .resources.support import SupportResourceWithStreamingResponse

        return SupportResourceWithStreamingResponse(self._client.support)

    @cached_property
    def credits(self) -> credits_resources.CreditsResourceWithStreamingResponse:
        """Subscription, billing, and credits"""
        from .resources.credits import CreditsResourceWithStreamingResponse

        return CreditsResourceWithStreamingResponse(self._client.credits)

    @cached_property
    def guest_wallets(self) -> guest_wallets_resources.GuestWalletsResourceWithStreamingResponse:
        """Accountless prepaid access for paid read endpoints"""
        from .resources.guest_wallets import GuestWalletsResourceWithStreamingResponse

        return GuestWalletsResourceWithStreamingResponse(self._client.guest_wallets)


class AsyncXTwitterScraperWithStreamedResponse:
    _client: AsyncXTwitterScraper

    def __init__(self, client: AsyncXTwitterScraper) -> None:
        self._client = client

    @cached_property
    def account(self) -> account_resources.AsyncAccountResourceWithStreamingResponse:
        """Account info and settings"""
        from .resources.account import AsyncAccountResourceWithStreamingResponse

        return AsyncAccountResourceWithStreamingResponse(self._client.account)

    @cached_property
    def activity(self) -> activity_resources.AsyncActivityResourceWithStreamingResponse:
        """Account activity log"""
        from .resources.activity import AsyncActivityResourceWithStreamingResponse

        return AsyncActivityResourceWithStreamingResponse(self._client.activity)

    @cached_property
    def subscribe(self) -> subscribe_resources.AsyncSubscribeResourceWithStreamingResponse:
        """Subscription, billing, and credits"""
        from .resources.subscribe import AsyncSubscribeResourceWithStreamingResponse

        return AsyncSubscribeResourceWithStreamingResponse(self._client.subscribe)

    @cached_property
    def compose(self) -> compose_resources.AsyncComposeResourceWithStreamingResponse:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.compose import AsyncComposeResourceWithStreamingResponse

        return AsyncComposeResourceWithStreamingResponse(self._client.compose)

    @cached_property
    def drafts(self) -> drafts_resources.AsyncDraftsResourceWithStreamingResponse:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.drafts import AsyncDraftsResourceWithStreamingResponse

        return AsyncDraftsResourceWithStreamingResponse(self._client.drafts)

    @cached_property
    def styles(self) -> styles_resources.AsyncStylesResourceWithStreamingResponse:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.styles import AsyncStylesResourceWithStreamingResponse

        return AsyncStylesResourceWithStreamingResponse(self._client.styles)

    @cached_property
    def radar(self) -> radar_resources.AsyncRadarResourceWithStreamingResponse:
        """AI tweet composition, drafts, writing styles, and radar"""
        from .resources.radar import AsyncRadarResourceWithStreamingResponse

        return AsyncRadarResourceWithStreamingResponse(self._client.radar)

    @cached_property
    def monitors(self) -> monitors_resources.AsyncMonitorsResourceWithStreamingResponse:
        """X account monitoring with 1-second checks"""
        from .resources.monitors import AsyncMonitorsResourceWithStreamingResponse

        return AsyncMonitorsResourceWithStreamingResponse(self._client.monitors)

    @cached_property
    def events(self) -> events_resources.AsyncEventsResourceWithStreamingResponse:
        """Activity events from monitored accounts"""
        from .resources.events import AsyncEventsResourceWithStreamingResponse

        return AsyncEventsResourceWithStreamingResponse(self._client.events)

    @cached_property
    def extractions(self) -> extractions_resources.AsyncExtractionsResourceWithStreamingResponse:
        """Saved or bulk data extraction (23 tool types)"""
        from .resources.extractions import AsyncExtractionsResourceWithStreamingResponse

        return AsyncExtractionsResourceWithStreamingResponse(self._client.extractions)

    @cached_property
    def draws(self) -> draws_resources.AsyncDrawsResourceWithStreamingResponse:
        """Giveaway draws from tweet replies"""
        from .resources.draws import AsyncDrawsResourceWithStreamingResponse

        return AsyncDrawsResourceWithStreamingResponse(self._client.draws)

    @cached_property
    def webhooks(self) -> webhooks_resources.AsyncWebhooksResourceWithStreamingResponse:
        """Webhook endpoint management and delivery"""
        from .resources.webhooks import AsyncWebhooksResourceWithStreamingResponse

        return AsyncWebhooksResourceWithStreamingResponse(self._client.webhooks)

    @cached_property
    def x(self) -> x_resources.AsyncXResourceWithStreamingResponse:
        from .resources.x import AsyncXResourceWithStreamingResponse

        return AsyncXResourceWithStreamingResponse(self._client.x)

    @cached_property
    def trends(self) -> trends_resources.AsyncTrendsResourceWithStreamingResponse:
        """Trending topics and hashtags by region"""
        from .resources.trends import AsyncTrendsResourceWithStreamingResponse

        return AsyncTrendsResourceWithStreamingResponse(self._client.trends)

    @cached_property
    def support(self) -> support_resources.AsyncSupportResourceWithStreamingResponse:
        from .resources.support import AsyncSupportResourceWithStreamingResponse

        return AsyncSupportResourceWithStreamingResponse(self._client.support)

    @cached_property
    def credits(self) -> credits_resources.AsyncCreditsResourceWithStreamingResponse:
        """Subscription, billing, and credits"""
        from .resources.credits import AsyncCreditsResourceWithStreamingResponse

        return AsyncCreditsResourceWithStreamingResponse(self._client.credits)

    @cached_property
    def guest_wallets(self) -> guest_wallets_resources.AsyncGuestWalletsResourceWithStreamingResponse:
        """Accountless prepaid access for paid read endpoints"""
        from .resources.guest_wallets import AsyncGuestWalletsResourceWithStreamingResponse

        return AsyncGuestWalletsResourceWithStreamingResponse(self._client.guest_wallets)


Client = XTwitterScraper

AsyncClient = AsyncXTwitterScraper

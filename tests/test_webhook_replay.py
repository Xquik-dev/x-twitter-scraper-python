# SPDX-FileCopyrightText: 2026 Xquik contributors
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
from http import HTTPStatus
from typing import Union
from datetime import datetime, timezone

import httpx
import pytest

from x_twitter_scraper import XTwitterScraper, AsyncXTwitterScraper
from tests.mock_api_server import RESPONSES
from x_twitter_scraper.types import WebhookReplayResponse

windows = pytest.mark.parametrize(
    ("start", "end", "sent"),
    [
        ("2026-12-10T09:00:00Z", "2026-12-10T10:00:00Z", ("2026-12-10T09:00:00Z", "2026-12-10T10:00:00Z")),
        (
            datetime(2026, 12, 10, 9, tzinfo=timezone.utc),
            datetime(2026, 12, 10, 10, tzinfo=timezone.utc),
            ("2026-12-10T09:00:00+00:00", "2026-12-10T10:00:00+00:00"),
        ),
    ],
    ids=["text", "datetime"],
)


@pytest.fixture(autouse=True)
def queued_response(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(RESPONSES, WebhookReplayResponse, (HTTPStatus.OK, b'{"queued":3}', "application/json"))


def assert_replay(request: httpx.Request, webhook: WebhookReplayResponse, sent: tuple[str, str]) -> None:
    assert request.method == "POST"
    assert request.url.path.endswith("/webhooks/42/replay")
    assert request.headers["x-api-key"] == "My API Key"
    assert request.headers["Authorization"] == "Bearer My Bearer Token"
    assert json.loads(request.content) == {
        "from": sent[0],
        "to": sent[1],
        "status": "delivered",
        "eventTypes": ["tweet.new", "post.reply.new"],
    }
    assert webhook.queued == 3


@windows
@pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])
def test_replay_sends_the_window(
    client: XTwitterScraper, start: Union[str, datetime], end: Union[str, datetime], sent: tuple[str, str]
) -> None:
    response = client.webhooks.with_raw_response.replay(
        "42", from_=start, to=end, status="delivered", event_types=["tweet.new", "post.reply.new"]
    )
    assert_replay(response.http_request, response.parse(), sent)


@windows
@pytest.mark.parametrize(
    "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
)
async def test_async_replay_sends_the_window(
    async_client: AsyncXTwitterScraper, start: Union[str, datetime], end: Union[str, datetime], sent: tuple[str, str]
) -> None:
    response = await async_client.webhooks.with_raw_response.replay(
        "42", from_=start, to=end, status="delivered", event_types=["tweet.new", "post.reply.new"]
    )
    assert_replay(response.http_request, await response.parse(), sent)


def test_replay_leaves_out_omitted_event_types(client: XTwitterScraper) -> None:
    response = client.webhooks.with_raw_response.replay(
        "42", from_="2026-12-10T09:00:00Z", to="2026-12-10T10:00:00Z", status="all"
    )
    assert json.loads(response.http_request.content) == {
        "from": "2026-12-10T09:00:00Z",
        "to": "2026-12-10T10:00:00Z",
        "status": "all",
    }

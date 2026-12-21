# SPDX-FileCopyrightText: 2026 Xquik contributors
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
from http import HTTPStatus

import pytest

from x_twitter_scraper import XTwitterScraper, AsyncXTwitterScraper
from tests.mock_api_server import RESPONSES
from x_twitter_scraper.types.x import TweetListResponse

pytestmark = pytest.mark.parametrize(
    ("ids", "unprocessed_ids"),
    [("20,24,bad", None), ("20,24,bad,23,21", ["23", "21"])],
)


@pytest.fixture(autouse=True)
def batch_response(monkeypatch: pytest.MonkeyPatch, unprocessed_ids: list[str] | None) -> None:
    tweet = {
        "id": "20",
        "text": "post 20",
        "bookmarkCount": 0,
        "likeCount": 0,
        "quoteCount": 0,
        "replyCount": 0,
        "retweetCount": 0,
        "viewCount": 0,
    }
    body: dict[str, object] = {
        "tweets": [tweet],
        "has_next_page": False,
        "next_cursor": "",
        "failed_ids": ["24"],
        "skipped": [{"entry": "bad", "reason": "invalid_tweet_id"}],
    }
    if unprocessed_ids is not None:
        body["unprocessed_ids"] = unprocessed_ids
    monkeypatch.setitem(RESPONSES, TweetListResponse, (HTTPStatus.OK, json.dumps(body).encode(), "application/json"))


def assert_batch(response: TweetListResponse, unprocessed_ids: list[str] | None) -> None:
    assert response.unprocessed_ids == unprocessed_ids
    assert response.failed_ids == ["24"]
    assert response.skipped is not None
    assert [item.entry for item in response.skipped] == ["bad"]
    assert [tweet.id for tweet in response.tweets] == ["20"]
    assert ("unprocessed_ids" in response.to_dict()) is (unprocessed_ids is not None)


@pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])
def test_batch_credits(client: XTwitterScraper, ids: str, unprocessed_ids: list[str] | None) -> None:
    response = client.x.tweets.with_raw_response.list(ids=ids)
    assert dict(response.http_request.url.params) == {"ids": ids}
    assert_batch(response.parse(), unprocessed_ids)


@pytest.mark.parametrize(
    "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
)
async def test_async_batch_credits(
    async_client: AsyncXTwitterScraper, ids: str, unprocessed_ids: list[str] | None
) -> None:
    response = await async_client.x.tweets.with_raw_response.list(ids=ids)
    assert dict(response.http_request.url.params) == {"ids": ids}
    assert_batch(await response.parse(), unprocessed_ids)

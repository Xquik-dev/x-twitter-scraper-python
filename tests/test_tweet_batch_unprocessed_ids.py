# SPDX-FileCopyrightText: 2026 Xquik contributors
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from typing import Any, Dict, List, Optional

import pytest

from tests.utils import send_with_mock_transport
from x_twitter_scraper.types.x import TweetListResponse

pytestmark = [
    pytest.mark.parametrize("asynchronous", [False, True]),
    pytest.mark.parametrize("unprocessed_ids", [None, ["21", "22"]]),
]


async def test_tweet_batch_reads_the_posts_credits_did_not_cover(
    asynchronous: bool, unprocessed_ids: Optional[List[str]]
) -> None:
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
    body: Dict[str, Any] = {"tweets": [tweet], "has_next_page": False, "next_cursor": ""}
    if unprocessed_ids is not None:
        body["unprocessed_ids"] = unprocessed_ids

    request, response = await send_with_mock_transport(
        lambda client: client.x.tweets.list(ids="20,21,22"),
        lambda client: client.x.tweets.list(ids="20,21,22"),
        body,
        asynchronous,
    )

    assert isinstance(response, TweetListResponse)
    assert dict(request.url.params) == {"ids": "20,21,22"}
    assert response.unprocessed_ids == unprocessed_ids
    assert [tweet.id for tweet in response.tweets] == ["20"]

# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Dict, Optional

import pytest

from tests.utils import send_with_mock_transport
from x_twitter_scraper.types.x import TweetAuthor


def _author_payload(followers: Optional[int], verified: Optional[bool]) -> Dict[str, object]:
    payload: Dict[str, object] = {
        "id": "11348282",
        "name": "NASA",
        "username": "NASA",
    }
    if followers is not None:
        payload["followers"] = followers
    if verified is not None:
        payload["verified"] = verified
    return payload


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize(
    ("followers", "verified"),
    [
        (None, None),
        (0, False),
        (150000000, True),
    ],
)
async def test_tweet_author_allows_optional_followers_and_verified(
    followers: Optional[int], verified: Optional[bool], asynchronous: bool
) -> None:
    author_data = _author_payload(followers, verified)
    payload: Dict[str, object] = {
        "tweet": {
            "id": "1900000000000000001",
            "text": "Launch window open",
            "bookmarkCount": 0,
            "likeCount": 0,
            "quoteCount": 0,
            "replyCount": 0,
            "retweetCount": 0,
            "viewCount": 0,
            "author": author_data,
        },
        "author": author_data,
    }

    _, response = await send_with_mock_transport(
        lambda client: client.x.tweets.retrieve("1900000000000000001"),
        lambda client: client.x.tweets.retrieve("1900000000000000001"),
        payload,
        asynchronous,
    )

    for author in (response.author, response.tweet.author):
        assert isinstance(author, TweetAuthor)
        assert author.id == "11348282"
        assert author.name == "NASA"
        assert author.username == "NASA"
        assert author.followers == followers
        assert author.verified is verified


def test_tweet_author_constructs_without_followers_or_verified() -> None:
    author = TweetAuthor(id="11348282", name="NASA", username="NASA")
    assert author.followers is None
    assert author.verified is None

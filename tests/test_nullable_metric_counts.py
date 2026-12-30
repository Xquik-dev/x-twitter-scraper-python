# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from typing import Dict, Optional

import pytest

from tests.utils import send_with_mock_transport
from x_twitter_scraper import APIResponseValidationError

COMMUNITY_METRICS = ("likes", "newMembers", "posts", "replies", "uniquePosters")
TWEET_METRICS = ("bookmarks", "likes", "quotes", "replies", "reposts", "views")


def community_payload(counts: Dict[str, Optional[int]]) -> Dict[str, object]:
    return {
        "id": "100",
        "periodEndsAt": "2026-10-16T23:59:59.999Z",
        "metrics": {name: {"count": count, "changePercent": 0.5} for name, count in counts.items()},
    }


def insights_row(metrics: Dict[str, Optional[float]], engagements: Optional[float]) -> Dict[str, object]:
    return {
        "tweetId": "200",
        "authorId": "300",
        "authorUserName": "example",
        "createdAt": "2026-10-16T12:00:00.000Z",
        "ageHours": 2,
        "metrics": metrics,
        "engagements": engagements,
        "engagementsPerHour": None if engagements is None else engagements / 2,
        "engagementPerView": None,
        "engagementRate": None,
        "amplification": None,
        "conversation": None,
    }


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("missing", COMMUNITY_METRICS)
async def test_community_analytics_keeps_a_missing_count_apart_from_zero(missing: str, asynchronous: bool) -> None:
    counts: Dict[str, Optional[int]] = {name: None if name == missing else 0 for name in COMMUNITY_METRICS}
    _, analytics = await send_with_mock_transport(
        lambda client: client.x.communities.retrieve_analytics("100"),
        lambda client: client.x.communities.retrieve_analytics("100"),
        community_payload(counts),
        asynchronous,
    )

    metrics = analytics.metrics
    read = {
        "likes": metrics.likes.count,
        "newMembers": metrics.new_members.count,
        "posts": metrics.posts.count,
        "replies": metrics.replies.count,
        "uniquePosters": metrics.unique_posters.count,
    }
    assert read == counts
    assert metrics.likes.change_percent == 0.5


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("missing", TWEET_METRICS)
async def test_tweet_insights_keep_a_missing_count_apart_from_zero(missing: str, asynchronous: bool) -> None:
    counts: Dict[str, Optional[float]] = {name: None if name == missing else 0 for name in TWEET_METRICS}
    engagements = 0 if missing in ("bookmarks", "views") else None
    _, response = await send_with_mock_transport(
        lambda client: client.x.tweets.get_insights("200"),
        lambda client: client.x.tweets.get_insights("200"),
        {"insights": insights_row(counts, engagements)},
        asynchronous,
    )

    metrics = response.insights.metrics
    read = {
        "bookmarks": metrics.bookmarks,
        "likes": metrics.likes,
        "quotes": metrics.quotes,
        "replies": metrics.replies,
        "reposts": metrics.reposts,
        "views": metrics.views,
    }
    assert read == counts
    assert response.insights.engagements == engagements


async def test_tweet_insights_read_a_complete_report() -> None:
    counts: Dict[str, Optional[float]] = {name: position for position, name in enumerate(TWEET_METRICS, 1)}
    _, response = await send_with_mock_transport(
        lambda client: client.x.tweets.get_insights("200"),
        lambda client: client.x.tweets.get_insights("200"),
        {"insights": insights_row(counts, 14)},
        False,
    )

    assert response.insights.engagements == 14
    assert response.insights.metrics.views == 6


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("missing", COMMUNITY_METRICS)
async def test_strict_validation_needs_every_community_count(missing: str, asynchronous: bool) -> None:
    metrics: Dict[str, Dict[str, float]] = {name: {"count": 1, "changePercent": 0.5} for name in COMMUNITY_METRICS}
    del metrics[missing]["count"]
    with pytest.raises(APIResponseValidationError):
        await send_with_mock_transport(
            lambda client: client.x.communities.retrieve_analytics("100"),
            lambda client: client.x.communities.retrieve_analytics("100"),
            {"id": "100", "periodEndsAt": "2026-10-16T23:59:59.999Z", "metrics": metrics},
            asynchronous,
        )


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("missing", [*TWEET_METRICS, "engagements"])
async def test_strict_validation_needs_every_tweet_count(missing: str, asynchronous: bool) -> None:
    metrics: Dict[str, Optional[float]] = {name: 1 for name in TWEET_METRICS if name != missing}
    row = insights_row(metrics, 4)
    if missing == "engagements":
        del row["engagements"]
    with pytest.raises(APIResponseValidationError):
        await send_with_mock_transport(
            lambda client: client.x.tweets.get_insights("200"),
            lambda client: client.x.tweets.get_insights("200"),
            {"insights": row},
            asynchronous,
        )

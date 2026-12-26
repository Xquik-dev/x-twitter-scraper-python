# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from typing import Dict
from datetime import datetime, timezone

import pytest

from tests.utils import send_with_mock_transport
from x_twitter_scraper._compat import model_parse
from x_twitter_scraper.types.x import UserRetrieveInsightsResponse, UserRetrieveFollowerAuditResponse

ACCOUNT: Dict[str, object] = {
    "userId": "11348282",
    "userName": "NASA",
    "name": "NASA",
    "joinedAt": "2007-12-19T20:20:32Z",
    "profilePicture": "https://pbs.twimg.com/profile_images/1/photo.jpg",
    "verification": "government",
    "postTimes": ["2026-11-02T22:12:05Z", "2026-10-28T13:15:28Z"],
    "topPosts": [
        {
            "id": "1852301447063109847",
            "text": "Orbit",
            "createdAt": "2026-10-28T13:15:28Z",
            "likes": 14,
            "replies": 3,
            "reposts": 2,
            "quotes": 1,
            "bookmarks": 5,
            "views": 350,
            "engagements": 20,
            "media": [
                {"id": "1", "kind": "photo", "source": "https://pbs.twimg.com/media/photo.jpg"},
                {"id": "2", "kind": "video", "poster": "https://pbs.twimg.com/media/video.jpg"},
                {"id": "3", "kind": "gif", "poster": "https://pbs.twimg.com/media/gif.jpg"},
                {"id": "4", "kind": "stream-only", "media": "video", "reason": "unrated"},
            ],
        },
    ],
    "followers": 92376187,
    "following": 180,
    "posts": 73919,
    "accountAgeDays": 6449,
    "postsPrivate": False,
    "sample": {"posts": 20, "read": 22, "oldestAt": "2026-10-28T13:15:28.000Z", "newestAt": "2026-11-02T22:12:05.000Z"},
    "averages": {
        "likes": 3684.2,
        "replies": 142.7,
        "reposts": 459.8,
        "quotes": 45,
        "bookmarks": 209.7,
        "views": 785247.8,
        "engagements": 4331.7,
    },
    "medianViews": 512330,
    "engagementRate": 0.0047,
    "engagementPerView": 0.55,
    "postsPerDay": 3.8,
    "topPostId": "1852301447063109847",
}
FOLLOWER: Dict[str, object] = {
    "id": "1852412278803021824",
    "userName": "orbit_watcher",
    "name": "Orbit Watcher",
    "class": "likelyReal",
    "score": 1,
    "signals": ["noBanner"],
    "followers": 312,
    "following": 410,
    "likes": 2840,
    "posts": 1290,
    "position": 1,
    "joinedAtMs": 1561939200000,
    "pictureUrl": "https://pbs.twimg.com/profile_images/1/photo.jpg",
}
AUDIT: Dict[str, object] = {
    "account": ACCOUNT,
    "coverage": {"percent": 0.0002, "read": 200, "total": 92376187},
    "quality": {"grade": "B", "score": 71},
    "classes": [{"class": "likelyReal", "count": 122, "percent": 61}],
    "signals": [{"count": 36, "id": "defaultPicture", "percent": 18, "points": 2}],
    "arrivalBands": [{"count": 13, "from": 1, "percent": 13, "read": 100, "to": 100}],
    "cohorts": [{"count": 7, "likelyFake": 6, "percent": 3.5, "weekStartMs": 1761523200000}],
    "languages": [{"count": 141, "percent": 70.5, "value": "en"}],
    "places": [{"count": 22, "percent": 11, "value": "United States"}],
    "verified": {"count": 9, "percent": 4.5},
    "followers": [FOLLOWER],
    "topFollowers": [FOLLOWER],
}


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_a_follower_audit_reads_the_newest_followers(asynchronous: bool) -> None:
    request, _ = await send_with_mock_transport(
        lambda client: client.x.users.retrieve_follower_audit("11348282", limit=50),
        lambda client: client.x.users.retrieve_follower_audit("11348282", limit=50),
        {"audit": AUDIT},
        asynchronous,
    )

    assert request.url.path == "/api/v1/x/users/11348282/follower-audit"
    assert dict(request.url.params) == {"limit": "50"}


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_a_follower_audit_reads_its_report_into_typed_fields(asynchronous: bool) -> None:
    _, report = await send_with_mock_transport(
        lambda client: client.x.users.retrieve_follower_audit("11348282"),
        lambda client: client.x.users.retrieve_follower_audit("11348282"),
        {"audit": AUDIT},
        asynchronous,
    )

    audit = report.audit
    assert audit.quality.grade == "B"
    assert audit.classes[0].class_ == "likelyReal"
    assert audit.arrival_bands[0].from_ == 1
    assert audit.cohorts[0].week_start_ms == 1761523200000
    assert audit.top_followers[0].user_name == "orbit_watcher"
    assert audit.top_followers[0].joined_at_ms == 1561939200000
    assert audit.account.engagement_rate == 0.0047
    assert audit.account.sample.read == 22
    assert audit.account.sample.posts == 20


@pytest.mark.parametrize("strict", [False, True])
async def test_profile_and_top_posts_in_both_reports(strict: bool) -> None:
    _, response = await send_with_mock_transport(
        lambda client: client.x.users.retrieve_insights("NASA"),
        lambda client: client.x.users.retrieve_insights("NASA"),
        {"insights": ACCOUNT},
        False,
        strict_response_validation=strict,
    )
    audit = model_parse(UserRetrieveFollowerAuditResponse, {"audit": AUDIT}).audit
    for report in (response.insights, audit.account):
        assert report.name == "NASA"
        assert report.joined_at == datetime(2007, 12, 19, 20, 20, 32, tzinfo=timezone.utc)
        assert report.verification == "government"
        assert report.profile_picture == "https://pbs.twimg.com/profile_images/1/photo.jpg"
        assert report.post_times == [
            datetime(2026, 11, 2, 22, 12, 5, tzinfo=timezone.utc),
            datetime(2026, 10, 28, 13, 15, 28, tzinfo=timezone.utc),
        ]
        (post,) = report.top_posts
        assert post.id == report.top_post_id
        assert post.text == "Orbit"
        assert post.created_at == report.post_times[1]
        assert (post.likes, post.replies, post.reposts, post.quotes) == (14, 3, 2, 1)
        assert (post.bookmarks, post.views, post.engagements) == (5, 350, 20)
        photo, video, gif, stream = post.media
        assert photo.kind == "photo" and photo.source == "https://pbs.twimg.com/media/photo.jpg"
        assert video.kind == "video" and video.poster == "https://pbs.twimg.com/media/video.jpg"
        assert gif.kind == "gif" and gif.poster == "https://pbs.twimg.com/media/gif.jpg"
        assert stream.kind == "stream-only" and stream.media == "video" and stream.reason == "unrated"


def test_private_profile_has_no_sampled_posts() -> None:
    private: Dict[str, object] = {
        **ACCOUNT,
        "postsPrivate": True,
        "averages": None,
        "medianViews": None,
        "engagementRate": None,
        "engagementPerView": None,
        "postsPerDay": None,
        "sample": {"posts": 0, "read": 0, "oldestAt": None, "newestAt": None},
        "joinedAt": None,
        "profilePicture": None,
        "verification": None,
        "topPostId": None,
        "topPosts": [],
        "postTimes": [],
    }
    insights = model_parse(UserRetrieveInsightsResponse, {"insights": private}).insights
    audit = model_parse(UserRetrieveFollowerAuditResponse, {"audit": {**AUDIT, "account": private}}).audit
    for report in (insights, audit.account):
        assert report.joined_at is None
        assert report.profile_picture is None
        assert report.verification is None
        assert report.top_posts == []
        assert report.post_times == []

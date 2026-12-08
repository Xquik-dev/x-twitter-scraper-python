# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import pytest

from x_twitter_scraper.types import ExtractionJob, ExtractionJobDetail

from .utils import send_with_mock_transport


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_an_extraction_read_by_id_carries_target_and_search_fields(asynchronous: bool) -> None:
    request, extraction = await send_with_mock_transport(
        lambda client: client.extractions.retrieve("77"),
        lambda client: client.extractions.retrieve("77"),
        {
            "hasMore": False,
            "job": {
                "id": "77",
                "url": "https://dashboard.xquik.com/activity/77",
                "toolType": "tweet_search_extractor",
                "status": "completed",
                "totalResults": 1,
                "createdAt": "2026-08-23T10:00:00Z",
                "completedAt": "2026-08-23T10:02:00Z",
                "searchQuery": "xquik lang:en",
                "targetCommunityId": "1500000000000000000",
                "targetTweetId": "1900000000000000000",
                "targetUserId": "11348282",
                "targetUsername": "NASA",
            },
            "results": [],
            "pollAfterMs": 0,
            "waitUrl": "/api/v1/extractions/77?wait=10&limit=100",
        },
        asynchronous,
    )

    assert request.url.path == "/api/v1/extractions/77"
    assert isinstance(extraction.job, ExtractionJobDetail)
    assert isinstance(extraction.job, ExtractionJob)
    assert extraction.job.search_query == "xquik lang:en"
    assert extraction.job.target_community_id == "1500000000000000000"
    assert extraction.job.target_tweet_id == "1900000000000000000"
    assert extraction.job.target_user_id == "11348282"
    assert extraction.job.target_username == "NASA"

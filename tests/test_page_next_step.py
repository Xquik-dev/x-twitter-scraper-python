# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
from typing import Any, Dict, List, Type, Tuple, Optional

import pytest

from tests.utils import send_with_mock_transport
from tests.mock_api_schema import model_payloads
from x_twitter_scraper.types import x_get_notifications_response, x_get_trends_history_response
from x_twitter_scraper._compat import parse_obj
from x_twitter_scraper._models import BaseModel
from x_twitter_scraper.types.x import (
    football,
    job_search_response,
    tweet_list_response,
    space_search_response,
    tweet_search_response,
    analysis_news_response,
    analysis_brand_response,
    analysis_classify_response,
    tweet_get_replies_response,
    analysis_sentiment_response,
    dm_retrieve_history_response,
    user_retrieve_lists_response,
    analysis_viral_score_response,
    list_retrieve_search_response,
    list_retrieve_members_response,
    analysis_market_signals_response,
    list_retrieve_followers_response,
    tweet_get_retweeter_ids_response,
    user_retrieve_followers_response,
    user_retrieve_following_response,
    bookmark_retrieve_folders_response,
    user_retrieve_follower_ids_response,
    user_retrieve_following_ids_response,
    user_retrieve_list_memberships_response,
    user_retrieve_verified_followers_response,
    community_note_list_contributor_notes_response,
    community_note_list_contributor_deleted_notes_response,
)
from x_twitter_scraper.types.shared import (
    CommunityPage,
    PaginatedUsers,
    PaginatedTweets,
    ImageFilteredTweets,
    TopicFilteredTweets,
)

NEXT_STEP = "Send the same request again with cursor set to next_cursor to get the next page."
PAGES: List[Type[BaseModel]] = [
    CommunityPage,
    ImageFilteredTweets,
    PaginatedTweets,
    PaginatedUsers,
    TopicFilteredTweets,
    analysis_brand_response.AnalysisBrandResponse,
    analysis_classify_response.AnalysisClassifyResponse,
    analysis_market_signals_response.AnalysisMarketSignalsResponse,
    analysis_news_response.AnalysisNewsResponse,
    analysis_sentiment_response.AnalysisSentimentResponse,
    analysis_viral_score_response.AnalysisViralScoreResponse,
    bookmark_retrieve_folders_response.BookmarkRetrieveFoldersResponse,
    community_note_list_contributor_deleted_notes_response.CommunityNoteListContributorDeletedNotesResponse,
    community_note_list_contributor_notes_response.CommunityNoteListContributorNotesResponse,
    dm_retrieve_history_response.DmRetrieveHistoryResponse,
    football.SportsGamePosts,
    job_search_response.JobSearchResponse,
    list_retrieve_followers_response.UserListCoverageResponse,
    list_retrieve_followers_response.UserListPage,
    list_retrieve_members_response.UserListCoverageResponse,
    list_retrieve_members_response.UserListPage,
    list_retrieve_search_response.ListRetrieveSearchResponse,
    space_search_response.SpaceSearchResponse,
    tweet_get_replies_response.TweetGetRepliesResponse,
    tweet_get_retweeter_ids_response.TweetGetRetweeterIdsResponse,
    tweet_list_response.TweetListResponse,
    tweet_search_response.TweetSearchCoverageResponse,
    user_retrieve_follower_ids_response.UserRetrieveFollowerIdsResponse,
    user_retrieve_followers_response.UserListCoverageResponse,
    user_retrieve_followers_response.UserListPage,
    user_retrieve_following_ids_response.UserRetrieveFollowingIdsResponse,
    user_retrieve_following_response.UserListCoverageResponse,
    user_retrieve_following_response.UserListPage,
    user_retrieve_list_memberships_response.UserRetrieveListMembershipsResponse,
    user_retrieve_lists_response.UserRetrieveListsResponse,
    user_retrieve_verified_followers_response.UserListCoverageResponse,
    user_retrieve_verified_followers_response.UserListPage,
    x_get_notifications_response.XGetNotificationsResponse,
    x_get_trends_history_response.XGetTrendsHistoryResponse,
]
STEPS: List[Tuple[Dict[str, object], Optional[str]]] = [({"next_step": NEXT_STEP}, NEXT_STEP), ({}, None)]


def minimal(model: Type[BaseModel]) -> Dict[str, object]:
    payload: Dict[str, object] = json.loads(model_payloads({model})[model])
    return payload


@pytest.mark.parametrize("model", PAGES, ids=lambda model: model.__name__)
@pytest.mark.parametrize(("step", "expected"), STEPS)
def test_a_page_with_more_pages_names_the_next_step(
    model: Type[BaseModel], step: Dict[str, object], expected: Optional[str]
) -> None:
    page: Any = parse_obj(model, {**minimal(model), **step})

    assert page.next_step == expected


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize(("step", "expected"), STEPS)
async def test_a_search_page_names_the_next_step(
    step: Dict[str, object], expected: Optional[str], asynchronous: bool
) -> None:
    page: Dict[str, object] = {
        "has_next_page": bool(step),
        "next_cursor": "DAACCgACGRElMJcAAA" if step else "",
        "tweets": [],
        **step,
    }
    _, result = await send_with_mock_transport(
        lambda client: client.x.tweets.search(q="rust"),
        lambda client: client.x.tweets.search(q="rust"),
        page,
        asynchronous,
    )

    assert result.next_step == expected

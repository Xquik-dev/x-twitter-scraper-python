# SPDX-FileCopyrightText: 2026 Xquik contributors
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from typing import Optional

import pytest

from tests.utils import send_with_mock_transport
from x_twitter_scraper.types.x import TweetListTopParams

pytestmark = [
    pytest.mark.parametrize("asynchronous", [False, True]),
    pytest.mark.parametrize("budget", [None, 0, 9000]),
]


async def test_top_tweets_send_the_budget_only_as_a_header(asynchronous: bool, budget: Optional[int]) -> None:
    params: TweetListTopParams = {"fields": "id,text", "page_size": 5}
    if budget is not None:
        params["page_budget_ms"] = budget

    request, _ = await send_with_mock_transport(
        lambda client: client.x.tweets.list_top(**params),
        lambda client: client.x.tweets.list_top(**params),
        {"tweets": [], "has_next_page": False, "next_cursor": ""},
        asynchronous,
    )

    assert request.headers.get("X-Xquik-Page-Budget-Ms") == (None if budget is None else str(budget))
    assert dict(request.url.params) == {"fields": "id,text", "pageSize": "5"}

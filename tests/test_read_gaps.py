# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import pytest

from tests.utils import send_with_mock_transport
from tests.test_follower_audit import AUDIT, ACCOUNT


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("unavailable", [None, ["30"]])
async def test_batch_keeps_unavailable_ids_separate(asynchronous: bool, unavailable: list[str] | None) -> None:
    ids = "20,21" if unavailable is None else "20,30,21"
    body: dict[str, object] = {
        "tweets": [],
        "has_next_page": False,
        "next_cursor": "",
        "failed_ids": ["20"],
        "unprocessed_ids": ["21"],
    }
    if unavailable is not None:
        body["unavailable_ids"] = unavailable
    _, page = await send_with_mock_transport(
        lambda client: client.x.tweets.list(ids=ids),
        lambda client: client.x.tweets.list(ids=ids),
        body,
        asynchronous,
    )
    assert page.unavailable_ids == unavailable
    assert page.failed_ids == ["20"]
    assert page.unprocessed_ids == ["21"]


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("hidden", [None, 3])
async def test_hidden_reposters(asynchronous: bool, hidden: int | None) -> None:
    page: dict[str, object] = {"has_next_page": False, "next_cursor": ""}
    if hidden is not None:
        page["hiddenUsers"] = hidden
    _, users = await send_with_mock_transport(
        lambda client: client.x.tweets.get_retweeters("123"),
        lambda client: client.x.tweets.get_retweeters("123"),
        {**page, "users": []},
        asynchronous,
    )
    _, ids = await send_with_mock_transport(
        lambda client: client.x.tweets.get_retweeter_ids("123"),
        lambda client: client.x.tweets.get_retweeter_ids("123"),
        {**page, "ids": []},
        asynchronous,
    )
    assert users.hidden_users == ids.hidden_users == hidden
    assert users.users == []
    assert ids.ids == []


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("unknown", [False, True])
async def test_zero_and_unknown_views(asynchronous: bool, unknown: bool) -> None:
    account: dict[str, object] = {
        **ACCOUNT,
        "averages": {"likes": 0, "replies": 0, "reposts": 0, "quotes": 0, "bookmarks": 0, "views": 0, "engagements": 0},
        "medianViews": None if unknown else 0,
        "engagementPerView": None,
    }
    report: dict[str, object] = {"insights": account}
    if unknown:
        account["unknownCounts"] = ["viewCount"]
        report["endReason"] = "stalled"
    _, result = await send_with_mock_transport(
        lambda client: client.x.users.retrieve_insights("11348282"),
        lambda client: client.x.users.retrieve_insights("11348282"),
        report,
        asynchronous,
    )
    _, audit = await send_with_mock_transport(
        lambda client: client.x.users.retrieve_follower_audit("11348282"),
        lambda client: client.x.users.retrieve_follower_audit("11348282"),
        {"audit": {**AUDIT, "account": account}},
        asynchronous,
    )
    assert result.end_reason == ("stalled" if unknown else None)
    for profile in (result.insights, audit.audit.account):
        assert profile.averages is not None
        assert profile.averages.views == 0
        assert profile.unknown_counts == (["viewCount"] if unknown else None)
        assert profile.median_views == (None if unknown else 0)

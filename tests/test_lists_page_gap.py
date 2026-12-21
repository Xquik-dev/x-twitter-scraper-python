# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
from http import HTTPStatus

import pytest

from x_twitter_scraper import XTwitterScraper, AsyncXTwitterScraper
from tests.mock_api_server import RESPONSES
from x_twitter_scraper.types.x import (
    UserRetrieveListsResponse,
    ListRetrieveSearchResponse,
    UserRetrieveListMembershipsResponse,
)

pytestmark = pytest.mark.parametrize(
    ("extra", "expected"), [({}, None), ({"hasGap": True}, True), ({"hasGap": "true"}, None)]
)


def page_body(list_id: str, extra: dict[str, object]) -> dict[str, object]:
    return {
        "lists": [{"id": list_id, "name": "NASA Centers"}],
        "has_next_page": False,
        "next_cursor": "",
        **extra,
    }


@pytest.fixture(autouse=True)
def list_pages(monkeypatch: pytest.MonkeyPatch, extra: dict[str, object]) -> None:
    for model, list_id in (
        (ListRetrieveSearchResponse, "11"),
        (UserRetrieveListsResponse, "22"),
        (UserRetrieveListMembershipsResponse, "33"),
    ):
        body = page_body(list_id, extra)
        monkeypatch.setitem(RESPONSES, model, (HTTPStatus.OK, json.dumps(body).encode(), "application/json"))


def assert_pages(
    search: ListRetrieveSearchResponse,
    owned: UserRetrieveListsResponse,
    memberships: UserRetrieveListMembershipsResponse,
    extra: dict[str, object],
    expected: bool | None,
) -> None:
    for page, list_id in ((search, "11"), (owned, "22"), (memberships, "33")):
        assert page.has_gap is expected
        assert [(item.id, item.member_count) for item in page.lists] == [(list_id, None)]
        assert page.to_dict() == page_body(list_id, extra)


@pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])
def test_list_pages(client: XTwitterScraper, extra: dict[str, object], expected: bool | None) -> None:
    assert_pages(
        client.x.lists.retrieve_search(q="nasa"),
        client.x.users.retrieve_lists(id="44"),
        client.x.users.retrieve_list_memberships(id="44"),
        extra,
        expected,
    )


@pytest.mark.parametrize(
    "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
)
async def test_async_list_pages(
    async_client: AsyncXTwitterScraper, extra: dict[str, object], expected: bool | None
) -> None:
    assert_pages(
        await async_client.x.lists.retrieve_search(q="nasa"),
        await async_client.x.users.retrieve_lists(id="44"),
        await async_client.x.users.retrieve_list_memberships(id="44"),
        extra,
        expected,
    )

# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Dict, Optional

import pytest

from tests.utils import send_with_mock_transport


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("unchecked", [None, 0, 2])
async def test_unchecked_profiles(asynchronous: bool, unchecked: Optional[int]) -> None:
    page: Dict[str, object] = {
        "users": [{"id": "1", "name": "Ada", "username": "ada"}],
        "has_next_page": True,
        "next_cursor": "next",
        "filtered_count": 1,
    }
    if unchecked is not None:
        page.update(complete=False, uncheckedCount=unchecked)

    _, search = await send_with_mock_transport(
        lambda client: client.x.users.retrieve_search(q="ada", max_followers=100),
        lambda client: client.x.users.retrieve_search(q="ada", max_followers=100),
        page,
        asynchronous,
    )
    _, followers = await send_with_mock_transport(
        lambda client: client.x.users.retrieve_followers("1", max_followers=100),
        lambda client: client.x.users.retrieve_followers("1", max_followers=100),
        page,
        asynchronous,
    )
    assert search.next_cursor == followers.next_cursor == "next"

    ids = "1,2,3,4,5" if unchecked else "1,2,5"
    _, batch = await send_with_mock_transport(
        lambda client: client.x.users.retrieve_batch(ids=ids, max_followers=100),
        lambda client: client.x.users.retrieve_batch(ids=ids, max_followers=100),
        {
            **page,
            "has_next_page": False,
            "next_cursor": "",
            "requested_count": 5 if unchecked else 3,
            "processed_count": 5 if unchecked else 3,
            "returned_count": 1,
            "failed_ids": ["5"],
            "unprocessed_ids": [],
            "unavailable_ids": [],
            "not_found_ids": [],
            "suspended_ids": [],
        },
        asynchronous,
    )
    assert batch.failed_ids == ["5"]
    assert batch.returned_count == 1
    for result in (search, followers, batch):
        assert result.complete is (None if unchecked is None else False)
        assert result.unchecked_count == unchecked
        assert ("uncheckedCount" in result.to_dict()) == (unchecked is not None)
        assert result.filtered_count == 1
        assert result.users[0].id == "1"

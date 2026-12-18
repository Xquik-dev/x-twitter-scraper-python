# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from typing import Any, Dict, List, Tuple, Optional

import pytest

from tests.utils import send_with_mock_transport

READS: List[Tuple[str, Dict[str, object], str]] = [
    ("x.lists.retrieve_search", {"q": "nasa"}, "/api/v1/x/lists/search"),
    ("x.users.retrieve_lists", {"id": "44"}, "/api/v1/x/users/44/lists"),
    ("x.users.retrieve_list_memberships", {"id": "44"}, "/api/v1/x/users/44/list-memberships"),
]


def call(client: object, method: str, arguments: Dict[str, object]) -> Any:
    target: Any = client
    for name in method.split("."):
        target = getattr(target, name)
    return target(**arguments)


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize(("method", "arguments", "path"), READS)
@pytest.mark.parametrize(("gap", "expected"), [({"hasGap": True}, True), ({}, None)])
async def test_a_lists_page_says_when_list_details_failed_to_load(
    method: str,
    arguments: Dict[str, object],
    path: str,
    gap: Dict[str, object],
    expected: Optional[bool],
    asynchronous: bool,
) -> None:
    page = {"lists": [{"id": "4143408", "name": "NASA Centers"}], "has_next_page": False, "next_cursor": ""}

    request, result = await send_with_mock_transport(
        lambda client: call(client, method, arguments),
        lambda client: call(client, method, arguments),
        {**page, **gap},
        asynchronous,
    )

    assert request.url.path == path
    assert result.has_gap is expected
    assert [(found.id, found.member_count) for found in result.lists] == [("4143408", None)]

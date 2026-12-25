# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Dict, Optional

import pytest

from tests.utils import send_with_mock_transport


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize(("early", "expected"), [({"complete": False}, False), ({}, None)])
async def test_a_search_page_says_that_it_ended_early(
    early: Dict[str, object], expected: Optional[bool], asynchronous: bool
) -> None:
    page: Dict[str, object] = {
        "has_next_page": True,
        "next_cursor": "DAACCgACGRElMJcAAA",
        "tweets": [],
        **early,
    }
    _, result = await send_with_mock_transport(
        lambda client: client.x.tweets.search(q="rust"),
        lambda client: client.x.tweets.search(q="rust"),
        page,
        asynchronous,
    )

    assert result.complete is expected

# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Dict, Optional

import pytest

from tests.utils import send_with_mock_transport

COUNTS = {"bookmarkCount": 0, "likeCount": 0, "quoteCount": 0, "replyCount": 0, "retweetCount": 0, "viewCount": 0}


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize(("post", "quoted"), [(True, True), (True, None), (None, None)])
async def test_a_post_and_its_quoted_post_say_whether_they_are_copies(
    post: Optional[bool], quoted: Optional[bool], asynchronous: bool
) -> None:
    def row(post_id: str, copy: Optional[bool]) -> Dict[str, object]:
        mark: Dict[str, object] = {} if copy is None else {"isCopy": copy}
        return {"id": post_id, "text": "hi", **COUNTS, **mark}

    page: Dict[str, object] = {
        "has_next_page": False,
        "next_cursor": "",
        "tweets": [{**row("1", post), "quoted_tweet": row("2", quoted)}],
    }
    _, result = await send_with_mock_transport(
        lambda client: client.x.tweets.search(q="rust"),
        lambda client: client.x.tweets.search(q="rust"),
        page,
        asynchronous,
    )

    tweet = result.tweets[0]
    assert tweet.is_copy == post
    assert tweet.quoted_tweet is not None
    assert tweet.quoted_tweet.is_copy == quoted

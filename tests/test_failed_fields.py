# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Dict, List, Optional

import pytest

from tests.utils import send_with_mock_transport


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize(
    ("post", "author"),
    [(["author.followers"], ["followers"]), (None, None)],
)
async def test_a_post_and_its_author_name_the_fields_they_lack(
    post: Optional[List[str]], author: Optional[List[str]], asynchronous: bool
) -> None:
    def failed(fields: Optional[List[str]]) -> Dict[str, object]:
        return {} if fields is None else {"failedFields": fields}

    page: Dict[str, object] = {
        "has_next_page": False,
        "next_cursor": "",
        "tweets": [
            {
                "id": "1",
                "text": "hi",
                "bookmarkCount": 0,
                "likeCount": 0,
                "quoteCount": 0,
                "replyCount": 0,
                "retweetCount": 0,
                "viewCount": 0,
                "author": {"id": "2", "name": "NASA", "username": "NASA", **failed(author)},
                **failed(post),
            }
        ],
    }
    _, result = await send_with_mock_transport(
        lambda client: client.x.tweets.search(q="rust"),
        lambda client: client.x.tweets.search(q="rust"),
        page,
        asynchronous,
    )

    tweet = result.tweets[0]
    assert tweet.failed_fields == post
    assert tweet.author is not None
    assert tweet.author.failed_fields == author


async def test_an_article_names_the_fields_it_lacks() -> None:
    for fields in (["author.createdAt", "author.mediaCount"], None):
        article: Dict[str, object] = {} if fields is None else {"failedFields": fields}
        for asynchronous in (False, True):
            _, result = await send_with_mock_transport(
                lambda client: client.x.get_article(tweet_id="1"),
                lambda client: client.x.get_article(tweet_id="1"),
                {"article": article},
                asynchronous,
            )
            assert result.article.failed_fields == fields

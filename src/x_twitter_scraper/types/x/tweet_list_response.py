# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import List, Optional

from ..shared.paginated_tweets import PaginatedTweets
from ..shared.skipped_tweet_entry import SkippedTweetEntry as TweetListResponseSkipped

__all__ = ["TweetListResponse", "TweetListResponseSkipped"]


class TweetListResponse(PaginatedTweets):
    skipped: Optional[List[TweetListResponseSkipped]] = None
    """Each `ids` entry that names no post, with why.

    Absent when every entry names a post.
    """

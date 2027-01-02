# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Optional

from ..._models import BaseModel
from .tweet_author import TweetAuthor
from .tweet_detail import TweetDetail

__all__ = ["TweetRetrieveResponse"]


class TweetRetrieveResponse(BaseModel):
    tweet: TweetDetail
    """Full tweet with text, engagement metrics, media, and metadata.

    A zero metric can mean X did not report the count.
    """

    author: Optional[TweetAuthor] = None
    """Author profile.

    Lookups fill a missing follower count from the author's profile when available,
    and omit fields X does not send.
    """

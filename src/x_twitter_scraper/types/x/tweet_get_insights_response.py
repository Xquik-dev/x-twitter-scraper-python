# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Optional
from datetime import datetime

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["TweetGetInsightsResponse", "Insights", "InsightsMetrics"]


class InsightsMetrics(BaseModel):
    """The public counts of one tweet.

    Any of the 6 counts can be `None` when unavailable, including views on older posts. A real zero stays 0.
    """

    bookmarks: Optional[float] = FieldInfo(...)
    """Bookmarks. `None` when unavailable. A real zero stays 0."""

    likes: Optional[float] = FieldInfo(...)
    """Likes. `None` when unavailable. A real zero stays 0."""

    quotes: Optional[float] = FieldInfo(...)
    """Quotes. `None` when unavailable. A real zero stays 0."""

    replies: Optional[float] = FieldInfo(...)
    """Replies. `None` when unavailable. A real zero stays 0."""

    reposts: Optional[float] = FieldInfo(...)
    """Reposts. `None` when unavailable. A real zero stays 0."""

    views: Optional[float] = FieldInfo(...)
    """Views. `None` when unavailable, including on older posts. A real zero stays 0."""


class Insights(BaseModel):
    """Engagement insights of one tweet.

    Engagements are likes, replies, reposts and quotes, and `None` when any of those 4 counts is missing.
    A rate is `None` when a count it needs is missing or its divisor is 0.
    """

    age_hours: Optional[float] = FieldInfo(alias="ageHours", default=None)
    """Hours since the tweet went up."""

    amplification: Optional[float] = None
    """Reposts and quotes per like."""

    author_id: Optional[str] = FieldInfo(alias="authorId", default=None)
    """ID of the author."""

    author_user_name: Optional[str] = FieldInfo(alias="authorUserName", default=None)
    """Username of the author."""

    conversation: Optional[float] = None
    """Replies per like."""

    created_at: Optional[datetime] = FieldInfo(alias="createdAt", default=None)
    """When the tweet went up."""

    engagement_per_view: Optional[float] = FieldInfo(alias="engagementPerView", default=None)
    """Engagements as a percent of views."""

    engagement_rate: Optional[float] = FieldInfo(alias="engagementRate", default=None)
    """Engagements as a percent of the author's followers."""

    engagements: Optional[float] = FieldInfo(...)
    """Likes, replies, reposts and quotes. `None` when any of those 4 counts is missing."""

    engagements_per_hour: Optional[float] = FieldInfo(alias="engagementsPerHour", default=None)
    """Engagements per hour since the tweet went up."""

    metrics: InsightsMetrics
    """The public counts of one tweet."""

    tweet_id: str = FieldInfo(alias="tweetId")
    """ID of the tweet the insights describe."""


class TweetGetInsightsResponse(BaseModel):
    insights: Insights
    """Engagement insights of one tweet.

    Engagements are likes, replies, reposts and quotes, and `None` when any of those 4
    counts is missing. A rate is `None` when a count it needs is missing or its divisor
    is 0.
    """

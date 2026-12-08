# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Optional

from pydantic import Field as FieldInfo

from .extraction_job import ExtractionJob

__all__ = ["ExtractionJobDetail"]


class ExtractionJobDetail(ExtractionJob):
    """1 extraction job with the target & search it reads."""

    search_query: Optional[str] = FieldInfo(alias="searchQuery", default=None)
    """The search the job runs, with its structured fields."""

    target_community_id: Optional[str] = FieldInfo(alias="targetCommunityId", default=None)
    """The Community the job reads."""

    target_tweet_id: Optional[str] = FieldInfo(alias="targetTweetId", default=None)
    """The post the job reads."""

    target_user_id: Optional[str] = FieldInfo(alias="targetUserId", default=None)
    """The X user ID of the account the job reads."""

    target_username: Optional[str] = FieldInfo(alias="targetUsername", default=None)
    """The username of the account the job reads."""

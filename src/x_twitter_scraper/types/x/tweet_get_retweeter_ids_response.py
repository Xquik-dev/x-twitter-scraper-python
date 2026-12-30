# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import List, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["TweetGetRetweeterIdsResponse"]


class TweetGetRetweeterIdsResponse(BaseModel):
    """A page of user IDs without profiles.

    Follow next_cursor while the response reports more pages.
    """

    has_next_page: bool

    hidden_users: Optional[int] = FieldInfo(alias="hiddenUsers", default=None)
    """Number of accounts X counted on this page without returning their profiles.

    When X lists no accounts for the post, this equals the repost count X reported.
    """

    ids: List[str]
    """X user IDs, newest relationship first."""

    next_cursor: str

    next_step: Optional[str] = None
    """What to do next.

    Only a page with more pages has it, and a final page leaves it out.
    """

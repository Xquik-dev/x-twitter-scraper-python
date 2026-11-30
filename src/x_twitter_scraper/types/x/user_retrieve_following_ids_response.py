# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import List, Optional

from ..._models import BaseModel

__all__ = ["UserRetrieveFollowingIdsResponse"]


class UserRetrieveFollowingIdsResponse(BaseModel):
    """A page of user IDs without profiles.

    Follow next_cursor while the response reports more pages.
    """

    has_next_page: bool

    ids: List[str]
    """X user IDs, newest relationship first."""

    next_cursor: str

    next_step: Optional[str] = None
    """What to do next.

    Only a page with more pages has it, and a final page leaves it out.
    """

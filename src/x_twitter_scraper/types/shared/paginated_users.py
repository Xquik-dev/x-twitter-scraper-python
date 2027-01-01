# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .user_profile import UserProfile

__all__ = ["PaginatedUsers"]


class PaginatedUsers(BaseModel):
    """Profile coverage preserves shape, billing, aliases, and filters.

    Follow next_cursor while the response reports more pages. Unprefixed cursors remain legacy.
    """

    has_next_page: bool

    next_cursor: str

    users: List[UserProfile]

    complete: Optional[Literal[False]] = None
    """Present as `False` only when `unchecked_count` is positive because a profile
    lacked a count or creation date for the requested filters.

    Confirmed matches stay in `users`. Follow `next_cursor` while `has_next_page`
    is true, and retry the same page request later to recover unchecked profiles.
    Omitted otherwise (`None`).
    """

    end_reason: Optional[Literal["stalled"]] = FieldInfo(alias="endReason", default=None)
    """Present on a last page that X cut short.

    `stalled` means X returned no new results 2 times in a row, so the list may hold more.
    """

    filtered_count: Optional[int] = None
    """Profiles confirmed not to match the requested filters.

    Present only when a profile filter is sent, and separate from `unchecked_count`.
    """

    next_step: Optional[str] = None
    """What to do next.

    Only a page with more pages has it, and a final page leaves it out.
    """

    unchecked_count: Optional[int] = FieldInfo(alias="uncheckedCount", default=None)
    """Number of profiles the requested filters could not assess because a required
    count or account creation date was missing.

    Present only when at least 1 profile could not be checked, and separate from
    `filtered_count`. Confirmed matches stay in `users`, and unchecked profiles
    cost nothing. Follow `next_cursor` while `has_next_page` is true, and retry
    the same page request later to recover unchecked profiles. Deduplicate
    recovered rows by `id`.
    """

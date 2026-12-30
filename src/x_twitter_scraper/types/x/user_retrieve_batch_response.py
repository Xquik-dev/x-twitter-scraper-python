# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from ..shared.user_profile import UserProfile

__all__ = ["UserRetrieveBatchResponse"]


class UserRetrieveBatchResponse(BaseModel):
    """Batch lookup preserves first-seen order and ignores duplicates.

    The ID lists name the requested IDs or usernames. A profile link is named by its username.
    """

    failed_ids: List[str]
    """Processed IDs that failed to load, in first-seen request order.

    They cost nothing. Retry them.
    """

    has_next_page: Literal[False]
    """Batch lookups never paginate."""

    next_cursor: str
    """Empty because batch lookups never paginate."""

    not_found_ids: List[str]
    """
    The unavailable IDs no account holds, as X answers for an account that was
    deactivated or deleted, in first-seen request order.
    """

    processed_count: int
    """Number of requested IDs included in the lookup."""

    requested_count: int
    """Number of unique IDs requested."""

    returned_count: int
    """Number of user profiles returned and charged."""

    suspended_ids: List[str]
    """The unavailable IDs of accounts X suspended, in first-seen request order."""

    unavailable_ids: List[str]
    """Processed IDs with no profile on X, in first-seen request order.

    not_found_ids and suspended_ids split them by X's answer.
    """

    unprocessed_ids: List[str]
    """Requested IDs skipped because available credits limited processing.

    Retry these IDs after adding credits.
    """

    users: List[UserProfile]

    complete: Optional[Literal[False]] = None
    """Present as `False` only when `unchecked_count` is positive because a loaded
    profile lacked a count or creation date for the requested filters.

    Confirmed matches stay in `users`. Omitted otherwise (`None`).
    """

    filtered_count: Optional[int] = None
    """Profiles confirmed not to match the requested filters.

    Present only when a profile filter is sent, and separate from `unchecked_count`.
    """

    unchecked_count: Optional[int] = FieldInfo(alias="uncheckedCount", default=None)
    """Number of profiles the requested filters could not assess because a required
    count or account creation date was missing.

    Present only when at least 1 profile could not be checked, and separate from
    `filtered_count` and `failed_ids`. Confirmed matches stay in `users` and count
    in `returned_count`. Unchecked profiles are omitted and cost nothing. Retry
    the lookup later to recover unchecked profiles and deduplicate recovered rows
    by `id`.
    """

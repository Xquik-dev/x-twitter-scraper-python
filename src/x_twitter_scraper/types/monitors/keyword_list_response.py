# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .keyword_event_type import KeywordEventType

__all__ = ["KeywordListResponse", "Monitor", "MonitorUnreadableAuthor"]


class MonitorUnreadableAuthor(BaseModel):
    since: datetime
    """When Xquik first could not read this account, in UTC."""

    username: str
    """Lowercase X username from the query."""


class Monitor(BaseModel):
    """Keyword monitor that tracks matching public X activity."""

    id: str

    created_at: datetime = FieldInfo(alias="createdAt")

    event_types: List[KeywordEventType] = FieldInfo(alias="eventTypes")
    """Array of event types to subscribe to."""

    is_active: bool = FieldInfo(alias="isActive")

    next_billing_at: datetime = FieldInfo(alias="nextBillingAt")
    """Next hourly credit charge time for this keyword query monitor."""

    query: str

    name: Optional[str] = None
    """Customer-set label of the keyword monitor, when set."""

    paused_at: Optional[datetime] = FieldInfo(alias="pausedAt", default=None)
    """When Xquik paused this keyword monitor."""

    paused_reason: Optional[Literal["insufficient_credits"]] = FieldInfo(alias="pausedReason", default=None)
    """Why Xquik paused this keyword monitor.

    The balance could not pay an hour, so add credits & resume. Absent when the
    monitor is active or you paused it yourself.
    """

    unreadable_authors: Optional[List[MonitorUnreadableAuthor]] = FieldInfo(alias="unreadableAuthors", default=None)
    """
    Accounts named with `from:` in the query that Xquik cannot read on X right now
    because they are missing, suspended, or not public. The monitor keeps checking
    the other accounts, retries each listed account every 5 minutes, and removes it
    automatically when it can be read again. Present only for monitors whose query
    names nothing but `from:` accounts, and absent when all of them can be read.
    """


class KeywordListResponse(BaseModel):
    has_more: bool = FieldInfo(alias="hasMore")

    monitors: List[Monitor]

    total: int
    """Keyword monitors on this page."""

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor", default=None)

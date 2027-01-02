# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Optional
from datetime import datetime

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["Delivery"]


class Delivery(BaseModel):
    """Webhook delivery attempt record with status and retry count."""

    id: str

    attempts: int
    """Whole number from 0."""

    created_at: datetime = FieldInfo(alias="createdAt")

    status: str

    stream_event_id: str = FieldInfo(alias="streamEventId")

    delivered_at: Optional[datetime] = FieldInfo(alias="deliveredAt", default=None)

    exhausted_at: Optional[datetime] = FieldInfo(alias="exhaustedAt", default=None)
    """
    UTC time when webhook delivery ended undelivered after the 30-day window,
    whether after failed attempts or before any attempt.
    """

    first_attempted_at: Optional[datetime] = FieldInfo(alias="firstAttemptedAt", default=None)
    """UTC time of the first delivery attempt."""

    last_error: Optional[str] = FieldInfo(alias="lastError", default=None)

    last_status_code: Optional[int] = FieldInfo(alias="lastStatusCode", default=None)

    next_retry_at: Optional[datetime] = FieldInfo(alias="nextRetryAt", default=None)
    """
    UTC time of the next scheduled retry. Omitted while an attempt is in progress or
    after delivery ends.
    """

    replay: Optional[bool] = None
    """True when this delivery came from a manual webhook replay."""

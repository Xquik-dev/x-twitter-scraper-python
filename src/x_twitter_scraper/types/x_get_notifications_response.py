# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import List, Optional

from .._models import BaseModel

__all__ = ["XGetNotificationsResponse", "Notification"]


class Notification(BaseModel):
    id: str

    message: Optional[str] = None

    timestamp: Optional[str] = None

    type: Optional[str] = None


class XGetNotificationsResponse(BaseModel):
    has_next_page: bool

    next_cursor: str

    notifications: List[Notification]

    next_step: Optional[str] = None
    """What to do next.

    Only a page with more pages has it, and a final page leaves it out.
    """

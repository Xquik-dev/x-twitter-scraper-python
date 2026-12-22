# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from typing import List, Union
from datetime import datetime
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo
from .shared.event_type import EventType
from .monitors.post_monitor import PostEventType

__all__ = ["WebhookReplayParams"]


class WebhookReplayParams(TypedDict, total=False):
    from_: Required[Annotated[Union[str, datetime], PropertyInfo(alias="from", format="iso8601")]]
    """Start of the window, included.

    An ISO 8601 time with a UTC offset within the last 30 days, matched against the
    original `occurredAt`.
    """

    status: Required[Literal["exhausted", "delivered", "all"]]
    """
    `exhausted` replays deliveries that ended without success, `delivered` replays
    accepted ones, and `all` replays both.
    """

    to: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """End of the window, excluded. An ISO 8601 time with a UTC offset."""

    event_types: Annotated[List[Union[EventType, PostEventType]], PropertyInfo(alias="eventTypes")]
    """Event types to replay. Omit it to include every type."""

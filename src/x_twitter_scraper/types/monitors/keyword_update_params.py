# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo
from .keyword_event_type import KeywordEventType

__all__ = ["KeywordUpdateParams"]


class KeywordUpdateParams(TypedDict, total=False):
    event_types: Annotated[List[KeywordEventType], PropertyInfo(alias="eventTypes")]
    """Array of event types to subscribe to."""

    is_active: Annotated[bool, PropertyInfo(alias="isActive")]

    name: Optional[str]
    """New label for the keyword monitor. Send null to remove it."""

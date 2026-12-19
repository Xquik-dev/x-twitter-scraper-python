# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from ..._models import BaseModel

__all__ = ["SkippedTweetEntry"]


class SkippedTweetEntry(BaseModel):
    entry: str
    """The entry as sent."""

    reason: str
    """Why the entry names no post."""

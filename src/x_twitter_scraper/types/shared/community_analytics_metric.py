# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["CommunityAnalyticsMetric"]


class CommunityAnalyticsMetric(BaseModel):
    """A community metric for X's latest period & its percent change."""

    change_percent: float = FieldInfo(alias="changePercent")
    """Change in percent from the same figure 1 day earlier. Values stay unrounded."""

    count: Optional[int] = FieldInfo(...)
    """Total for this metric during X's latest period.

    `None` when unavailable. A real zero stays 0.
    """

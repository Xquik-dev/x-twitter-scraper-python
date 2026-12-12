# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import List, Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .draft_detail import DraftDetail

__all__ = ["DraftListResponse"]


class DraftListResponse(BaseModel):
    drafts: List[DraftDetail]

    has_more: bool = FieldInfo(alias="hasMore")

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor", default=None)

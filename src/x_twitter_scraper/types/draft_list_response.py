# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import List, Optional

from pydantic import Field as FieldInfo

from .draft_detail import DraftDetail
from .._models import BaseModel

__all__ = ["DraftListResponse"]


class DraftListResponse(BaseModel):
    drafts: List[DraftDetail]

    has_more: bool = FieldInfo(alias="hasMore")

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor", default=None)

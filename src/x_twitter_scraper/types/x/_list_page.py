# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel


class ListPage(BaseModel):
    @property
    def has_gap(self) -> Optional[Literal[True]]:
        """True when the page reports missing List details. Otherwise None."""
        return True if getattr(self, "hasGap", None) is True else None

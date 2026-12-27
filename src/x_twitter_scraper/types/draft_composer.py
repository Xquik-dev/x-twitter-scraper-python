# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["DraftComposer", "DraftComposerImage"]


class DraftComposerImage(BaseModel):
    alt: str

    data_url: str = FieldInfo(alias="dataUrl")

    name: str


class DraftComposer(BaseModel):
    media_urls: List[str] = FieldInfo(alias="mediaUrls")

    mode: Literal["Tweet", "Reply", "Quote"]

    target: str

    account_id: Optional[str] = FieldInfo(alias="accountId", default=None)

    audience: Optional[Literal["general", "developers", "founders"]] = None

    image: Optional[DraftComposerImage] = None

    length: Optional[Literal["standard", "short"]] = None

    opening: Optional[str] = None

    style_username: Optional[str] = FieldInfo(alias="styleUsername", default=None)

    tone: Optional[Literal["default", "direct", "curious"]] = None

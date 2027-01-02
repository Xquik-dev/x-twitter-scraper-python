# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from typing import List
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["DraftCreateParams", "Composer", "ComposerImage"]


class DraftCreateParams(TypedDict, total=False):
    text: Required[str]
    """Draft text, up to 25,000 characters. An emoji counts as 2."""

    composer: Composer

    goal: Literal["engagement", "followers", "authority", "conversation"]

    topic: str


class Composer(TypedDict, total=False):
    media_urls: Required[Annotated[List[str], PropertyInfo(alias="mediaUrls")]]

    mode: Required[Literal["Tweet", "Reply", "Quote"]]

    target: Required[str]

    account_id: Annotated[str, PropertyInfo(alias="accountId")]

    audience: Literal["general", "developers", "founders"]

    image: ComposerImage

    length: Literal["standard", "short"]

    opening: str

    style_username: Annotated[str, PropertyInfo(alias="styleUsername")]

    tone: Literal["default", "direct", "curious"]


class ComposerImage(TypedDict):
    alt: str

    data_url: Annotated[str, PropertyInfo(alias="dataUrl")]

    name: str

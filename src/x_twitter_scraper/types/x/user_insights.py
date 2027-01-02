# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, Annotated, TypeAlias

from pydantic import Field as FieldInfo

from ..._utils import PropertyInfo
from ..._models import BaseModel

__all__ = ["InsightsProfile", "TopPost", "TopPostMedia", "TopPostPhoto", "TopPostVideo", "TopPostStreamOnly"]


class TopPostPhoto(BaseModel):
    id: str
    kind: Literal["photo"]
    source: str


class TopPostVideo(BaseModel):
    id: str
    kind: Literal["video", "gif"]
    poster: str


class TopPostStreamOnly(BaseModel):
    id: str
    kind: Literal["stream-only"]
    media: Literal["photo", "video", "gif"]
    reason: Literal["sensitive", "unrated"]


TopPostMedia: TypeAlias = Annotated[
    Union[TopPostPhoto, TopPostVideo, TopPostStreamOnly], PropertyInfo(discriminator="kind")
]


class TopPost(BaseModel):
    id: str
    bookmarks: float
    created_at: Optional[datetime] = FieldInfo(alias="createdAt")
    engagements: float
    likes: float
    media: List[TopPostMedia]
    quotes: float
    replies: float
    reposts: float
    text: str
    views: float


class InsightsProfile(BaseModel):
    joined_at: Optional[datetime] = FieldInfo(alias="joinedAt")
    name: str
    post_times: List[datetime] = FieldInfo(alias="postTimes")
    profile_picture: Optional[str] = FieldInfo(alias="profilePicture")
    top_posts: List[TopPost] = FieldInfo(alias="topPosts")
    verification: Optional[Literal["blue", "business", "government"]]

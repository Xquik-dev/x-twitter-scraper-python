# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._utils import PropertyInfo

__all__ = [
    "ComposeCreateParams",
    "ComposePrepareRequest",
    "ComposeRefineRequest",
    "ComposeScoreRequest",
    "ComposeTargetTextRequest",
    "ComposeTargetIdRequest",
    "ComposeHumanizeRequest",
    "ComposeThreadRequest",
    "ComposeHooksRequest",
]


class _GenerationOptions(TypedDict, total=False):
    generate: bool
    """Request drafts with compose or refine. Both default to guidance."""

    candidate_count: Annotated[int, PropertyInfo(alias="candidateCount")]
    """Try 1 to 8 candidates. The default is 4."""


class ComposePrepareRequest(_GenerationOptions, total=False):
    step: Required[Literal["compose", "generate"]]
    """The generate step always requests drafts."""

    topic: Required[str]
    """Subject for the post."""

    goal: Literal["engagement", "followers", "authority", "conversation"]
    """User goal used for one follow-up question."""

    style_username: Annotated[str, PropertyInfo(alias="styleUsername")]
    """Username from a style analysis saved to this account."""


class ComposeRefineRequest(_GenerationOptions, total=False):
    goal: Required[Literal["engagement", "followers", "authority", "conversation"]]
    """User goal interpreted against published ranking signals."""

    step: Required[Literal["refine"]]

    tone: Required[str]
    """Requested writing tone."""

    topic: Required[str]
    """Subject to refine into a post."""

    additional_context: Annotated[str, PropertyInfo(alias="additionalContext")]
    """Audience, constraints, sources, or other writing context."""

    call_to_action: Annotated[str, PropertyInfo(alias="callToAction")]
    """Specific action the draft should request."""

    media_type: Annotated[Literal["photo", "video", "none"], PropertyInfo(alias="mediaType")]
    """Planned media type."""


class ComposeScoreRequest(TypedDict, total=False):
    draft: Required[str]
    """Full post text. The endpoint never assigns a ranking score."""

    step: Required[Literal["score"]]

    has_link: Annotated[bool, PropertyInfo(alias="hasLink")]
    """Accepted for backward compatibility. No guidance uses it."""

    has_media: Annotated[bool, PropertyInfo(alias="hasMedia")]
    """Accepted for backward compatibility. Text checks ignore this field."""


class _WritingOptions(TypedDict, total=False):
    additional_context: Annotated[str, PropertyInfo(alias="additionalContext")]
    """Extra facts or instructions, up to 1000 characters."""

    style_username: Annotated[str, PropertyInfo(alias="styleUsername")]
    """A username with a saved style, up to 64 characters."""

    tone: str
    """How the text should sound, up to 500 characters."""


class ComposeTargetTextRequest(_WritingOptions, total=False):
    step: Required[Literal["reply", "quote"]]

    target_text: Required[Annotated[str, PropertyInfo(alias="targetText")]]
    """The post to answer or quote, up to 1000 characters."""


class ComposeTargetIdRequest(_WritingOptions, total=False):
    step: Required[Literal["reply", "quote"]]

    tweet_id: Required[Annotated[str, PropertyInfo(alias="tweetId")]]
    """The ID of a post in your gallery, up to 19 digits."""


class ComposeHumanizeRequest(_WritingOptions, total=False):
    step: Required[Literal["humanize"]]

    draft: Required[str]
    """The draft to rewrite, up to 1000 characters."""


class ComposeThreadRequest(_WritingOptions, total=False):
    step: Required[Literal["thread"]]

    topic: Required[str]
    """The thread topic, up to 1000 characters."""

    count: int
    """Write 2 to 7 connected posts. The default is 3."""


class ComposeHooksRequest(_WritingOptions, total=False):
    step: Required[Literal["hooks"]]

    topic: Required[str]
    """The topic for the opening lines, up to 1000 characters."""

    count: int
    """Write 3 to 5 openings. The default is 3."""


ComposeCreateParams: TypeAlias = Union[
    ComposePrepareRequest,
    ComposeRefineRequest,
    ComposeScoreRequest,
    ComposeTargetTextRequest,
    ComposeTargetIdRequest,
    ComposeHumanizeRequest,
    ComposeThreadRequest,
    ComposeHooksRequest,
]

# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import re
from typing import Any, cast
from typing_extensions import Literal, overload

import httpx

from ..types import compose_create_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import required_args, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.compose_create_response import (
    ComposeScoreResult,
    ComposeRefineResult,
    ComposePrepareResult,
    ComposeWritingResult,
    ComposeCreateResponse,
    ComposeGenerationResult,
)

__all__ = ["ComposeResource", "AsyncComposeResource"]


def _validate_options(
    step: str,
    candidate_count: int | Omit,
    count: int | Omit,
    target_text: str | Omit,
    tweet_id: str | Omit,
) -> None:
    if step in ("reply", "quote"):
        if isinstance(target_text, Omit) == isinstance(tweet_id, Omit):
            raise ValueError("Provide exactly one of target_text or tweet_id")
        if isinstance(tweet_id, str) and not re.fullmatch(r"[1-9][0-9]{0,18}", tweet_id):
            raise ValueError("tweet_id must have 1 to 19 digits and no leading zero")
    if not isinstance(candidate_count, Omit) and (type(candidate_count) is not int or not 1 <= candidate_count <= 8):
        raise ValueError("candidate_count must be an integer from 1 to 8")
    if not isinstance(count, Omit):
        low, high = (2, 7) if step == "thread" else (3, 5)
        if type(count) is not int or not low <= count <= high:
            raise ValueError(f"count must be an integer from {low} to {high} for {step}")


class ComposeResource(SyncAPIResource):
    """AI tweet composition, drafts, writing styles, and radar"""

    @cached_property
    def with_raw_response(self) -> ComposeResourceWithRawResponse:
        """
        Prefix for any HTTP method call that returns the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Xquik-dev/x-twitter-scraper-python#accessing-raw-response-data
        """
        return ComposeResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ComposeResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Xquik-dev/x-twitter-scraper-python#with_streaming_response
        """
        return ComposeResourceWithStreamingResponse(self)

    @overload
    def create(
        self,
        *,
        step: Literal["compose"],
        topic: str,
        goal: Literal["engagement", "followers", "authority", "conversation"] | Omit = omit,
        style_username: str | Omit = omit,
        generate: bool | Omit = omit,
        candidate_count: int | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposePrepareResult | ComposeGenerationResult:
        """Plan a post for free or set generate=True to request drafts. Try 1 to 8 candidates, by default 4."""
        ...

    @overload
    def create(
        self,
        *,
        step: Literal["generate"],
        topic: str,
        goal: Literal["engagement", "followers", "authority", "conversation"] | Omit = omit,
        style_username: str | Omit = omit,
        generate: bool | Omit = omit,
        candidate_count: int | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposeGenerationResult:
        """Request drafts even if generate is false. Try 1 to 8 candidates, by default 4."""
        ...

    @overload
    def create(
        self,
        *,
        step: Literal["refine"],
        topic: str,
        goal: Literal["engagement", "followers", "authority", "conversation"],
        tone: str,
        additional_context: str | Omit = omit,
        call_to_action: str | Omit = omit,
        media_type: Literal["photo", "video", "none"] | Omit = omit,
        generate: bool | Omit = omit,
        candidate_count: int | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposeRefineResult | ComposeGenerationResult:
        """Revise a plan for free or set generate=True to try 1 to 8 drafts. The default is 4."""
        ...

    @overload
    def create(
        self,
        *,
        step: Literal["score"],
        draft: str,
        has_link: bool | Omit = omit,
        has_media: bool | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposeScoreResult:
        """Check the draft text. The check ignores has_link and has_media."""
        ...

    @overload
    def create(
        self,
        *,
        step: Literal["reply", "quote"],
        target_text: str,
        additional_context: str | Omit = omit,
        style_username: str | Omit = omit,
        tone: str | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposeWritingResult:
        """Reply to or quote a post by its text."""
        ...

    @overload
    def create(
        self,
        *,
        step: Literal["reply", "quote"],
        tweet_id: str,
        additional_context: str | Omit = omit,
        style_username: str | Omit = omit,
        tone: str | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposeWritingResult:
        """Reply to or quote a post saved in your gallery."""
        ...

    @overload
    def create(
        self,
        *,
        step: Literal["humanize"],
        draft: str,
        additional_context: str | Omit = omit,
        style_username: str | Omit = omit,
        tone: str | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposeWritingResult:
        """Rewrite a draft and compare its scores before and after the edit."""
        ...

    @overload
    def create(
        self,
        *,
        step: Literal["thread", "hooks"],
        topic: str,
        count: int | Omit = omit,
        additional_context: str | Omit = omit,
        style_username: str | Omit = omit,
        tone: str | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposeWritingResult:
        """Write 2 to 7 connected posts or 3 to 5 openings. Both default to 3."""
        ...

    @required_args(["step", "topic"], ["step", "draft"], ["step", "target_text"], ["step", "tweet_id"])
    def create(
        self,
        *,
        step: Literal["compose", "generate", "refine", "score", "reply", "quote", "humanize", "thread", "hooks"],
        generate: bool | Omit = omit,
        candidate_count: int | Omit = omit,
        target_text: str | Omit = omit,
        tweet_id: str | Omit = omit,
        count: int | Omit = omit,
        topic: str | Omit = omit,
        goal: Literal["engagement", "followers", "authority", "conversation"] | Omit = omit,
        style_username: str | Omit = omit,
        tone: str | Omit = omit,
        additional_context: str | Omit = omit,
        call_to_action: str | Omit = omit,
        media_type: Literal["photo", "video", "none"] | Omit = omit,
        draft: str | Omit = omit,
        has_link: bool | Omit = omit,
        has_media: bool | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposeCreateResponse:
        """Plan or check a post for free. Each complete generation costs 1 credit.

        Use generate or set generate=True on compose or refine to request drafts.
        Choose reply or quote with either target_text or a saved tweet_id.
        Use humanize for a rewrite, thread for connected posts or hooks for openings.
        """
        _validate_options(step, candidate_count, count, target_text, tweet_id)
        return cast(
            ComposeCreateResponse,
            self._post(
                "/compose",
                body=maybe_transform(
                    {
                        "step": step,
                        "generate": generate,
                        "candidate_count": candidate_count,
                        "target_text": target_text,
                        "tweet_id": tweet_id,
                        "count": count,
                        "topic": topic,
                        "goal": goal,
                        "style_username": style_username,
                        "tone": tone,
                        "additional_context": additional_context,
                        "call_to_action": call_to_action,
                        "media_type": media_type,
                        "draft": draft,
                        "has_link": has_link,
                        "has_media": has_media,
                    },
                    compose_create_params.ComposeCreateParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(Any, ComposeCreateResponse),
            ),
        )


class AsyncComposeResource(AsyncAPIResource):
    """AI tweet composition, drafts, writing styles, and radar"""

    @cached_property
    def with_raw_response(self) -> AsyncComposeResourceWithRawResponse:
        """
        Prefix for any HTTP method call that returns the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Xquik-dev/x-twitter-scraper-python#accessing-raw-response-data
        """
        return AsyncComposeResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncComposeResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Xquik-dev/x-twitter-scraper-python#with_streaming_response
        """
        return AsyncComposeResourceWithStreamingResponse(self)

    @overload
    async def create(
        self,
        *,
        step: Literal["compose"],
        topic: str,
        goal: Literal["engagement", "followers", "authority", "conversation"] | Omit = omit,
        style_username: str | Omit = omit,
        generate: bool | Omit = omit,
        candidate_count: int | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposePrepareResult | ComposeGenerationResult:
        """Plan a post for free or set generate=True to request drafts. Try 1 to 8 candidates, by default 4."""
        ...

    @overload
    async def create(
        self,
        *,
        step: Literal["generate"],
        topic: str,
        goal: Literal["engagement", "followers", "authority", "conversation"] | Omit = omit,
        style_username: str | Omit = omit,
        generate: bool | Omit = omit,
        candidate_count: int | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposeGenerationResult:
        """Request drafts even if generate is false. Try 1 to 8 candidates, by default 4."""
        ...

    @overload
    async def create(
        self,
        *,
        step: Literal["refine"],
        topic: str,
        goal: Literal["engagement", "followers", "authority", "conversation"],
        tone: str,
        additional_context: str | Omit = omit,
        call_to_action: str | Omit = omit,
        media_type: Literal["photo", "video", "none"] | Omit = omit,
        generate: bool | Omit = omit,
        candidate_count: int | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposeRefineResult | ComposeGenerationResult:
        """Revise a plan for free or set generate=True to try 1 to 8 drafts. The default is 4."""
        ...

    @overload
    async def create(
        self,
        *,
        step: Literal["score"],
        draft: str,
        has_link: bool | Omit = omit,
        has_media: bool | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposeScoreResult:
        """Check the draft text. The check ignores has_link and has_media."""
        ...

    @overload
    async def create(
        self,
        *,
        step: Literal["reply", "quote"],
        target_text: str,
        additional_context: str | Omit = omit,
        style_username: str | Omit = omit,
        tone: str | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposeWritingResult:
        """Reply to or quote a post by its text."""
        ...

    @overload
    async def create(
        self,
        *,
        step: Literal["reply", "quote"],
        tweet_id: str,
        additional_context: str | Omit = omit,
        style_username: str | Omit = omit,
        tone: str | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposeWritingResult:
        """Reply to or quote a post saved in your gallery."""
        ...

    @overload
    async def create(
        self,
        *,
        step: Literal["humanize"],
        draft: str,
        additional_context: str | Omit = omit,
        style_username: str | Omit = omit,
        tone: str | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposeWritingResult:
        """Rewrite a draft and compare its scores before and after the edit."""
        ...

    @overload
    async def create(
        self,
        *,
        step: Literal["thread", "hooks"],
        topic: str,
        count: int | Omit = omit,
        additional_context: str | Omit = omit,
        style_username: str | Omit = omit,
        tone: str | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposeWritingResult:
        """Write 2 to 7 connected posts or 3 to 5 openings. Both default to 3."""
        ...

    @required_args(["step", "topic"], ["step", "draft"], ["step", "target_text"], ["step", "tweet_id"])
    async def create(
        self,
        *,
        step: Literal["compose", "generate", "refine", "score", "reply", "quote", "humanize", "thread", "hooks"],
        generate: bool | Omit = omit,
        candidate_count: int | Omit = omit,
        target_text: str | Omit = omit,
        tweet_id: str | Omit = omit,
        count: int | Omit = omit,
        topic: str | Omit = omit,
        goal: Literal["engagement", "followers", "authority", "conversation"] | Omit = omit,
        style_username: str | Omit = omit,
        tone: str | Omit = omit,
        additional_context: str | Omit = omit,
        call_to_action: str | Omit = omit,
        media_type: Literal["photo", "video", "none"] | Omit = omit,
        draft: str | Omit = omit,
        has_link: bool | Omit = omit,
        has_media: bool | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ComposeCreateResponse:
        """Plan or check a post for free. Each complete generation costs 1 credit.

        Use generate or set generate=True on compose or refine to request drafts.
        Choose reply or quote with either target_text or a saved tweet_id.
        Use humanize for a rewrite, thread for connected posts or hooks for openings.
        """
        _validate_options(step, candidate_count, count, target_text, tweet_id)
        return cast(
            ComposeCreateResponse,
            await self._post(
                "/compose",
                body=await async_maybe_transform(
                    {
                        "step": step,
                        "generate": generate,
                        "candidate_count": candidate_count,
                        "target_text": target_text,
                        "tweet_id": tweet_id,
                        "count": count,
                        "topic": topic,
                        "goal": goal,
                        "style_username": style_username,
                        "tone": tone,
                        "additional_context": additional_context,
                        "call_to_action": call_to_action,
                        "media_type": media_type,
                        "draft": draft,
                        "has_link": has_link,
                        "has_media": has_media,
                    },
                    compose_create_params.ComposeCreateParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(Any, ComposeCreateResponse),
            ),
        )


class ComposeResourceWithRawResponse:
    def __init__(self, compose: ComposeResource) -> None:
        self._compose = compose

        self.create = to_raw_response_wrapper(
            compose.create,
        )


class AsyncComposeResourceWithRawResponse:
    def __init__(self, compose: AsyncComposeResource) -> None:
        self._compose = compose

        self.create = async_to_raw_response_wrapper(
            compose.create,
        )


class ComposeResourceWithStreamingResponse:
    def __init__(self, compose: ComposeResource) -> None:
        self._compose = compose

        self.create = to_streamed_response_wrapper(
            compose.create,
        )


class AsyncComposeResourceWithStreamingResponse:
    def __init__(self, compose: AsyncComposeResource) -> None:
        self._compose = compose

        self.create = async_to_streamed_response_wrapper(
            compose.create,
        )

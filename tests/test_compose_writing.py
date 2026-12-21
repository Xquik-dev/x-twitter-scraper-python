# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
from typing import Callable
from typing_extensions import Literal

import pytest

from tests.utils import send_with_mock_transport
from x_twitter_scraper import XTwitterScraper
from tests.mock_api_schema import model_payloads
from x_twitter_scraper.types.compose_create_response import (
    ComposeRefineResult,
    ComposePrepareResult,
    ComposeRefineFallback,
    ComposePrepareFallback,
    ComposeGenerationResult,
)

POST = "How do you find the slowest part of a query?"
TOPIC = "Reading a query plan"
POST_ID = "1900000000000000000"
SCORES = {"deberta": 68.5, "modernbert": 79, "roberta": 86}
DRAFT = {
    "text": "Compare the estimated row count with the actual count for each step.",
    "humanScore": 77.5,
    "detectorScores": SCORES,
    "voiceGate": {"passed": True, "score": 93.5},
}
GENERATED = {"generated": True, "creditsCharged": 1, "drafts": [DRAFT]}
FALLBACK: dict[str, object] = {"generated": False, "creditsCharged": 0, "drafts": [], "fallbackReason": "detector_unavailable"}


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("step", ["reply", "quote"])
async def test_target_text_and_gallery_id_are_alternatives(step: Literal["reply", "quote"], asynchronous: bool) -> None:
    payload = {"step": step, **GENERATED}
    request, result = await send_with_mock_transport(
        lambda client: client.compose.create(
            step=step, target_text=POST, style_username="example", additional_context="Check row counts", tone="direct"
        ),
        lambda client: client.compose.create(
            step=step, target_text=POST, style_username="example", additional_context="Check row counts", tone="direct"
        ),
        payload,
        asynchronous,
        "POST",
    )
    assert request.url.path == "/api/v1/compose"
    assert json.loads(request.content) == {
        "step": step,
        "targetText": POST,
        "styleUsername": "example",
        "additionalContext": "Check row counts",
        "tone": "direct",
    }
    assert result.step == step
    assert result.generated and result.credits_charged == 1
    assert result.before is None and result.fallback_reason is None
    draft = result.drafts[0]
    assert draft.text == DRAFT["text"]
    assert draft.human_score == 77.5
    assert draft.voice_gate.passed and draft.voice_gate.score == 93.5
    assert draft.detector_scores.deberta == 68.5
    assert draft.detector_scores.modernbert == 79
    assert draft.detector_scores.roberta == 86
    assert result.to_dict() == payload

    request, result = await send_with_mock_transport(
        lambda client: client.compose.create(step=step, tweet_id=POST_ID),
        lambda client: client.compose.create(step=step, tweet_id=POST_ID),
        payload,
        asynchronous,
        "POST",
    )
    assert json.loads(request.content) == {"step": step, "tweetId": POST_ID}
    assert result.step == step


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_humanize_keeps_the_original_scores(asynchronous: bool) -> None:
    before = {"humanScore": 17, "detectorScores": {"deberta": 12, "modernbert": 18, "roberta": 21}}
    payload = {"step": "humanize", "before": before, **GENERATED}
    request, result = await send_with_mock_transport(
        lambda client: client.compose.create(step="humanize", draft=POST, tone="plain"),
        lambda client: client.compose.create(step="humanize", draft=POST, tone="plain"),
        payload,
        asynchronous,
        "POST",
    )
    assert json.loads(request.content) == {"step": "humanize", "draft": POST, "tone": "plain"}
    assert result.before is not None
    assert result.before.human_score == 17
    assert result.before.detector_scores.roberta == 21
    assert result.drafts[0].human_score == 77.5
    assert result.to_dict() == payload


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize(("step", "count"), [("thread", 2), ("thread", 7), ("hooks", 3), ("hooks", 5)])
async def test_count_and_post_order(step: Literal["thread", "hooks"], count: int, asynchronous: bool) -> None:
    posts = [f"Step {index + 1} compares row counts in the query plan." for index in range(count)]
    payload = {"step": step, **GENERATED, "drafts": [{**DRAFT, "text": post} for post in posts]}
    request, result = await send_with_mock_transport(
        lambda client: client.compose.create(step=step, topic=TOPIC, count=count),
        lambda client: client.compose.create(step=step, topic=TOPIC, count=count),
        payload,
        asynchronous,
        "POST",
    )
    assert json.loads(request.content) == {"step": step, "topic": TOPIC, "count": count}
    assert [draft.text for draft in result.drafts] == posts
    assert result.credits_charged == 1


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("step", ["thread", "hooks"])
@pytest.mark.parametrize(
    "reason",
    ["unconfigured", "inference_unavailable", "detector_unavailable", "voice_gate_unavailable", "all_candidates_rejected"],
)
async def test_writing_leaves_count_to_the_server_and_needs_no_next_step(
    step: Literal["thread", "hooks"], reason: str, asynchronous: bool
) -> None:
    payload = {"step": step, **FALLBACK, "fallbackReason": reason}
    request, result = await send_with_mock_transport(
        lambda client: client.compose.create(step=step, topic=TOPIC),
        lambda client: client.compose.create(step=step, topic=TOPIC),
        payload,
        asynchronous,
        "POST",
    )
    assert json.loads(request.content) == {"step": step, "topic": TOPIC}
    assert result.fallback_reason == reason
    assert not result.generated and result.credits_charged == 0 and result.drafts == []
    assert result.to_dict() == payload


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_generate_and_compose_send_only_requested_options(asynchronous: bool) -> None:
    payload = {**GENERATED, "nextStep": "Choose a draft", "acceptedCount": 1}
    request, result = await send_with_mock_transport(
        lambda client: client.compose.create(step="generate", topic=TOPIC),
        lambda client: client.compose.create(step="generate", topic=TOPIC),
        payload,
        asynchronous,
        "POST",
    )
    assert json.loads(request.content) == {"step": "generate", "topic": TOPIC}
    assert result.next_step == "Choose a draft"
    assert result.generated and result.credits_charged == 1
    assert result.drafts[0].voice_gate.score == 93.5
    assert result.to_dict() == payload

    request, composed = await send_with_mock_transport(
        lambda client: client.compose.create(step="compose", topic=TOPIC, generate=True, candidate_count=8),
        lambda client: client.compose.create(step="compose", topic=TOPIC, generate=True, candidate_count=8),
        payload,
        asynchronous,
        "POST",
    )
    assert json.loads(request.content) == {"step": "compose", "topic": TOPIC, "generate": True, "candidateCount": 8}
    assert isinstance(composed, ComposeGenerationResult)
    assert composed.drafts[0].detector_scores.deberta == 68.5


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("strict", [False, True])
async def test_generation_fallback_preserves_the_plan_and_zero_charge(asynchronous: bool, strict: bool) -> None:
    guidance = model_payloads({ComposePrepareResult, ComposeRefineResult})
    prepared: dict[str, object] = {**json.loads(guidance[ComposePrepareResult]), **FALLBACK}
    _, result = await send_with_mock_transport(
        lambda client: client.compose.create(step="generate", topic=TOPIC),
        lambda client: client.compose.create(step="generate", topic=TOPIC),
        prepared,
        asynchronous,
        "POST",
        strict_response_validation=strict,
    )
    assert isinstance(result, ComposePrepareFallback)
    assert result.next_step == prepared["nextStep"]
    assert result.follow_up_questions == prepared["followUpQuestions"]
    assert result.fallback_reason == "detector_unavailable"
    assert not result.generated and result.drafts == [] and result.credits_charged == 0

    revised: dict[str, object] = {**json.loads(guidance[ComposeRefineResult]), **FALLBACK}
    request, refined = await send_with_mock_transport(
        lambda client: client.compose.create(
            step="refine", topic=TOPIC, goal="authority", tone="plain", generate=True, candidate_count=1
        ),
        lambda client: client.compose.create(
            step="refine", topic=TOPIC, goal="authority", tone="plain", generate=True, candidate_count=1
        ),
        revised,
        asynchronous,
        "POST",
        strict_response_validation=strict,
    )
    assert json.loads(request.content) == {
        "step": "refine",
        "topic": TOPIC,
        "goal": "authority",
        "tone": "plain",
        "generate": True,
        "candidateCount": 1,
    }
    assert isinstance(refined, ComposeRefineFallback)
    assert refined.composition_guidance == revised["compositionGuidance"]
    assert refined.fallback_reason == "detector_unavailable"
    assert refined.to_dict() == revised


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_free_guidance_omits_defaults_and_preserves_explicit_false(asynchronous: bool) -> None:
    guidance = model_payloads({ComposePrepareResult, ComposeRefineResult})
    request, plan = await send_with_mock_transport(
        lambda client: client.compose.create(step="compose", topic=TOPIC),
        lambda client: client.compose.create(step="compose", topic=TOPIC),
        json.loads(guidance[ComposePrepareResult]),
        asynchronous,
        "POST",
    )
    assert json.loads(request.content) == {"step": "compose", "topic": TOPIC}
    assert type(plan) is ComposePrepareResult
    request, revised = await send_with_mock_transport(
        lambda client: client.compose.create(step="refine", topic=TOPIC, goal="authority", tone="plain", generate=False),
        lambda client: client.compose.create(step="refine", topic=TOPIC, goal="authority", tone="plain", generate=False),
        json.loads(guidance[ComposeRefineResult]),
        asynchronous,
        "POST",
    )
    assert json.loads(request.content) == {
        "step": "refine",
        "topic": TOPIC,
        "goal": "authority",
        "tone": "plain",
        "generate": False,
    }
    assert type(revised) is ComposeRefineResult


@pytest.mark.parametrize("value", [0, 9, True])
def test_candidate_count_rejects_invalid_integers(value: int) -> None:
    with XTwitterScraper(api_key="isolated-test") as client, pytest.raises(ValueError, match="candidate_count"):
        client.compose.create(step="generate", topic=TOPIC, candidate_count=value)


@pytest.mark.parametrize(("step", "count"), [("thread", 1), ("thread", 8), ("hooks", 2), ("hooks", 6), ("hooks", True)])
def test_count_limits_depend_on_the_step(step: Literal["thread", "hooks"], count: int) -> None:
    with XTwitterScraper(api_key="isolated-test") as client, pytest.raises(ValueError, match="count"):
        client.compose.create(step=step, topic=TOPIC, count=count)


@pytest.mark.parametrize("tweet_id", ["", "0", "012", "1.5", "1" * 20])
def test_gallery_ids_must_be_positive_decimal_strings(tweet_id: str) -> None:
    with XTwitterScraper(api_key="isolated-test") as client, pytest.raises(ValueError, match="tweet_id"):
        client.compose.create(step="quote", tweet_id=tweet_id)


def test_untyped_callers_cannot_send_both_targets() -> None:
    def send_both(create: Callable[..., object]) -> None:
        create(step="reply", target_text=POST, tweet_id=POST_ID)

    with XTwitterScraper(api_key="isolated-test") as client, pytest.raises(ValueError, match="exactly one"):
        send_both(client.compose.create)


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_score_still_reads_the_checklist(asynchronous: bool) -> None:
    payload = {
        "checklist": [{"factor": "Draft contains text", "passed": True}],
        "passed": True,
        "passedCount": 1,
        "totalChecks": 1,
        "topSuggestion": "Read the draft.",
        "nextStep": "Publish the draft.",
    }
    request, result = await send_with_mock_transport(
        lambda client: client.compose.create(step="score", draft=POST, has_link=False, has_media=True),
        lambda client: client.compose.create(step="score", draft=POST, has_link=False, has_media=True),
        payload,
        asynchronous,
        "POST",
    )
    assert json.loads(request.content) == {"step": "score", "draft": POST, "hasLink": False, "hasMedia": True}
    assert result.passed and result.checklist[0].passed
    assert result.to_dict() == payload

# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import List, Union, Optional
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "ComposeCreateResponse",
    "ComposePrepareResult",
    "ComposePrepareResultContentRule",
    "ComposePrepareResultEngagementMultiplier",
    "ComposePrepareResultRadarRecommendation",
    "ComposePrepareResultScorerWeight",
    "ComposePrepareResultSavedStyle",
    "ComposeRefineResult",
    "ComposeRefineResultExamplePattern",
    "ComposeScoreResult",
    "ComposeScoreResultChecklist",
    "ComposeDetectorScores",
    "ComposeOriginalScores",
    "ComposeVoiceGate",
    "ComposeVerifiedDraft",
    "ComposeGenerationResult",
    "ComposeWritingResult",
    "ComposePrepareFallback",
    "ComposeRefineFallback",
]


class ComposePrepareResultContentRule(BaseModel):
    """One source-backed ranking fact returned during preparation."""

    rule: str


class ComposePrepareResultEngagementMultiplier(BaseModel):
    """One ranking signal and its source-value limit."""

    action: str
    """Human-readable published signal name."""

    multiplier: Literal["Source default; production value can vary", "Source default. Production value can vary."]


class ComposePrepareResultRadarRecommendation(BaseModel):
    """Deprecated compatibility schema. The response array is empty."""

    endpoint: str
    """Radar endpoint for this source."""

    guidance: str
    """Source-specific drafting guidance."""

    source: Literal["reddit", "github", "trustmrr", "hacker_news", "google_trends", "wikipedia", "polymarket"]

    use_for: str = FieldInfo(alias="useFor")
    """Current-topic research this source supports."""


class ComposePrepareResultScorerWeight(BaseModel):
    """One source ranking signal without a production claim."""

    context: str
    """Signal direction and production limit."""

    signal: str
    """Signal name from X's public ranking repository."""

    weight: None = None
    """Null prevents source defaults becoming production claims."""


class ComposePrepareResultSavedStyle(BaseModel):
    """A saved username style and analyzed post count."""

    tweet_count: int = FieldInfo(alias="tweetCount")
    """Whole number from 0."""

    username: str


class ComposePrepareResult(BaseModel):
    """Rules, questions, and research guidance for drafting a post."""

    content_rules: List[ComposePrepareResultContentRule] = FieldInfo(alias="contentRules")
    """Facts derived only from xai-org/x-algorithm."""

    engagement_multipliers: List[ComposePrepareResultEngagementMultiplier] = FieldInfo(alias="engagementMultipliers")
    """Source ranking signals. Repository defaults may vary in production."""

    engagement_velocity: str = FieldInfo(alias="engagementVelocity")
    """Publication limit for timing and decay claims."""

    follow_up_questions: List[str] = FieldInfo(alias="followUpQuestions")

    intent_url: str = FieldInfo(alias="intentUrl")
    """X post intent seeded with the topic."""

    next_step: str = FieldInfo(alias="nextStep")

    radar_recommendations: List[ComposePrepareResultRadarRecommendation] = FieldInfo(alias="radarRecommendations")
    """Deprecated compatibility field. Always empty."""

    scorer_weights: List[ComposePrepareResultScorerWeight] = FieldInfo(alias="scorerWeights")
    """Source signals with production values withheld as null."""

    source: str
    """Signal source and evidence limits."""

    top_penalties: List[str] = FieldInfo(alias="topPenalties")
    """Negative engagement predictions in the public model."""

    saved_styles: Optional[List[ComposePrepareResultSavedStyle]] = FieldInfo(alias="savedStyles", default=None)
    """Style analyses saved to the account."""

    style_note: Optional[str] = FieldInfo(alias="styleNote", default=None)
    """Next action when no cached style is available."""

    style_tweets: Optional[List[str]] = FieldInfo(alias="styleTweets", default=None)
    """Cached examples for the requested style username."""


class ComposeRefineResultExamplePattern(BaseModel):
    """Deprecated example-pattern schema. The response array is empty."""

    description: str

    pattern: str


class ComposeRefineResult(BaseModel):
    """Source-backed guidance for refining a post."""

    composition_guidance: List[str] = FieldInfo(alias="compositionGuidance")
    """Request context and xai-org/x-algorithm guidance."""

    example_patterns: List[ComposeRefineResultExamplePattern] = FieldInfo(alias="examplePatterns")

    intent_url: str = FieldInfo(alias="intentUrl")
    """X post intent generated for the refined topic."""

    next_step: str = FieldInfo(alias="nextStep")


class ComposeScoreResultChecklist(BaseModel):
    """One deterministic draft check."""

    factor: str

    passed: bool

    suggestion: Optional[str] = None
    """Present only when the check fails."""


class ComposeScoreResult(BaseModel):
    """Posting validation without a fabricated ranking score."""

    checklist: List[ComposeScoreResultChecklist]
    """Deterministic input validation. Not a reach prediction."""

    next_step: str = FieldInfo(alias="nextStep")

    passed: bool

    passed_count: int = FieldInfo(alias="passedCount")

    top_suggestion: str = FieldInfo(alias="topSuggestion")

    total_checks: Literal[1] = FieldInfo(alias="totalChecks")

    intent_url: Optional[str] = FieldInfo(alias="intentUrl", default=None)
    """Present only when every check passes."""


class ComposeDetectorScores(BaseModel):
    """Each detector scores the text out of 100."""

    deberta: float
    modernbert: float
    roberta: float


class ComposeOriginalScores(BaseModel):
    """Scores before the humanize step rewrites the draft."""

    human_score: float = FieldInfo(alias="humanScore")
    detector_scores: ComposeDetectorScores = FieldInfo(alias="detectorScores")


class ComposeVoiceGate(BaseModel):
    passed: Literal[True]
    score: float


class ComposeVerifiedDraft(BaseModel):
    """A post of 35 to 280 characters that passed the voice and detector checks."""

    text: str
    human_score: float = FieldInfo(alias="humanScore")
    """The combined score, from 55 to 100."""

    detector_scores: ComposeDetectorScores = FieldInfo(alias="detectorScores")
    voice_gate: ComposeVoiceGate = FieldInfo(alias="voiceGate")


class ComposeGenerationResult(BaseModel):
    """The compose, generate or refine step returns up to 8 verified drafts."""

    generated: bool
    credits_charged: Literal[0, 1] = FieldInfo(alias="creditsCharged")
    drafts: List[ComposeVerifiedDraft]
    next_step: str = FieldInfo(alias="nextStep")
    fallback_reason: Optional[str] = FieldInfo(alias="fallbackReason", default=None)


class ComposeWritingResult(BaseModel):
    """The requested posts in reading order. An empty list costs nothing."""

    step: Literal["reply", "quote", "humanize", "thread", "hooks"]
    generated: bool
    credits_charged: Literal[0, 1] = FieldInfo(alias="creditsCharged")
    drafts: List[ComposeVerifiedDraft]
    before: Optional[ComposeOriginalScores] = None
    fallback_reason: Optional[
        Literal[
            "unconfigured",
            "inference_unavailable",
            "detector_unavailable",
            "voice_gate_unavailable",
            "all_candidates_rejected",
        ]
    ] = FieldInfo(alias="fallbackReason", default=None)


class ComposePrepareFallback(ComposeGenerationResult, ComposePrepareResult):
    """A failed generation can include the original plan."""


class ComposeRefineFallback(ComposeGenerationResult, ComposeRefineResult):
    """A failed generation can include the revised plan."""


# Match combined responses first so both Pydantic versions keep the guidance and billing fields.
ComposeCreateResponse: TypeAlias = Union[
    ComposePrepareFallback,
    ComposeRefineFallback,
    ComposeGenerationResult,
    ComposeWritingResult,
    ComposePrepareResult,
    ComposeRefineResult,
    ComposeScoreResult,
]

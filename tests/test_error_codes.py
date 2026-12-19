# SPDX-FileCopyrightText: 2026 Xquik contributors
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from typing import Dict, Optional

import pytest

from x_twitter_scraper._compat import parse_obj
from x_twitter_scraper.types.shared.error import Error, ErrorValueStructuredError


@pytest.mark.parametrize(
    "code",
    [
        "api_key_expired",
        "api_key_paused",
        "api_key_budget_reached",
        "api_key_revoked",
        "ip_not_allowed",
        "insufficient_scope",
        "media_unavailable",
        "extraction_terminal",
        "post_unavailable",
        "price_changed",
        "x_community_creation_closed",
        "invalid_language",
        "invalid_league",
        "invalid_game_id",
        "unsupported_league",
        "game_not_found",
        "unsupported_cursor_parameter",
        "x_account_connect_permission_required",
        "x_account_mismatch",
        "x_username_taken",
    ],
)
def test_an_error_reads_each_code_the_api_added(code: str) -> None:
    assert parse_obj(Error, {"error": code}).error == code

    structured = parse_obj(Error, {"error": {"code": code, "message": "m", "type": "api_error"}}).error
    assert isinstance(structured, ErrorValueStructuredError)
    assert structured.code == code


@pytest.mark.parametrize("scope", ["write", "monitors", "exports", "billing", "full"])
def test_an_insufficient_scope_error_names_the_scope_it_needs(scope: str) -> None:
    error = parse_obj(Error, {"error": "insufficient_scope", "requiredScope": scope})

    assert error.required_scope == scope


def test_an_error_rejects_a_scope_the_api_does_not_list() -> None:
    with pytest.raises(ValueError):
        parse_obj(Error, {"error": "insufficient_scope", "requiredScope": "admin"})


@pytest.mark.parametrize(
    ("body", "expected"),
    [
        (
            {"error": "invalid_input", "next_step": "Change the request as the message says, then send it again."},
            "Change the request as the message says, then send it again.",
        ),
        ({"error": "invalid_input"}, None),
    ],
)
def test_an_error_names_the_next_step(body: Dict[str, object], expected: Optional[str]) -> None:
    assert parse_obj(Error, body).next_step == expected


def test_query_errors_name_the_parameter_and_its_companions() -> None:
    error = parse_obj(Error, {"error": "invalid_input", "parameter": "source", "required": ["source", "target"]})

    assert error.parameter == "source"
    assert error.required == ["source", "target"]


def test_a_connection_error_names_the_permission_and_the_next_step() -> None:
    error = parse_obj(
        Error,
        {
            "error": {
                "code": "x_account_connect_permission_required",
                "type": "permission_error",
                "message": "Permission required.",
                "reason": "missing_permission",
                "next_step": "Use a key with permission to connect accounts.",
            },
            "requiredPermission": "connectsXAccounts",
        },
    )

    assert error.required_permission == "connectsXAccounts"
    assert isinstance(error.error, ErrorValueStructuredError)
    assert error.error.reason == "missing_permission"
    assert error.error.next_step == "Use a key with permission to connect accounts."


def test_invalid_batch_reports_each_skipped_entry() -> None:
    error = parse_obj(
        Error,
        {"error": "invalid_tweet_id", "skipped": [{"entry": "x.com/nasa", "reason": "This is a profile."}]},
    )

    assert error.skipped is not None
    assert error.skipped[0].entry == "x.com/nasa"
    assert error.skipped[0].reason == "This is a profile."
    assert parse_obj(Error, {"error": "invalid_input"}).skipped is None

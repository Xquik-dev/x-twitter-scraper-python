# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
from typing import Dict, Optional
from pathlib import Path

import pytest

from tests.utils import send_with_mock_transport
from scripts.check_api_fields import main as check_api_fields_main

ROOT = Path(__file__).parents[1]
CHECKOUT_URL = "https://xquik.com/api/v1/credits/topup/redirect?session_id=checkout_example"
STATUS_URL = "https://xquik.com/api/v1/credits/topup/status?session_id=checkout_example"

BASE_TOPUP: Dict[str, object] = {
    "chargedCurrency": "EUR",
    "chargedMinorUnits": 892,
    "redirect_url": CHECKOUT_URL,
    "url": CHECKOUT_URL,
}

BASE_STATUS: Dict[str, object] = {
    "amount_dollars": 25,
    "chargedCurrency": "EUR",
    "chargedMinorUnits": 2231,
    "credits": "166666",
    "status": "paid",
}

TOPUP_RECOVERY_SPEC: Dict[str, object] = {
    "openapi": "3.1.0",
    "servers": [{"url": "https://xquik.com/api/v1"}],
    "paths": {
        "/credits/topup": {
            "post": {
                "requestBody": {
                    "required": True,
                    "content": {
                        "application/json": {
                            "schema": {
                                "type": "object",
                                "required": ["dollars"],
                                "properties": {
                                    "currency": {"type": "string"},
                                    "dollars": {"type": "integer"},
                                    "locale": {"type": "string"},
                                    "returnPath": {"type": "string"},
                                },
                            }
                        }
                    },
                },
                "responses": {
                    "200": {
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "required": ["url", "redirect_url", "chargedCurrency", "chargedMinorUnits"],
                                    "properties": {
                                        "chargedCurrency": {"type": "string"},
                                        "chargedMinorUnits": {"type": "integer"},
                                        "redirect_url": {"type": "string", "format": "uri"},
                                        "status_url": {"type": "string", "format": "uri"},
                                        "status": {
                                            "type": "string",
                                            "enum": ["paid", "processing", "failed", "expired"],
                                        },
                                        "poll_after_seconds": {"$ref": "#/components/schemas/TopupPollAfterSeconds"},
                                        "maxPollAttempts": {"$ref": "#/components/schemas/TopupMaxPollAttempts"},
                                        "grantVisible": {"$ref": "#/components/schemas/TopupGrantVisible"},
                                        "url": {"type": "string", "format": "uri"},
                                    },
                                }
                            }
                        }
                    }
                },
            }
        },
        "/credits/topup/status": {
            "get": {
                "parameters": [
                    {"name": "session_id", "in": "query", "required": True, "schema": {"type": "string"}},
                ],
                "responses": {
                    "200": {
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "required": ["status"],
                                    "properties": {
                                        "amount_dollars": {"anyOf": [{"type": "integer"}, {"type": "null"}]},
                                        "chargedCurrency": {"type": "string"},
                                        "chargedMinorUnits": {"type": "integer"},
                                        "credits": {"type": "string"},
                                        "status": {
                                            "type": "string",
                                            "enum": ["paid", "processing", "failed", "expired"],
                                        },
                                        "poll_after_seconds": {"$ref": "#/components/schemas/TopupPollAfterSeconds"},
                                        "maxPollAttempts": {"$ref": "#/components/schemas/TopupMaxPollAttempts"},
                                        "grantVisible": {"$ref": "#/components/schemas/TopupGrantVisible"},
                                    },
                                }
                            }
                        }
                    }
                },
            }
        },
    },
    "components": {
        "schemas": {
            "TopupPollAfterSeconds": {
                "anyOf": [
                    {"type": "integer", "const": 2},
                    {"type": "null"},
                ]
            },
            "TopupMaxPollAttempts": {"type": "integer", "minimum": 0, "maximum": 5},
            "TopupGrantVisible": {"type": "boolean"},
        }
    },
}


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_topup_balance_reads_all_recovery_fields(asynchronous: bool) -> None:
    payload: Dict[str, object] = {
        **BASE_TOPUP,
        "grantVisible": False,
        "maxPollAttempts": 5,
        "poll_after_seconds": 2,
        "status": "processing",
        "status_url": STATUS_URL,
    }
    _, result = await send_with_mock_transport(
        lambda client: client.credits.topup_balance(dollars=10),
        lambda client: client.credits.topup_balance(dollars=10),
        payload,
        asynchronous,
        method="POST",
    )

    assert result.grant_visible is False
    assert result.max_poll_attempts == 5
    assert result.poll_after_seconds == 2
    assert result.status == "processing"
    assert result.status_url == STATUS_URL
    assert result.to_dict(use_api_names=True) == payload


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize(
    ("status_value", "grant_visible"),
    [("paid", True), ("failed", False), ("expired", False)],
)
async def test_topup_balance_reads_terminal_null_poll_after_seconds(
    asynchronous: bool,
    status_value: str,
    grant_visible: bool,
) -> None:
    payload: Dict[str, object] = {
        **BASE_TOPUP,
        "grantVisible": grant_visible,
        "maxPollAttempts": 0,
        "poll_after_seconds": None,
        "status": status_value,
        "status_url": STATUS_URL,
    }
    _, result = await send_with_mock_transport(
        lambda client: client.credits.topup_balance(dollars=10),
        lambda client: client.credits.topup_balance(dollars=10),
        payload,
        asynchronous,
        method="POST",
    )

    assert result.grant_visible is grant_visible
    assert result.max_poll_attempts == 0
    assert result.poll_after_seconds is None
    assert result.status == status_value
    assert result.status_url == STATUS_URL


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize(
    ("extra", "expected_grant", "expected_attempts", "expected_poll", "expected_status", "expected_status_url"),
    [
        ({}, None, None, None, None, None),
        ({"status": "processing", "status_url": STATUS_URL}, None, None, None, "processing", STATUS_URL),
        ({"grantVisible": True, "maxPollAttempts": 0}, True, 0, None, None, None),
    ],
    ids=["absent", "status-only", "recovery-partial"],
)
async def test_topup_balance_tolerates_partial_or_absent_recovery_fields(
    asynchronous: bool,
    extra: Dict[str, object],
    expected_grant: Optional[bool],
    expected_attempts: Optional[int],
    expected_poll: Optional[int],
    expected_status: Optional[str],
    expected_status_url: Optional[str],
) -> None:
    _, result = await send_with_mock_transport(
        lambda client: client.credits.topup_balance(dollars=10),
        lambda client: client.credits.topup_balance(dollars=10),
        {**BASE_TOPUP, **extra},
        asynchronous,
        method="POST",
    )

    assert result.grant_visible is expected_grant
    assert result.max_poll_attempts == expected_attempts
    assert result.poll_after_seconds == expected_poll
    assert result.status == expected_status
    assert result.status_url == expected_status_url


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_topup_status_reads_processing_recovery_fields(asynchronous: bool) -> None:
    payload: Dict[str, object] = {
        **BASE_STATUS,
        "status": "processing",
        "grantVisible": False,
        "maxPollAttempts": 5,
        "poll_after_seconds": 2,
    }
    _, result = await send_with_mock_transport(
        lambda client: client.credits.retrieve_topup_status(session_id="checkout_example"),
        lambda client: client.credits.retrieve_topup_status(session_id="checkout_example"),
        payload,
        asynchronous,
    )

    assert result.status == "processing"
    assert result.grant_visible is False
    assert result.max_poll_attempts == 5
    assert result.poll_after_seconds == 2
    assert result.to_dict(use_api_names=True) == payload


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_topup_status_reads_terminal_null_poll_after_seconds(asynchronous: bool) -> None:
    payload: Dict[str, object] = {
        **BASE_STATUS,
        "status": "paid",
        "grantVisible": True,
        "maxPollAttempts": 0,
        "poll_after_seconds": None,
    }
    _, result = await send_with_mock_transport(
        lambda client: client.credits.retrieve_topup_status(session_id="checkout_example"),
        lambda client: client.credits.retrieve_topup_status(session_id="checkout_example"),
        payload,
        asynchronous,
    )

    assert result.status == "paid"
    assert result.grant_visible is True
    assert result.max_poll_attempts == 0
    assert result.poll_after_seconds is None


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize(
    ("extra", "expected_grant", "expected_attempts", "expected_poll"),
    [
        ({}, None, None, None),
        ({"grantVisible": False}, False, None, None),
        ({"maxPollAttempts": 5, "poll_after_seconds": 2}, None, 5, 2),
    ],
    ids=["absent", "grant-only", "polling-only"],
)
async def test_topup_status_tolerates_partial_or_absent_recovery_fields(
    asynchronous: bool,
    extra: Dict[str, object],
    expected_grant: Optional[bool],
    expected_attempts: Optional[int],
    expected_poll: Optional[int],
) -> None:
    _, result = await send_with_mock_transport(
        lambda client: client.credits.retrieve_topup_status(session_id="checkout_example"),
        lambda client: client.credits.retrieve_topup_status(session_id="checkout_example"),
        {**BASE_STATUS, **extra},
        asynchronous,
    )

    assert result.grant_visible is expected_grant
    assert result.max_poll_attempts == expected_attempts
    assert result.poll_after_seconds == expected_poll


def test_topup_recovery_fields_match_openapi_spec(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    root = tmp_path / "repo"
    root.mkdir()
    (root / "src").symlink_to(ROOT / "src", target_is_directory=True)
    (root / "accepted-field-differences.json").write_text("[]")
    spec_path = tmp_path / "openapi.json"
    spec_path.write_text(json.dumps(TOPUP_RECOVERY_SPEC))
    monkeypatch.setenv("XQUIK_OPENAPI_SPEC", str(spec_path))

    assert check_api_fields_main(root, "x_twitter_scraper") == 0
    output = capsys.readouterr()
    assert output.err == ""
    assert "2 operations" in output.out

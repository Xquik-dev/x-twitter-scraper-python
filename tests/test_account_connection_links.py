# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
from typing import Dict, Optional

import pytest

from tests.utils import send_with_mock_transport
from x_twitter_scraper import XTwitterScraper, AsyncXTwitterScraper

LINK_ID = "xlink_AAAAAAAAAAAAAAAA"
ATTEMPT_ID = "xatt_0123456789abcdef0123456789abcdef"
CHALLENGE_ID = "xch_8vGd8Y9JvH6dV0xA"
RETURN_URL = "https://example.com/connected"
LINK: Dict[str, object] = {
    "object": "x_account_connection_link",
    "id": LINK_ID,
    "purpose": "connect",
    "status": "pending",
    "reference": "user-42",
    "returnUrl": RETURN_URL,
    "apiKeyId": "17",
    "accountId": None,
    "xUserId": None,
    "xUsername": None,
    "health": None,
    "failure": None,
    "createdAt": "2025-01-15T12:00:00Z",
    "expiresAt": "2025-01-15T12:30:00Z",
    "completedAt": None,
}
PENDING: Dict[str, object] = {
    "object": "x_account_connection_attempt",
    "id": ATTEMPT_ID,
    "status": "pending",
    "pollAfterMs": 1000,
}
CHALLENGE: Dict[str, object] = {
    "object": "x_account_connection_challenge",
    "id": CHALLENGE_ID,
    "challengeId": CHALLENGE_ID,
    "expiresAt": "2026-11-08T12:30:00Z",
    "message": "Enter the code X sent to your email.",
    "status": "requires_email_code",
    "username": "your_x_username",
}


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_create_posts_the_options_and_reads_the_url(asynchronous: bool) -> None:
    request, link = await send_with_mock_transport(
        lambda client: client.x.account_connection_links.create(
            account_id="42", reference="user-42", return_url=RETURN_URL
        ),
        lambda client: client.x.account_connection_links.create(
            account_id="42", reference="user-42", return_url=RETURN_URL
        ),
        {**LINK, "url": "https://example.com/connect#token"},
        asynchronous,
        "POST",
    )

    assert request.method == "POST"
    assert request.url.path.endswith("/x/account-connection-links")
    assert json.loads(request.content) == {"accountId": "42", "reference": "user-42", "returnUrl": RETURN_URL}
    assert link.url == "https://example.com/connect#token"
    assert link.api_key_id == "17"
    assert link.status == "pending"


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_retrieve_reads_the_link_by_its_id(asynchronous: bool) -> None:
    request, link = await send_with_mock_transport(
        lambda client: client.x.account_connection_links.retrieve(LINK_ID),
        lambda client: client.x.account_connection_links.retrieve(LINK_ID),
        LINK,
        asynchronous,
    )

    assert request.method == "GET"
    assert request.url.path.endswith(f"/x/account-connection-links/{LINK_ID}")
    assert link.reference == "user-42"
    assert link.api_key_id == "17"
    assert link.url is None


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_list_sends_the_cursor_and_reads_each_link_with_its_key(asynchronous: bool) -> None:
    dashboard_link = {**LINK, "id": "xlink_BBBBBBBBBBBBBBBB", "apiKeyId": None}
    request, page = await send_with_mock_transport(
        lambda client: client.x.account_connection_links.list(cursor="abc123", limit=20),
        lambda client: client.x.account_connection_links.list(cursor="abc123", limit=20),
        {"links": [LINK, dashboard_link], "hasMore": True, "nextCursor": "def456"},
        asynchronous,
    )

    assert request.url.path.endswith("/x/account-connection-links")
    assert dict(request.url.params) == {"cursor": "abc123", "limit": "20"}
    assert [(link.id, link.api_key_id) for link in page.links] == [(LINK_ID, "17"), ("xlink_BBBBBBBBBBBBBBBB", None)]
    assert page.has_more is True
    assert page.next_cursor == "def456"


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_list_with_no_options_reads_the_last_page(asynchronous: bool) -> None:
    request, page = await send_with_mock_transport(
        lambda client: client.x.account_connection_links.list(),
        lambda client: client.x.account_connection_links.list(),
        {"links": [], "hasMore": False},
        asynchronous,
    )

    assert dict(request.url.params) == {}
    assert page.links == []
    assert page.has_more is False
    assert page.next_cursor is None


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_delete_revokes_the_link_by_its_id(asynchronous: bool) -> None:
    request, result = await send_with_mock_transport(
        lambda client: client.x.account_connection_links.delete(LINK_ID),
        lambda client: client.x.account_connection_links.delete(LINK_ID),
        {"success": True},
        asynchronous,
        "DELETE",
    )

    assert request.method == "DELETE"
    assert request.url.path.endswith(f"/x/account-connection-links/{LINK_ID}")
    assert result.success is True


def test_the_links_refuse_an_empty_id() -> None:
    client = XTwitterScraper(api_key="isolated-test")
    with pytest.raises(ValueError, match="id"):
        client.x.account_connection_links.retrieve("")
    with pytest.raises(ValueError, match="id"):
        client.x.account_connection_links.delete("")


async def test_the_async_links_refuse_an_empty_id() -> None:
    client = AsyncXTwitterScraper(api_key="isolated-test")
    with pytest.raises(ValueError, match="id"):
        await client.x.account_connection_links.retrieve("")
    with pytest.raises(ValueError, match="id"):
        await client.x.account_connection_links.delete("")


def test_the_raw_and_streaming_wrappers_expose_the_links() -> None:
    client = XTwitterScraper(api_key="isolated-test")
    asynchronous = AsyncXTwitterScraper(api_key="isolated-test")
    for links in (
        client.x.account_connection_links.with_raw_response,
        client.x.account_connection_links.with_streaming_response,
        client.x.with_raw_response.account_connection_links,
        client.x.with_streaming_response.account_connection_links,
        asynchronous.x.account_connection_links.with_raw_response,
        asynchronous.x.account_connection_links.with_streaming_response,
        asynchronous.x.with_raw_response.account_connection_links,
        asynchronous.x.with_streaming_response.account_connection_links,
    ):
        assert callable(links.create)
        assert callable(links.retrieve)
        assert callable(links.list)
        assert callable(links.delete)


@pytest.mark.parametrize("asynchronous", [False, True])
class TestConnectionResponses:
    @pytest.mark.parametrize("response", [PENDING, CHALLENGE])
    async def test_accounts_send_the_attempt_id_and_read_the_response(
        self, asynchronous: bool, response: Dict[str, object]
    ) -> None:
        request, created = await send_with_mock_transport(
            lambda client: client.x.accounts.create(
                email="account@example.invalid",
                password="<ACCOUNT_PASSWORD>",
                totp_secret="<TOTP_SECRET>",
                username="your_x_username",
                connection_attempt_id=ATTEMPT_ID,
            ),
            lambda client: client.x.accounts.create(
                email="account@example.invalid",
                password="<ACCOUNT_PASSWORD>",
                totp_secret="<TOTP_SECRET>",
                username="your_x_username",
                connection_attempt_id=ATTEMPT_ID,
            ),
            response,
            asynchronous,
            "POST",
        )

        assert json.loads(request.content)["connection_attempt_id"] == ATTEMPT_ID
        assert created.status == response["status"]

        request, reauth = await send_with_mock_transport(
            lambda client: client.x.accounts.reauth("42", password="<ACCOUNT_PASSWORD>", connection_attempt_id=ATTEMPT_ID),
            lambda client: client.x.accounts.reauth("42", password="<ACCOUNT_PASSWORD>", connection_attempt_id=ATTEMPT_ID),
            response,
            asynchronous,
            "POST",
        )

        assert json.loads(request.content) == {"password": "<ACCOUNT_PASSWORD>", "connection_attempt_id": ATTEMPT_ID}
        assert reauth.status == response["status"]
        if response is PENDING:
            assert created.id == reauth.id == ATTEMPT_ID
        else:
            assert created.status == "requires_email_code"
            assert reauth.status == "requires_email_code"
            assert created.challenge_id == created.id == CHALLENGE_ID
            assert reauth.challenge_id == reauth.id == CHALLENGE_ID

    async def test_reauth_sends_a_confirmed_unlock_only_when_set(self, asynchronous: bool) -> None:
        confirmed, _ = await send_with_mock_transport(
            lambda client: client.x.accounts.reauth("42", password="<ACCOUNT_PASSWORD>", manual_unlock_confirmed=True),
            lambda client: client.x.accounts.reauth("42", password="<ACCOUNT_PASSWORD>", manual_unlock_confirmed=True),
            PENDING,
            asynchronous,
            "POST",
        )
        plain, _ = await send_with_mock_transport(
            lambda client: client.x.accounts.reauth("42", password="<ACCOUNT_PASSWORD>"),
            lambda client: client.x.accounts.reauth("42", password="<ACCOUNT_PASSWORD>"),
            PENDING,
            asynchronous,
            "POST",
        )

        assert json.loads(confirmed.content) == {"password": "<ACCOUNT_PASSWORD>", "manual_unlock_confirmed": True}
        assert json.loads(plain.content) == {"password": "<ACCOUNT_PASSWORD>"}

    async def test_attempt_and_submit_return_the_email_challenge_id(self, asynchronous: bool) -> None:
        _, attempt = await send_with_mock_transport(
            lambda client: client.x.account_connection_attempts.retrieve(ATTEMPT_ID),
            lambda client: client.x.account_connection_attempts.retrieve(ATTEMPT_ID),
            CHALLENGE,
            asynchronous,
        )
        assert attempt.status == "requires_email_code"
        assert attempt.challenge_id == attempt.id == CHALLENGE_ID

        _, submitted = await send_with_mock_transport(
            lambda client: client.x.account_connection_challenges.submit(CHALLENGE_ID, email_code="123456"),
            lambda client: client.x.account_connection_challenges.submit(CHALLENGE_ID, email_code="123456"),
            CHALLENGE,
            asynchronous,
            "POST",
        )
        assert submitted.status == "requires_email_code"
        assert submitted.challenge_id == submitted.id == CHALLENGE_ID

    @pytest.mark.parametrize("wait", [None, 300000])
    async def test_failed_attempt_reads_the_optional_retry_delay(self, asynchronous: bool, wait: Optional[int]) -> None:
        failure: Dict[str, object] = {
            "object": "x_account_connection_attempt",
            "id": ATTEMPT_ID,
            "status": "failed",
            "error": "service_unavailable",
            "retryable": True,
        }
        if wait is not None:
            failure["retryAfterMs"] = wait
        _, attempt = await send_with_mock_transport(
            lambda client: client.x.account_connection_attempts.retrieve(ATTEMPT_ID),
            lambda client: client.x.account_connection_attempts.retrieve(ATTEMPT_ID),
            failure,
            asynchronous,
        )
        assert attempt.status == "failed"
        assert attempt.retry_after_ms == wait


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_a_finished_attempt_names_the_connected_account(asynchronous: bool) -> None:
    _, attempt = await send_with_mock_transport(
        lambda client: client.x.account_connection_attempts.retrieve(ATTEMPT_ID),
        lambda client: client.x.account_connection_attempts.retrieve(ATTEMPT_ID),
        {"object": "x_account_connection_attempt", "id": ATTEMPT_ID, "status": "success", "accountId": "42"},
        asynchronous,
    )

    assert attempt.status == "success"
    assert attempt.account_id == "42"


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_tweets_create_sends_media_ids(asynchronous: bool) -> None:
    request, _ = await send_with_mock_transport(
        lambda client: client.x.tweets.create(
            account="@elonmusk", idempotency_key="write-1", media_ids=["2104371968258560001"]
        ),
        lambda client: client.x.tweets.create(
            account="@elonmusk", idempotency_key="write-1", media_ids=["2104371968258560001"]
        ),
        {},
        asynchronous,
        "POST",
        strict_response_validation=False,
    )

    assert json.loads(request.content) == {"account": "@elonmusk", "media_ids": ["2104371968258560001"]}

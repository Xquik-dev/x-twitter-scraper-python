# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import httpx
import pytest
from respx import MockRouter

from tests.conftest import base_url
from x_twitter_scraper import XTwitterScraper, AsyncXTwitterScraper


@pytest.mark.respx(base_url=base_url)
def test_readme_quickstart_search(respx_mock: MockRouter) -> None:
    route = respx_mock.get("/x/tweets/search").mock(
        return_value=httpx.Response(
            200,
            json={
                "has_next_page": False,
                "next_cursor": "",
                "tweets": [
                    {
                        "id": "1",
                        "bookmarkCount": 0,
                        "likeCount": 42,
                        "quoteCount": 1,
                        "replyCount": 2,
                        "retweetCount": 3,
                        "text": "Hello from Elon",
                        "viewCount": 100,
                    }
                ],
            },
        )
    )

    with XTwitterScraper(
        base_url=base_url,
        api_key="My API Key",
        bearer_token="My Bearer Token",
    ) as client:
        result = client.x.tweets.search(
            q="from:elonmusk",
            limit=10,
        )

    assert route.called

    request = route.calls.last.request

    assert request.method == "GET"
    assert request.url.path == "/x/tweets/search"
    assert request.url.params["q"] == "from:elonmusk"
    assert request.url.params["limit"] == "10"

    assert result.has_next_page is False
    assert len(result.tweets) == 1
    assert result.tweets[0].text == "Hello from Elon"


@pytest.mark.respx(base_url=base_url)
def test_readme_timeline_uses_page_size(respx_mock: MockRouter) -> None:
    route = respx_mock.get("/x/users/NASA/tweets").mock(
        return_value=httpx.Response(
            200,
            json={
                "has_next_page": False,
                "next_cursor": "",
                "tweets": [
                    {
                        "id": "2",
                        "bookmarkCount": 0,
                        "likeCount": 10,
                        "quoteCount": 0,
                        "replyCount": 1,
                        "retweetCount": 2,
                        "text": "Hello from NASA",
                        "viewCount": 50,
                    }
                ],
            },
        )
    )

    with XTwitterScraper(
        base_url=base_url,
        api_key="My API Key",
    ) as client:
        result = client.x.users.retrieve_tweets("NASA", page_size=20)

    assert route.called

    request = route.calls.last.request

    assert request.method == "GET"
    assert request.url.path == "/x/users/NASA/tweets"
    assert request.url.params["pageSize"] == "20"

    assert result.has_next_page is False
    assert len(result.tweets) == 1
    assert result.tweets[0].text == "Hello from NASA"


@pytest.mark.respx(base_url=base_url)
def test_readme_guest_wallet_create_and_status(respx_mock: MockRouter) -> None:
    create_route = respx_mock.post("/guest-wallets").mock(
        return_value=httpx.Response(
            200,
            json={
                "account_required": False,
                "amount": {"amount_minor": 1000, "currency": "usd"},
                "api_key": "My Bearer Token",
                "authorization": {"header": "Authorization", "scheme": "Bearer"},
                "checkout_url": "https://checkout.example.com/session/1",
                "credential_notice": (
                    "Store api_key and the Idempotency-Key securely before sharing checkout_url. "
                    "No email recovery is available."
                ),
                "credits": "66666",
                "expires_at": "2026-12-21T18:00:00Z",
                "instructions": "Complete checkout, then poll status_url.",
                "poll_after_seconds": 2,
                "purchase_id": "gp_1",
                "requires_user_interaction": True,
                "status": "pending",
                "status_url": "https://xquik.com/api/v1/guest-wallets/status",
                "wallet_id": "gw_1",
            },
        )
    )
    status_route = respx_mock.get("/guest-wallets/status").mock(
        return_value=httpx.Response(
            200,
            json={
                "balance": "66666",
                "scope": "paid_reads",
                "status": "active",
                "usable": True,
                "wallet_id": "gw_1",
            },
        )
    )

    with XTwitterScraper(base_url=base_url) as anon_client:
        wallet = anon_client.guest_wallets.create(
            amount_minor=1000,
            currency="usd",
            idempotency_key="00000000-0000-4000-8000-000000000001",
        )

    assert create_route.called
    create_request = create_route.calls.last.request
    assert create_request.headers["Idempotency-Key"] == "00000000-0000-4000-8000-000000000001"
    assert "x-api-key" not in create_request.headers
    assert wallet.wallet_id == "gw_1"

    with XTwitterScraper(base_url=base_url, bearer_token=wallet.api_key) as guest_client:
        status = guest_client.guest_wallets.retrieve_status()

    assert status_route.called
    status_request = status_route.calls.last.request
    assert status_request.headers["Authorization"] == "Bearer My Bearer Token"
    assert status.usable is True


@pytest.mark.respx(base_url=base_url)
async def test_readme_guest_wallet_bearer_async_and_topup(respx_mock: MockRouter) -> None:
    status_route = respx_mock.get("/guest-wallets/status").mock(
        return_value=httpx.Response(
            200,
            json={
                "balance": "66666",
                "scope": "paid_reads",
                "status": "active",
                "usable": True,
                "wallet_id": "gw_1",
            },
        )
    )
    topup_route = respx_mock.post("/guest-wallets/topups").mock(
        return_value=httpx.Response(
            200,
            json={
                "account_required": False,
                "amount": {"amount_minor": 1000, "currency": "usd"},
                "checkout_url": "https://checkout.example.com/session/2",
                "credits": "66666",
                "expires_at": "2026-12-21T19:00:00Z",
                "instructions": "Complete checkout, then poll status_url.",
                "poll_after_seconds": 2,
                "purchase_id": "gp_2",
                "requires_user_interaction": True,
                "status": "pending",
                "status_url": "https://xquik.com/api/v1/guest-wallets/status",
                "wallet_id": "gw_1",
            },
        )
    )

    with XTwitterScraper(base_url=base_url, bearer_token="My Bearer Token") as guest_client:
        sync_topup = guest_client.guest_wallets.topup(
            amount_minor=1000,
            currency="usd",
            idempotency_key="00000000-0000-4000-8000-000000000002",
        )

    assert sync_topup.purchase_id == "gp_2"
    assert topup_route.calls.last.request.headers["Authorization"] == "Bearer My Bearer Token"

    async with AsyncXTwitterScraper(base_url=base_url, bearer_token="My Bearer Token") as async_guest:
        async_status = await async_guest.guest_wallets.retrieve_status()
        async_topup = await async_guest.guest_wallets.topup(
            amount_minor=1000,
            currency="usd",
            idempotency_key="00000000-0000-4000-8000-000000000003",
        )

    assert status_route.called
    assert status_route.calls.last.request.headers["Authorization"] == "Bearer My Bearer Token"
    assert async_status.usable is True
    assert async_topup.purchase_id == "gp_2"
    assert topup_route.calls.last.request.headers["Authorization"] == "Bearer My Bearer Token"


@pytest.mark.respx(base_url=base_url)
def test_readme_support_ticket_create_and_reply(respx_mock: MockRouter) -> None:
    create_route = respx_mock.post("/support/tickets").mock(
        return_value=httpx.Response(
            201,
            json={"publicId": "tkt_a1b2c3d4e5f6a1b2c3d4e5f6", "attachments": []},
        )
    )
    reply_route = respx_mock.post("/support/tickets/tkt_a1b2c3d4e5f6a1b2c3d4e5f6/messages").mock(
        return_value=httpx.Response(
            201,
            json={"publicId": "tkt_a1b2c3d4e5f6a1b2c3d4e5f6", "attachments": []},
        )
    )

    with XTwitterScraper(base_url=base_url, api_key="My API Key") as client:
        ticket = client.support.tickets.create(
            subject="Unexpected search pagination end",
            content="GET /api/v1/x/tweets/search stopped early on page 2. x-request-id: req_example.",
            idempotency_key="00000000-0000-4000-8000-000000000010",
        )
        reply = client.support.tickets.reply(
            ticket.public_id,
            content="Adding the sanitized query parameters and timestamp.",
            idempotency_key="00000000-0000-4000-8000-000000000011",
        )

    assert create_route.called
    assert create_route.calls.last.request.headers["Idempotency-Key"] == "00000000-0000-4000-8000-000000000010"
    assert ticket.public_id == "tkt_a1b2c3d4e5f6a1b2c3d4e5f6"
    assert reply_route.called
    assert reply_route.calls.last.request.headers["Idempotency-Key"] == "00000000-0000-4000-8000-000000000011"
    assert reply.public_id == "tkt_a1b2c3d4e5f6a1b2c3d4e5f6"

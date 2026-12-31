# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from typing import Dict

import pytest

from tests.utils import send_with_mock_transport
from x_twitter_scraper import APIResponseValidationError

KEY = "e1cb97d8-ddf3-4aaa-ad0a-49e4a0d1cfaa"
PAID_TOPUP: Dict[str, object] = {
    "account_required": False,
    "amount": {"amount_minor": 1000, "currency": "usd"},
    "checkout_url": None,
    "credits": "66666",
    "expires_at": "2026-12-31T13:00:00.000Z",
    "instructions": "Read the wallet status.",
    "poll_after_seconds": 2,
    "purchase_id": "gp_example",
    "requires_user_interaction": False,
    "status": "paid",
    "status_url": "https://xquik.com/api/v1/guest-wallets/status",
    "wallet_id": "gw_example",
}
PAID_WALLET: Dict[str, object] = {
    **PAID_TOPUP,
    "api_key": "xq_example",
    "authorization": {"header": "Authorization", "scheme": "Bearer"},
    "credential_notice": (
        "Store api_key and the Idempotency-Key securely before sharing checkout_url. No email recovery is available."
    ),
}


def without_checkout_url(payload: Dict[str, object]) -> Dict[str, object]:
    return {name: value for name, value in payload.items() if name != "checkout_url"}


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_a_repeated_create_reads_a_paid_wallet(asynchronous: bool) -> None:
    _, wallet = await send_with_mock_transport(
        lambda client: client.guest_wallets.create(amount_minor=1000, currency="usd", idempotency_key=KEY),
        lambda client: client.guest_wallets.create(amount_minor=1000, currency="usd", idempotency_key=KEY),
        PAID_WALLET,
        asynchronous,
        "POST",
    )

    assert wallet.checkout_url is None
    assert wallet.requires_user_interaction is False
    assert (wallet.api_key, wallet.status) == ("xq_example", "paid")


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_a_repeated_topup_reads_a_paid_purchase(asynchronous: bool) -> None:
    _, topup = await send_with_mock_transport(
        lambda client: client.guest_wallets.topup(amount_minor=1000, currency="usd", idempotency_key=KEY),
        lambda client: client.guest_wallets.topup(amount_minor=1000, currency="usd", idempotency_key=KEY),
        PAID_TOPUP,
        asynchronous,
        "POST",
    )

    assert topup.checkout_url is None
    assert topup.requires_user_interaction is False
    assert (topup.api_key, topup.status) == (None, "paid")


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_strict_validation_needs_the_checkout_url_of_a_wallet(asynchronous: bool) -> None:
    with pytest.raises(APIResponseValidationError):
        await send_with_mock_transport(
            lambda client: client.guest_wallets.create(amount_minor=1000, currency="usd", idempotency_key=KEY),
            lambda client: client.guest_wallets.create(amount_minor=1000, currency="usd", idempotency_key=KEY),
            without_checkout_url(PAID_WALLET),
            asynchronous,
            "POST",
        )


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_strict_validation_needs_the_checkout_url_of_a_topup(asynchronous: bool) -> None:
    with pytest.raises(APIResponseValidationError):
        await send_with_mock_transport(
            lambda client: client.guest_wallets.topup(amount_minor=1000, currency="usd", idempotency_key=KEY),
            lambda client: client.guest_wallets.topup(amount_minor=1000, currency="usd", idempotency_key=KEY),
            without_checkout_url(PAID_TOPUP),
            asynchronous,
            "POST",
        )

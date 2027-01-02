# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Dict
from datetime import datetime, timezone

import pytest

from tests.utils import send_with_mock_transport
from x_twitter_scraper.types import Delivery


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_list_deliveries_reads_history_fields_and_sends_after(asynchronous: bool) -> None:
    payload: Dict[str, object] = {
        "deliveries": [
            {
                "id": "del_1",
                "streamEventId": "evt_1",
                "status": "exhausted",
                "attempts": 3,
                "createdAt": "2026-12-01T00:00:00Z",
                "firstAttemptedAt": "2026-12-01T00:00:05Z",
                "nextRetryAt": "2026-12-01T00:05:00Z",
                "exhaustedAt": "2026-12-31T00:00:00Z",
                "replay": True,
            },
            {
                "id": "del_2",
                "streamEventId": "evt_2",
                "status": "delivered",
                "attempts": 1,
                "createdAt": "2026-12-02T00:00:00Z",
            },
        ],
        "hasMore": False,
    }

    request, response = await send_with_mock_transport(
        lambda client: client.webhooks.list_deliveries("wh_1", after="cur_1"),
        lambda client: client.webhooks.list_deliveries("wh_1", after="cur_1"),
        payload,
        asynchronous,
    )

    assert request.url.params.get("after") == "cur_1"
    assert len(response.deliveries) == 2

    first = response.deliveries[0]
    assert isinstance(first, Delivery)
    assert first.first_attempted_at == datetime(2026, 12, 1, 0, 0, 5, tzinfo=timezone.utc)
    assert first.next_retry_at == datetime(2026, 12, 1, 0, 5, 0, tzinfo=timezone.utc)
    assert first.exhausted_at == datetime(2026, 12, 31, 0, 0, 0, tzinfo=timezone.utc)
    assert first.replay is True

    second = response.deliveries[1]
    assert isinstance(second, Delivery)
    assert second.first_attempted_at is None
    assert second.next_retry_at is None
    assert second.exhausted_at is None
    assert second.replay is None

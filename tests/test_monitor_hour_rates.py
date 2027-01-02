# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Dict, Tuple, Optional

import pytest

from tests.utils import send_with_mock_transport


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize(
    ("day", "hour", "rates"),
    [("1440", "60", ("40", "60", "40")), ("720", "30", None)],
)
async def test_the_account_names_the_hourly_credits_of_each_monitor_kind(
    day: str, hour: str, rates: Optional[Tuple[str, str, str]], asynchronous: bool
) -> None:
    billing: Dict[str, object] = {
        "activeDailyEstimate": "0",
        "activeHourlyBurn": "0",
        "creditsPerActiveMonitorDay": day,
        "creditsPerActiveMonitorHour": hour,
        "eventsIncluded": True,
        "instantCheckIntervalSeconds": 1,
        "unlimitedSlots": True,
    }
    if rates is not None:
        billing["creditsPerMonitorHour"] = dict(zip(("account", "keyword", "post"), rates, strict=True))
    _, account = await send_with_mock_transport(
        lambda client: client.account.retrieve(),
        lambda client: client.account.retrieve(),
        {
            "monitorBilling": billing,
            "monitorsAllowed": 1,
            "monitorsUsed": 0,
            "plan": "inactive",
            "subscription": {"status": "none"},
        },
        asynchronous,
    )

    assert account.monitor_billing.credits_per_active_monitor_day == day
    assert account.monitor_billing.credits_per_active_monitor_hour == hour
    each = account.monitor_billing.credits_per_monitor_hour
    assert (None if each is None else (each.account, each.keyword, each.post)) == rates

# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from typing import Dict, Optional

import pytest

from tests.utils import send_with_mock_transport


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize(("fee", "expected"), [({"signInCredits": "10"}, "10"), ({}, None)])
async def test_a_write_names_the_sign_in_it_charged(
    fee: Dict[str, str], expected: Optional[str], asynchronous: bool
) -> None:
    billing: Dict[str, object] = {
        "charged": False,
        "chargedCredits": "0",
        "plannedCredits": "10",
        "status": "not_charged",
        **fee,
    }
    _, write = await send_with_mock_transport(
        lambda client: client.x.write_actions.retrieve("7"),
        lambda client: client.x.write_actions.retrieve("7"),
        {"billing": billing},
        asynchronous,
        strict_response_validation=False,
    )

    assert write.billing.sign_in_credits == expected

# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

import pytest

from tests.utils import send_with_mock_transport


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_dm_history_says_it_leaves_out_encrypted_messages(asynchronous: bool) -> None:
    page = {
        "messages": [],
        "has_next_page": False,
        "next_cursor": "",
        "encrypted_messages_included": False,
    }
    _, history = await send_with_mock_transport(
        lambda client: client.x.dm.retrieve_history("1", account="nasa"),
        lambda client: client.x.dm.retrieve_history("1", account="nasa"),
        page,
        asynchronous,
    )

    assert history.encrypted_messages_included is False

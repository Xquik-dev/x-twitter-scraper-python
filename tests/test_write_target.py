# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Dict

import pytest

from tests.utils import send_with_mock_transport
from x_twitter_scraper.types.x.users import FollowCreateResponse

PERSON: Dict[str, object] = {
    "username": "example",
    "name": "Example",
    "profilePicture": "https://pbs.twimg.com/profile_images/example_normal.jpg",
    "isBlueVerified": True,
    "verifiedType": "Business",
    "affiliatesHighlightedLabel": {"description": "Example Org"},
}


async def follow(person: Dict[str, object], asynchronous: bool) -> FollowCreateResponse:
    _, result = await send_with_mock_transport(
        lambda client: client.x.users.follow.create("example", account="@reader", idempotency_key="follow-example"),
        lambda client: client.x.users.follow.create("example", account="@reader", idempotency_key="follow-example"),
        {"id": "1", "target": {"id": "2", "type": "user", **person}},
        asynchronous,
        "POST",
        strict_response_validation=False,
    )
    return result


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_a_write_names_the_person_it_targets(asynchronous: bool) -> None:
    target = (await follow(PERSON, asynchronous)).target

    assert target is not None
    assert target.affiliates_highlighted_label is not None
    assert target.affiliates_highlighted_label.description == "Example Org"
    assert target.to_dict(use_api_names=True) == {"id": "2", "type": "user", **PERSON}
    assert (target.username, target.name, target.verified_type) == ("example", "Example", "Business")
    assert target.profile_picture == PERSON["profilePicture"]
    assert target.is_blue_verified is True


@pytest.mark.parametrize("asynchronous", [False, True])
async def test_a_write_without_the_person_still_parses(asynchronous: bool) -> None:
    target = (await follow({}, asynchronous)).target

    assert target is not None
    assert target.id == "2"
    assert target.username is None
    assert target.name is None
    assert target.profile_picture is None
    assert target.is_blue_verified is None
    assert target.verified_type is None
    assert target.affiliates_highlighted_label is None

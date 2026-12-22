# SPDX-FileCopyrightText: 2026 Xquik contributors
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import pytest

from tests.utils import send_with_mock_transport
from x_twitter_scraper.types.shared import UserProfile
from x_twitter_scraper.types.shared.community import MembersFacepileCommunityMemberPreview

PICTURE = "https://pbs.twimg.com/profile_images/example_normal.jpg"


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("strict", [False, True], ids=["loose", "strict"])
async def test_member_previews_read_the_username_when_x_sends_one(asynchronous: bool, strict: bool) -> None:
    members = [
        {"id": "1", "username": "example_user", "profilePicture": PICTURE},
        {"id": "2", "profilePicture": PICTURE},
        {"id": "3", "username": "full_profile", "name": "Full Profile"},
    ]
    payload = {
        "community": {"id": "9", "name": "Example", "is_nsfw": False, "member_count": 3, "membersFacepile": members}
    }

    _, response = await send_with_mock_transport(
        lambda client: client.x.communities.retrieve_info("9"),
        lambda client: client.x.communities.retrieve_info("9"),
        payload,
        asynchronous,
        strict_response_validation=strict,
    )

    facepile = response.community.members_facepile
    assert facepile is not None
    named, unnamed, profile = facepile
    assert isinstance(named, MembersFacepileCommunityMemberPreview)
    assert named.username == "example_user"
    assert named.profile_picture == PICTURE
    assert isinstance(unnamed, MembersFacepileCommunityMemberPreview)
    assert unnamed.username is None
    assert isinstance(profile, UserProfile)
    assert response.to_dict() == payload

# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from x_twitter_scraper._compat import model_parse
from x_twitter_scraper.types.x import UserRetrieveInsightsResponse
from x_twitter_scraper.types.shared import UserProfile


def test_user_insights_decode_the_optional_profile() -> None:
    insights = {
        "userId": "42",
        "userName": "example",
        "followers": 10,
        "following": 2,
        "posts": 3,
        "postsPrivate": True,
        "sample": {"posts": 0, "read": 0},
    }
    user = {"id": "42", "username": "example", "name": "Example", "protected": True}
    response = model_parse(UserRetrieveInsightsResponse, {"insights": insights, "user": user})

    assert isinstance(response.user, UserProfile)
    assert response.user.username == "example"
    assert response.user.protected is True
    assert model_parse(UserRetrieveInsightsResponse, {"insights": insights}).user is None

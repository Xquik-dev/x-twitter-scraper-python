# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from x_twitter_scraper._compat import model_parse
from x_twitter_scraper.types.x import TweetTranslateResponse


def test_reads_the_message_of_a_null_translation() -> None:
    response = model_parse(
        TweetTranslateResponse,
        {"message": "X returned no translation for this post.", "translation": None},
    )

    assert response.translation is None
    assert response.message == "X returned no translation for this post."

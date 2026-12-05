# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing_extensions import Literal, TypeAlias

__all__ = ["KeywordEventType"]

KeywordEventType: TypeAlias = Literal[
    "tweet.new",
    "tweet.quote",
    "tweet.reply",
    "tweet.retweet",
    "tweet.media",
    "tweet.link",
    "tweet.poll",
    "tweet.mention",
    "tweet.hashtag",
    "tweet.longform",
]

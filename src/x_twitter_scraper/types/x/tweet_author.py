# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from ..shared.user_profile import UserProfile

__all__ = ["TweetAuthor"]


class TweetAuthor(UserProfile):
    """Author profile.

    Lookups fill a missing follower count from the author's profile when available,
    and omit fields X does not send.
    """

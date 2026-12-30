# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Optional

from pydantic import Field as FieldInfo

from ..shared.paginated_users import PaginatedUsers

__all__ = ["TweetGetRetweetersResponse"]


class TweetGetRetweetersResponse(PaginatedUsers):
    hidden_users: Optional[int] = FieldInfo(alias="hiddenUsers", default=None)
    """Number of accounts X counted on this page without returning their profiles.

    When X lists no accounts for the post, this equals the repost count X reported.
    """

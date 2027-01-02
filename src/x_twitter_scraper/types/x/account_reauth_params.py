# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["AccountReauthParams"]


class AccountReauthParams(TypedDict, total=False):
    password: Required[str]
    """Updated account password"""

    connection_attempt_id: str
    """An ID you generate to read this reconnect's status, even if the response never reaches you.

    Leave it out to get one in a pending response.
    """

    email: str
    """Email for the X account (updates stored email)"""

    manual_unlock_confirmed: bool
    """
    Set to true on API-key calls after settling a 429 with reason locked or challenge on x.com.

    Xquik does not store this flag, so send true on every retry, including after waiting. For locked, you can
    reconnect as soon as X unlocks the account, and a 1-hour rest starts only from the 3rd lock within an hour.
    For challenge, cooldowns last at least 1 hour, or longer after repeated failures. Send true first, and wait
    only if that call returns 429 with retryAfterMs. The default is false, and this field has no effect on
    suspended accounts.
    """

    totp_secret: str
    """Replacement Authenticator App TOTP secret. Omit it to reuse the saved secret."""

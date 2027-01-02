# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .shared.currency import Currency

__all__ = ["CreditTopupBalanceResponse"]


class CreditTopupBalanceResponse(BaseModel):
    charged_currency: Currency = FieldInfo(alias="chargedCurrency")
    """Currency the checkout charges."""

    charged_minor_units: int = FieldInfo(alias="chargedMinorUnits")
    """Amount the checkout charges before tax, in the currency's smallest unit.

    JPY and KRW have no decimals, so 1580 JPY is ¥1,580.
    """

    redirect_url: str
    """Stable Xquik redirect URL for the active checkout."""

    url: str
    """Same stable Xquik redirect URL as redirect_url.

    The response never exposes the hosted checkout URL.
    """

    grant_visible: Optional[bool] = FieldInfo(alias="grantVisible", default=None)
    """True only when the paid credit grant for the authenticated account is visible."""

    max_poll_attempts: Optional[int] = FieldInfo(alias="maxPollAttempts", default=None)
    """Maximum number of status_url poll attempts while processing, or 0 when terminal."""

    poll_after_seconds: Optional[Literal[2]] = None
    """Seconds to wait before polling status_url again while processing, or null when terminal."""

    status: Optional[Literal["paid", "processing", "failed", "expired"]] = None
    """Current checkout session status."""

    status_url: Optional[str] = None
    """Authenticated URL to poll for checkout session status."""

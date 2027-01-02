# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .shared.currency import Currency

__all__ = ["CreditRetrieveTopupStatusResponse"]


class CreditRetrieveTopupStatusResponse(BaseModel):
    status: Literal["paid", "processing", "failed", "expired"]

    amount_dollars: Optional[int] = None
    """Dollar amount requested for the top-up."""

    charged_currency: Optional[Currency] = FieldInfo(alias="chargedCurrency", default=None)
    """Currency the checkout charged."""

    charged_minor_units: Optional[int] = FieldInfo(alias="chargedMinorUnits", default=None)
    """Amount the checkout charged before tax, in the currency's smallest unit.

    JPY and KRW have no decimals, so 1580 JPY is ¥1,580.
    """

    credits: Optional[str] = None
    """Bigint string credit amount granted or pending."""

    grant_visible: Optional[bool] = FieldInfo(alias="grantVisible", default=None)
    """True only when the paid credit grant for the authenticated account is visible."""

    max_poll_attempts: Optional[int] = FieldInfo(alias="maxPollAttempts", default=None)
    """Maximum number of status_url poll attempts while processing, or 0 when terminal."""

    poll_after_seconds: Optional[Literal[2]] = None
    """Seconds to wait before polling status_url again while processing, or null when terminal."""

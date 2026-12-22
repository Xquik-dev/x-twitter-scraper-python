# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from .._models import BaseModel

__all__ = ["WebhookReplayResponse"]


class WebhookReplayResponse(BaseModel):
    queued: int
    """Number of deliveries queued for replay."""

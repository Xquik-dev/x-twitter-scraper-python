# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import List, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["DmRetrieveHistoryResponse", "Message"]


class Message(BaseModel):
    id: str

    receiver_id: str = FieldInfo(alias="receiverId")

    sender_id: str = FieldInfo(alias="senderId")

    created_at: Optional[str] = FieldInfo(alias="createdAt", default=None)

    media_url: Optional[str] = FieldInfo(alias="mediaUrl", default=None)
    """URL of attached media (image, GIF, or video).

    Omitted when the message has no media attachment.
    """

    text: Optional[str] = None
    """Text as x.com shows it, with `&`, `<` & `>` decoded."""


class DmRetrieveHistoryResponse(BaseModel):
    encrypted_messages_included: bool = FieldInfo(alias="encryptedMessagesIncluded")
    """Always false.

    Indicates that encrypted direct messages are excluded from this response and
    Xquik cannot tell whether any exist.
    """

    has_next_page: bool

    messages: List[Message]

    next_cursor: str

    next_step: Optional[str] = None
    """What to do next.

    Only a page with more pages has it, and a final page leaves it out.
    """

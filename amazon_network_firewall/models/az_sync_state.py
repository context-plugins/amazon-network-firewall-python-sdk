from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attachment import Attachment, AttachmentDict


class AzSyncState(SdkBaseModel):
    attachment: Optional[Attachment] = Field(default=UNSET, alias="Attachment")


class AzSyncStateDict(TypedDict):
    attachment: NotRequired[AttachmentDict]

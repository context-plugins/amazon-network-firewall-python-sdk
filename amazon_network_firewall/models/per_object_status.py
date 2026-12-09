from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.sync_status import SyncStatusOrStr


class PerObjectStatus(SdkBaseModel):
    sync_status: Optional[SyncStatusOrStr] = Field(default=UNSET, alias="SyncStatus")
    """Indicates whether this object is in sync with the version indicated in the update token."""

    update_token: Optional[str] = Field(default=UNSET, alias="UpdateToken")
    """The current version of the object that is either in sync or pending synchronization."""


class PerObjectStatusDict(TypedDict):
    sync_status: NotRequired[SyncStatusOrStr]
    update_token: NotRequired[str]

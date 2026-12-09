from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RuleSummary(SdkBaseModel):
    sid: Optional[str] = Field(default=UNSET, alias="SID")
    """The unique identifier (Signature ID) of the Suricata rule."""

    msg: Optional[str] = Field(default=UNSET, alias="Msg")
    """The contents taken from the rule's msg field."""

    metadata: Optional[str] = Field(default=UNSET, alias="Metadata")
    """The contents of the rule's metadata."""


class RuleSummaryDict(TypedDict):
    sid: NotRequired[str]
    msg: NotRequired[str]
    metadata: NotRequired[str]

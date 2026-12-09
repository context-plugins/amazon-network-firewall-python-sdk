from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action import ActionOrStr


class StatefulRuleGroupOverride(SdkBaseModel):
    action: Optional[ActionOrStr] = Field(default=UNSET, alias="Action")
    """The action that changes the rule group from DROP to ALERT. This only applies to managed rule groups."""


class StatefulRuleGroupOverrideDict(TypedDict):
    action: NotRequired[ActionOrStr]

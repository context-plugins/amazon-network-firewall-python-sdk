from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_ips_rule_group_override import ActionIpsRuleGroupOverrideOrStr


class IpsRuleGroupOverride(SdkBaseModel):
    action: Optional[ActionIpsRuleGroupOverrideOrStr] = Field(default=UNSET, alias="Action")
    """The action that changes the rule group from DROP to ALERT. This only applies to managed rule groups."""


class IpsRuleGroupOverrideDict(TypedDict):
    action: NotRequired[ActionIpsRuleGroupOverrideOrStr]

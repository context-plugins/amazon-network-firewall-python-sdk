from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ips_rule_group import IpsRuleGroup, IpsRuleGroupDict
from .ips_rule_group_override import IpsRuleGroupOverride, IpsRuleGroupOverrideDict


class IpsRuleGroupEntry(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) of an existing IPS engine rule group to reference in this entry. Provide either
    ResourceArn to reference an existing rule group or InlineRuleGroup to embed a rule group in the policy."""

    inline_rule_group: Optional[IpsRuleGroup] = Field(default=UNSET, alias="InlineRuleGroup")
    override: Optional[IpsRuleGroupOverride] = Field(default=UNSET, alias="Override")


class IpsRuleGroupEntryDict(TypedDict):
    resource_arn: NotRequired[str]
    inline_rule_group: NotRequired[IpsRuleGroupDict]
    override: NotRequired[IpsRuleGroupOverrideDict]

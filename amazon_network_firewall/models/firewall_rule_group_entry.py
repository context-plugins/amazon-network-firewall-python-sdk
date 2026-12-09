from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .firewall_rule_group import FirewallRuleGroup, FirewallRuleGroupDict


class FirewallRuleGroupEntry(SdkBaseModel):
    priority: Optional[int] = Field(default=UNSET, alias="Priority")
    """The priority of the rule group entry within the firewall section. Network Firewall evaluates the firewall
    section's entries in order of increasing priority value. Each entry in the firewall section must have a unique
    priority."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) of an existing firewall engine rule group to reference in this entry. Provide
    either ResourceArn to reference an existing rule group or InlineRuleGroup to embed a rule group in the policy."""

    inline_rule_group: Optional[FirewallRuleGroup] = Field(default=UNSET, alias="InlineRuleGroup")


class FirewallRuleGroupEntryDict(TypedDict):
    priority: NotRequired[int]
    resource_arn: NotRequired[str]
    inline_rule_group: NotRequired[FirewallRuleGroupDict]

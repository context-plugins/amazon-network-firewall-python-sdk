from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .firewall_rule_group import FirewallRuleGroup, FirewallRuleGroupDict
from .ips_rule_group import IpsRuleGroup, IpsRuleGroupDict
from .rule_group import RuleGroup, RuleGroupDict
from .rule_group_response import RuleGroupResponse, RuleGroupResponseDict


class DescribeRuleGroupResponse(SdkBaseModel):
    update_token: str = Field(alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the rule
    group. The token marks the state of the rule group resource at the time of the request. To make changes to the rule
    group, you provide the token in your request. Network Firewall uses the token to ensure that the rule group hasn't
    changed since you last retrieved it. If it has changed, the operation fails with an InvalidTokenException. If this
    happens, retrieve the rule group again to get a current copy of it with a current token. Reapply your changes as
    needed, then try the operation ag"""

    rule_group: Optional[RuleGroup] = Field(default=UNSET, alias="RuleGroup")
    firewall_rule_group: Optional[FirewallRuleGroup] = Field(default=UNSET, alias="FirewallRuleGroup")
    ips_rule_group: Optional[IpsRuleGroup] = Field(default=UNSET, alias="IpsRuleGroup")
    rule_group_response: RuleGroupResponse = Field(alias="RuleGroupResponse")


class DescribeRuleGroupResponseDict(TypedDict):
    update_token: str
    rule_group: NotRequired[RuleGroupDict]
    firewall_rule_group: NotRequired[FirewallRuleGroupDict]
    ips_rule_group: NotRequired[IpsRuleGroupDict]
    rule_group_response: RuleGroupResponseDict

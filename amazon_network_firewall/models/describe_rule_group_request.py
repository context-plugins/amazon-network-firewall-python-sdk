from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_output_format import RuleOutputFormatOrStr
from .enums.type_stateful import TypeStatefulOrStr


class DescribeRuleGroupRequest(SdkBaseModel):
    rule_group_name: Optional[str] = Field(default=UNSET, alias="RuleGroupName")
    """The descriptive name of the rule group. You can't change the name of a rule group after you create it. You must
    specify the ARN or the name, and you can specify both."""

    rule_group_arn: Optional[str] = Field(default=UNSET, alias="RuleGroupArn")
    """The Amazon Resource Name (ARN) of the rule group. You must specify the ARN or the name, and you can specify
    both."""

    type_: Optional[TypeStatefulOrStr] = Field(default=UNSET, alias="Type")
    """Indicates the type of the rule group. Valid values are: STATELESS - Stateless rules, for use in a Classic Network
    Firewall policy. STATEFUL - Stateful rules, for use in a Classic Network Firewall policy. FIREWALL - Firewall engine
    rules, for use in a Next Generation policy. IPS - IPS engine rules, for use in a Next Generation policy. This
    setting is required for requests that do not include the RuleGroupARN."""

    analyze_rule_group: Optional[bool] = Field(default=UNSET, alias="AnalyzeRuleGroup")
    """Indicates whether you want Network Firewall to analyze the stateless rules in the rule group for rule behavior
    such as asymmetric routing. If set to TRUE, Network Firewall runs the analysis."""

    rule_output_format: Optional[RuleOutputFormatOrStr] = Field(default=UNSET, alias="RuleOutputFormat")
    """For a firewall engine rule group, the format in which to return the rules. Specify one of the following values:
    FIREWALL_RULES - Returns the rules as structured FirewallRule objects. RULES_STRING - Returns the rules as a
    Suricata-compatible firewall-mode rule string. If you don't specify a format, Network Firewall returns the rules in
    the format you provided them in. This setting applies only to FIREWALL and IPS rule groups; IPS engine rule groups
    support only RULES_STRING."""


class DescribeRuleGroupRequestDict(TypedDict):
    rule_group_name: NotRequired[str]
    rule_group_arn: NotRequired[str]
    type_: NotRequired[TypeStatefulOrStr]
    analyze_rule_group: NotRequired[bool]
    rule_output_format: NotRequired[RuleOutputFormatOrStr]

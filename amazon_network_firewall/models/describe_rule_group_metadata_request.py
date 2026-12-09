from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_stateful import TypeStatefulOrStr


class DescribeRuleGroupMetadataRequest(SdkBaseModel):
    rule_group_name: Optional[str] = Field(default=UNSET, alias="RuleGroupName")
    """The descriptive name of the rule group. You can't change the name of a rule group after you create it. You must
    specify the ARN or the name, and you can specify both."""

    rule_group_arn: Optional[str] = Field(default=UNSET, alias="RuleGroupArn")
    """The descriptive name of the rule group. You can't change the name of a rule group after you create it. You must
    specify the ARN or the name, and you can specify both."""

    type_: Optional[TypeStatefulOrStr] = Field(default=UNSET, alias="Type")
    """Indicates the type of the rule group. Valid values are: STATELESS - Stateless rules, for use in a Classic Network
    Firewall policy. STATEFUL - Stateful rules, for use in a Classic Network Firewall policy. FIREWALL - Firewall engine
    rules, for use in a Next Generation policy. IPS - IPS engine rules, for use in a Next Generation policy. This
    setting is required for requests that do not include the RuleGroupARN."""


class DescribeRuleGroupMetadataRequestDict(TypedDict):
    rule_group_name: NotRequired[str]
    rule_group_arn: NotRequired[str]
    type_: NotRequired[TypeStatefulOrStr]

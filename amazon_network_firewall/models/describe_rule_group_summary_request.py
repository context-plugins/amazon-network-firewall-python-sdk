from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_network_firewall_operations_api import TypeAwsNetworkFirewallOperationsApiOrStr


class DescribeRuleGroupSummaryRequest(SdkBaseModel):
    rule_group_name: Optional[str] = Field(default=UNSET, alias="RuleGroupName")
    """The descriptive name of the rule group. You can't change the name of a rule group after you create it. You must
    specify the ARN or the name, and you can specify both."""

    rule_group_arn: Optional[str] = Field(default=UNSET, alias="RuleGroupArn")
    """Required. The Amazon Resource Name (ARN) of the rule group. You must specify the ARN or the name, and you can
    specify both."""

    type_: Optional[TypeAwsNetworkFirewallOperationsApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of rule group you want a summary for. This is a required field. Valid value: STATEFUL Note that
    STATELESS exists but is not currently supported. If you provide STATELESS, an exception is returned."""


class DescribeRuleGroupSummaryRequestDict(TypedDict):
    rule_group_name: NotRequired[str]
    rule_group_arn: NotRequired[str]
    type_: NotRequired[TypeAwsNetworkFirewallOperationsApiOrStr]

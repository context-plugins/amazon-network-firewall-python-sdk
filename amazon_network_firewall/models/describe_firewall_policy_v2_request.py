from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_output_format_aws_network_firewall_firewall_policy_v2_api import (
    RuleOutputFormatAwsNetworkFirewallFirewallPolicyV2ApiOrStr,
)


class DescribeFirewallPolicyV2Request(SdkBaseModel):
    firewall_policy_v2_arn: Optional[str] = Field(default=UNSET, alias="FirewallPolicyV2Arn")
    """The Amazon Resource Name (ARN) of the Next Generation policy. You must specify the ARN or the name, and you can
    specify both."""

    firewall_policy_v2_name: Optional[str] = Field(default=UNSET, alias="FirewallPolicyV2Name")
    """The descriptive name of the Next Generation policy. You can't change the name of a firewall policy after you
    create it. You must specify the ARN or the name, and you can specify both."""

    rule_output_format: Optional[RuleOutputFormatAwsNetworkFirewallFirewallPolicyV2ApiOrStr] = Field(
        default=UNSET, alias="RuleOutputFormat"
    )
    """The format in which to return the rules of any firewall engine rule groups that are embedded in the policy.
    Specify FIREWALL_RULES for structured FirewallRule objects or RULES_STRING for a Suricata-compatible firewall-mode
    rule string. If you don't specify a format, Network Firewall returns each embedded rule group in the format you
    provided it in. Referenced rule groups aren't affected."""


class DescribeFirewallPolicyV2RequestDict(TypedDict):
    firewall_policy_v2_arn: NotRequired[str]
    firewall_policy_v2_name: NotRequired[str]
    rule_output_format: NotRequired[RuleOutputFormatAwsNetworkFirewallFirewallPolicyV2ApiOrStr]

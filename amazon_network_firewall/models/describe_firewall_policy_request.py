from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeFirewallPolicyRequest(SdkBaseModel):
    firewall_policy_name: Optional[str] = Field(default=UNSET, alias="FirewallPolicyName")
    """The descriptive name of the firewall policy. You can't change the name of a firewall policy after you create it.
    You must specify the ARN or the name, and you can specify both."""

    firewall_policy_arn: Optional[str] = Field(default=UNSET, alias="FirewallPolicyArn")
    """The Amazon Resource Name (ARN) of the firewall policy. You must specify the ARN or the name, and you can specify
    both."""


class DescribeFirewallPolicyRequestDict(TypedDict):
    firewall_policy_name: NotRequired[str]
    firewall_policy_arn: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteFirewallPolicyV2Request(SdkBaseModel):
    firewall_policy_v2_arn: Optional[str] = Field(default=UNSET, alias="FirewallPolicyV2Arn")
    """The Amazon Resource Name (ARN) of the Next Generation policy. You must specify the ARN or the name, and you can
    specify both."""

    firewall_policy_v2_name: Optional[str] = Field(default=UNSET, alias="FirewallPolicyV2Name")
    """The descriptive name of the Next Generation policy. You can't change the name of a firewall policy after you
    create it. You must specify the ARN or the name, and you can specify both."""


class DeleteFirewallPolicyV2RequestDict(TypedDict):
    firewall_policy_v2_arn: NotRequired[str]
    firewall_policy_v2_name: NotRequired[str]

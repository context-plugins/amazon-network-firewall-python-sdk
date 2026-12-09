from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeFirewallRequest(SdkBaseModel):
    firewall_name: Optional[str] = Field(default=UNSET, alias="FirewallName")
    """The descriptive name of the firewall. You can't change the name of a firewall after you create it. You must
    specify the ARN or the name, and you can specify both."""

    firewall_arn: Optional[str] = Field(default=UNSET, alias="FirewallArn")
    """The Amazon Resource Name (ARN) of the firewall. You must specify the ARN or the name, and you can specify
    both."""


class DescribeFirewallRequestDict(TypedDict):
    firewall_name: NotRequired[str]
    firewall_arn: NotRequired[str]

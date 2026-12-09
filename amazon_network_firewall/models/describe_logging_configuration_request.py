from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeLoggingConfigurationRequest(SdkBaseModel):
    firewall_arn: Optional[str] = Field(default=UNSET, alias="FirewallArn")
    """The Amazon Resource Name (ARN) of the firewall. You must specify the ARN or the name, and you can specify
    both."""

    firewall_name: Optional[str] = Field(default=UNSET, alias="FirewallName")
    """The descriptive name of the firewall. You can't change the name of a firewall after you create it. You must
    specify the ARN or the name, and you can specify both."""


class DescribeLoggingConfigurationRequestDict(TypedDict):
    firewall_arn: NotRequired[str]
    firewall_name: NotRequired[str]

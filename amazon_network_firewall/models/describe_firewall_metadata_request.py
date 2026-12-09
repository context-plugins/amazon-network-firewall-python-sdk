from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeFirewallMetadataRequest(SdkBaseModel):
    firewall_arn: Optional[str] = Field(default=UNSET, alias="FirewallArn")
    """The Amazon Resource Name (ARN) of the firewall."""


class DescribeFirewallMetadataRequestDict(TypedDict):
    firewall_arn: NotRequired[str]

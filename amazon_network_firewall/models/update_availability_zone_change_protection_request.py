from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateAvailabilityZoneChangeProtectionRequest(SdkBaseModel):
    update_token: Optional[str] = Field(default=UNSET, alias="UpdateToken")
    """An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that
    access the firewall. The token marks the state of the firewall resource at the time of the request. To make an
    unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall
    performs your updates regardless of whether the firewall has changed since you last retrieved it. To make a
    conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to
    ensure that the firewall hasn't changed s"""

    firewall_arn: Optional[str] = Field(default=UNSET, alias="FirewallArn")
    """The Amazon Resource Name (ARN) of the firewall. You must specify the ARN or the name, and you can specify
    both."""

    firewall_name: Optional[str] = Field(default=UNSET, alias="FirewallName")
    """The descriptive name of the firewall. You can't change the name of a firewall after you create it. You must
    specify the ARN or the name, and you can specify both."""

    availability_zone_change_protection: bool = Field(alias="AvailabilityZoneChangeProtection")
    """A setting indicating whether the firewall is protected against changes to the subnet associations. Use this
    setting to protect against accidentally modifying the subnet associations for a firewall that is in use. When you
    create a firewall, the operation initializes this setting to TRUE."""


class UpdateAvailabilityZoneChangeProtectionRequestDict(TypedDict):
    update_token: NotRequired[str]
    firewall_arn: NotRequired[str]
    firewall_name: NotRequired[str]
    availability_zone_change_protection: bool

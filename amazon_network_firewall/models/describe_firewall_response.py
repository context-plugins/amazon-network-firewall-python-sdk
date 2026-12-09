from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .firewall import Firewall, FirewallDict
from .firewall_status import FirewallStatus, FirewallStatusDict


class DescribeFirewallResponse(SdkBaseModel):
    update_token: Optional[str] = Field(default=UNSET, alias="UpdateToken")
    """An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that
    access the firewall. The token marks the state of the firewall resource at the time of the request. To make an
    unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall
    performs your updates regardless of whether the firewall has changed since you last retrieved it. To make a
    conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to
    ensure that the firewall hasn't changed s"""

    firewall: Optional[Firewall] = Field(default=UNSET, alias="Firewall")
    firewall_status: Optional[FirewallStatus] = Field(default=UNSET, alias="FirewallStatus")


class DescribeFirewallResponseDict(TypedDict):
    update_token: NotRequired[str]
    firewall: NotRequired[FirewallDict]
    firewall_status: NotRequired[FirewallStatusDict]

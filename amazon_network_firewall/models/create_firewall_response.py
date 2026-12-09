from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .firewall import Firewall, FirewallDict
from .firewall_status import FirewallStatus, FirewallStatusDict


class CreateFirewallResponse(SdkBaseModel):
    firewall: Optional[Firewall] = Field(default=UNSET, alias="Firewall")
    firewall_status: Optional[FirewallStatus] = Field(default=UNSET, alias="FirewallStatus")


class CreateFirewallResponseDict(TypedDict):
    firewall: NotRequired[FirewallDict]
    firewall_status: NotRequired[FirewallStatusDict]

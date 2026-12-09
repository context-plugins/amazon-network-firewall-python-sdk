from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_set import IpSet, IpSetDict


class PolicyVariables(SdkBaseModel):
    rule_variables: Optional[dict[str, IpSet]] = Field(default=UNSET, alias="RuleVariables")
    """The IPv4 or IPv6 addresses in CIDR notation to use for the Suricata HOME_NET variable. If your firewall uses an
    inspection VPC, you might want to override the HOME_NET variable with the CIDRs of your home networks. If you don't
    override HOME_NET with your own CIDRs, Network Firewall by default uses the CIDR of your inspection VPC."""


class PolicyVariablesDict(TypedDict):
    rule_variables: NotRequired[dict[str, IpSetDict]]

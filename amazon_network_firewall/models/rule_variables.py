from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_set import IpSet, IpSetDict
from .port_set import PortSet, PortSetDict


class RuleVariables(SdkBaseModel):
    ip_sets: Optional[dict[str, IpSet]] = Field(default=UNSET, alias="IPSets")
    """A list of IP addresses and address ranges, in CIDR notation."""

    port_sets: Optional[dict[str, PortSet]] = Field(default=UNSET, alias="PortSets")
    """A list of port ranges."""


class RuleVariablesDict(TypedDict):
    ip_sets: NotRequired[dict[str, IpSetDict]]
    port_sets: NotRequired[dict[str, PortSetDict]]

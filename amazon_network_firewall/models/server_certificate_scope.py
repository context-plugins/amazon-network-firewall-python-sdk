from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address import Address, AddressDict
from .port_range import PortRange, PortRangeDict


class ServerCertificateScope(SdkBaseModel):
    sources: Optional[list[Address]] = Field(default=UNSET, alias="Sources")
    """The source IP addresses and address ranges to decrypt for inspection, in CIDR notation. If not specified, this
    matches with any source address."""

    destinations: Optional[list[Address]] = Field(default=UNSET, alias="Destinations")
    """The destination IP addresses and address ranges to decrypt for inspection, in CIDR notation. If not specified,
    this matches with any destination address."""

    source_ports: Optional[list[PortRange]] = Field(default=UNSET, alias="SourcePorts")
    """The source ports to decrypt for inspection, in Transmission Control Protocol (TCP) format. If not specified, this
    matches with any source port. You can specify individual ports, for example 1994, and you can specify port ranges,
    such as 1990:1994."""

    destination_ports: Optional[list[PortRange]] = Field(default=UNSET, alias="DestinationPorts")
    """The destination ports to decrypt for inspection, in Transmission Control Protocol (TCP) format. If not specified,
    this matches with any destination port. You can specify individual ports, for example 1994, and you can specify port
    ranges, such as 1990:1994."""

    protocols: Optional[list[int]] = Field(default=UNSET, alias="Protocols")
    """The protocols to inspect for, specified using the assigned internet protocol number (IANA) for each protocol. If
    not specified, this matches with any protocol. Network Firewall currently supports only TCP."""


class ServerCertificateScopeDict(TypedDict):
    sources: NotRequired[list[AddressDict]]
    destinations: NotRequired[list[AddressDict]]
    source_ports: NotRequired[list[PortRangeDict]]
    destination_ports: NotRequired[list[PortRangeDict]]
    protocols: NotRequired[list[int]]

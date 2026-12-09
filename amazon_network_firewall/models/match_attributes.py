from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address import Address, AddressDict
from .port_range import PortRange, PortRangeDict
from .tcp_flag_field import TcpFlagField, TcpFlagFieldDict


class MatchAttributes(SdkBaseModel):
    sources: Optional[list[Address]] = Field(default=UNSET, alias="Sources")
    """The source IP addresses and address ranges to inspect for, in CIDR notation. If not specified, this matches with
    any source address."""

    destinations: Optional[list[Address]] = Field(default=UNSET, alias="Destinations")
    """The destination IP addresses and address ranges to inspect for, in CIDR notation. If not specified, this matches
    with any destination address."""

    source_ports: Optional[list[PortRange]] = Field(default=UNSET, alias="SourcePorts")
    """The source port to inspect for. You can specify an individual port, for example 1994 and you can specify a port
    range, for example 1990:1994. To match with any port, specify ANY. If not specified, this matches with any source
    port. This setting is only used for protocols 6 (TCP) and 17 (UDP)."""

    destination_ports: Optional[list[PortRange]] = Field(default=UNSET, alias="DestinationPorts")
    """The destination port to inspect for. You can specify an individual port, for example 1994 and you can specify a
    port range, for example 1990:1994. To match with any port, specify ANY. This setting is only used for protocols 6
    (TCP) and 17 (UDP)."""

    protocols: Optional[list[int]] = Field(default=UNSET, alias="Protocols")
    """The protocols to inspect for, specified using the assigned internet protocol number (IANA) for each protocol. If
    not specified, this matches with any protocol."""

    tcp_flags: Optional[list[TcpFlagField]] = Field(default=UNSET, alias="TCPFlags")
    """The TCP flags and masks to inspect for. If not specified, this matches with any settings. This setting is only
    used for protocol 6 (TCP)."""


class MatchAttributesDict(TypedDict):
    sources: NotRequired[list[AddressDict]]
    destinations: NotRequired[list[AddressDict]]
    source_ports: NotRequired[list[PortRangeDict]]
    destination_ports: NotRequired[list[PortRangeDict]]
    protocols: NotRequired[list[int]]
    tcp_flags: NotRequired[list[TcpFlagFieldDict]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.direction import DirectionOrStr
from .enums.protocol import ProtocolOrStr


class Header(SdkBaseModel):
    protocol: ProtocolOrStr = Field(alias="Protocol")
    """The protocol to inspect for. To specify all, you can use IP, because all traffic on Amazon Web Services and on
    the internet is IP."""

    source: str = Field(alias="Source")
    """The source IP address or address range to inspect for, in CIDR notation. To match with any address, specify ANY.
    Specify an IP address or a block of IP addresses in Classless Inter-Domain Routing (CIDR) notation. Network Firewall
    supports all address ranges for IPv4 and IPv6. Examples: To configure Network Firewall to inspect for the IP address
    192.0.2.44, specify 192.0.2.44/32. To configure Network Firewall to inspect for IP addresses from 192.0.2.0 to
    192.0.2.255, specify 192.0.2.0/24. To configure Network Firewall to inspect for the IP address
    1111:0000:0000:0000:0000:0000:0000:0111, specif"""

    source_port: str = Field(alias="SourcePort")
    """The source port to inspect for. You can specify an individual port, for example 1994 and you can specify a port
    range, for example 1990:1994. To match with any port, specify ANY."""

    direction: DirectionOrStr = Field(alias="Direction")
    """The direction of traffic flow to inspect. If set to ANY, the inspection matches bidirectional traffic, both from
    the source to the destination and from the destination to the source. If set to FORWARD, the inspection only matches
    traffic going from the source to the destination."""

    destination: str = Field(alias="Destination")
    """The destination IP address or address range to inspect for, in CIDR notation. To match with any address, specify
    ANY. Specify an IP address or a block of IP addresses in Classless Inter-Domain Routing (CIDR) notation. Network
    Firewall supports all address ranges for IPv4 and IPv6. Examples: To configure Network Firewall to inspect for the
    IP address 192.0.2.44, specify 192.0.2.44/32. To configure Network Firewall to inspect for IP addresses from
    192.0.2.0 to 192.0.2.255, specify 192.0.2.0/24. To configure Network Firewall to inspect for the IP address
    1111:0000:0000:0000:0000:0000:0000:0111, s"""

    destination_port: str = Field(alias="DestinationPort")
    """The destination port to inspect for. You can specify an individual port, for example 1994 and you can specify a
    port range, for example 1990:1994. To match with any port, specify ANY."""


class HeaderDict(TypedDict):
    protocol: ProtocolOrStr
    source: str
    source_port: str
    direction: DirectionOrStr
    destination: str
    destination_port: str

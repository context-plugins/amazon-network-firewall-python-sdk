from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Address(SdkBaseModel):
    address_definition: str = Field(alias="AddressDefinition")
    """Specify an IP address or a block of IP addresses in Classless Inter-Domain Routing (CIDR) notation. Network
    Firewall supports all address ranges for IPv4 and IPv6. Examples: To configure Network Firewall to inspect for the
    IP address 192.0.2.44, specify 192.0.2.44/32. To configure Network Firewall to inspect for IP addresses from
    192.0.2.0 to 192.0.2.255, specify 192.0.2.0/24. To configure Network Firewall to inspect for the IP address
    1111:0000:0000:0000:0000:0000:0000:0111, specify 1111:0000:0000:0000:0000:0000:0000:0111/128. To configure Network
    Firewall to inspect for IP addresses from 111"""


class AddressDict(TypedDict):
    address_definition: str

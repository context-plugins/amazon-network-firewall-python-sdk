from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressTypeAwsNetworkFirewallOperationsApi(str, Enum):
    """The IP address type of the Firewall subnet in the Availability Zone. You can't change the IP address type after
    you create the subnet."""

    DUALSTACK = "DUALSTACK"
    IPV4 = "IPV4"
    IPV6 = "IPV6"

    __str__ = str.__str__


IpAddressTypeAwsNetworkFirewallOperationsApiOrStr: TypeAlias = Annotated[
    IpAddressTypeAwsNetworkFirewallOperationsApi | str,
    open_enum_validator(IpAddressTypeAwsNetworkFirewallOperationsApi),
]

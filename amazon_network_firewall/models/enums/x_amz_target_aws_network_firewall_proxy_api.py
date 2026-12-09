from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsNetworkFirewallProxyApi(str, Enum):
    NETWORK_FIREWALL_20201112_CREATE_PROXY = "NetworkFirewall_20201112.CreateProxy"

    __str__ = str.__str__


XAmzTargetAwsNetworkFirewallProxyApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsNetworkFirewallProxyApi | str, open_enum_validator(XAmzTargetAwsNetworkFirewallProxyApi)
]

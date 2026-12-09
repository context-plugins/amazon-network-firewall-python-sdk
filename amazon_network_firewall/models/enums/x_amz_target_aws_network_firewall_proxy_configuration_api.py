from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsNetworkFirewallProxyConfigurationApi(str, Enum):
    NETWORK_FIREWALL_20201112_CREATE_PROXY_CONFIGURATION = "NetworkFirewall_20201112.CreateProxyConfiguration"

    __str__ = str.__str__


XAmzTargetAwsNetworkFirewallProxyConfigurationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsNetworkFirewallProxyConfigurationApi | str,
    open_enum_validator(XAmzTargetAwsNetworkFirewallProxyConfigurationApi),
]

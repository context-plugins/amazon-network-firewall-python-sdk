from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsNetworkFirewallProxyRuleApi(str, Enum):
    NETWORK_FIREWALL_20201112_CREATE_PROXY_RULES = "NetworkFirewall_20201112.CreateProxyRules"

    __str__ = str.__str__


XAmzTargetAwsNetworkFirewallProxyRuleApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsNetworkFirewallProxyRuleApi | str, open_enum_validator(XAmzTargetAwsNetworkFirewallProxyRuleApi)
]

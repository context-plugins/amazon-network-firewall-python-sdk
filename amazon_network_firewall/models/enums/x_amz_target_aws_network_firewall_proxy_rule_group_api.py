from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsNetworkFirewallProxyRuleGroupApi(str, Enum):
    NETWORK_FIREWALL_20201112_CREATE_PROXY_RULE_GROUP = "NetworkFirewall_20201112.CreateProxyRuleGroup"

    __str__ = str.__str__


XAmzTargetAwsNetworkFirewallProxyRuleGroupApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsNetworkFirewallProxyRuleGroupApi | str,
    open_enum_validator(XAmzTargetAwsNetworkFirewallProxyRuleGroupApi),
]

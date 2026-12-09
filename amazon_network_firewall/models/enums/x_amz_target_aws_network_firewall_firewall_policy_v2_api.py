from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsNetworkFirewallFirewallPolicyV2Api(str, Enum):
    NETWORK_FIREWALL_20201112_CREATE_FIREWALL_POLICY_V2 = "NetworkFirewall_20201112.CreateFirewallPolicyV2"

    __str__ = str.__str__


XAmzTargetAwsNetworkFirewallFirewallPolicyV2ApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsNetworkFirewallFirewallPolicyV2Api | str,
    open_enum_validator(XAmzTargetAwsNetworkFirewallFirewallPolicyV2Api),
]

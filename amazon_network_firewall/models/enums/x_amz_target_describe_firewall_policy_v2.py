from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFirewallPolicyV2(str, Enum):
    NETWORK_FIREWALL_20201112_DESCRIBE_FIREWALL_POLICY_V2 = "NetworkFirewall_20201112.DescribeFirewallPolicyV2"

    __str__ = str.__str__


XAmzTargetDescribeFirewallPolicyV2OrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFirewallPolicyV2 | str, open_enum_validator(XAmzTargetDescribeFirewallPolicyV2)
]

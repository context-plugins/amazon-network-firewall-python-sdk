from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFirewallPolicy(str, Enum):
    NETWORK_FIREWALL_20201112_DESCRIBE_FIREWALL_POLICY = "NetworkFirewall_20201112.DescribeFirewallPolicy"

    __str__ = str.__str__


XAmzTargetDescribeFirewallPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFirewallPolicy | str, open_enum_validator(XAmzTargetDescribeFirewallPolicy)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFirewall(str, Enum):
    NETWORK_FIREWALL_20201112_DESCRIBE_FIREWALL = "NetworkFirewall_20201112.DescribeFirewall"

    __str__ = str.__str__


XAmzTargetDescribeFirewallOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFirewall | str, open_enum_validator(XAmzTargetDescribeFirewall)
]

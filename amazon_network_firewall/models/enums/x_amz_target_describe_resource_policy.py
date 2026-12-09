from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeResourcePolicy(str, Enum):
    NETWORK_FIREWALL_20201112_DESCRIBE_RESOURCE_POLICY = "NetworkFirewall_20201112.DescribeResourcePolicy"

    __str__ = str.__str__


XAmzTargetDescribeResourcePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeResourcePolicy | str, open_enum_validator(XAmzTargetDescribeResourcePolicy)
]

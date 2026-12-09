from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeProxy(str, Enum):
    NETWORK_FIREWALL_20201112_DESCRIBE_PROXY = "NetworkFirewall_20201112.DescribeProxy"

    __str__ = str.__str__


XAmzTargetDescribeProxyOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeProxy | str, open_enum_validator(XAmzTargetDescribeProxy)
]

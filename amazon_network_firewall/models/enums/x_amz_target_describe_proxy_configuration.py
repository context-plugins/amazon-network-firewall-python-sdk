from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeProxyConfiguration(str, Enum):
    NETWORK_FIREWALL_20201112_DESCRIBE_PROXY_CONFIGURATION = "NetworkFirewall_20201112.DescribeProxyConfiguration"

    __str__ = str.__str__


XAmzTargetDescribeProxyConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeProxyConfiguration | str, open_enum_validator(XAmzTargetDescribeProxyConfiguration)
]

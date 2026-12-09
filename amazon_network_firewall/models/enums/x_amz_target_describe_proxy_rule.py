from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeProxyRule(str, Enum):
    NETWORK_FIREWALL_20201112_DESCRIBE_PROXY_RULE = "NetworkFirewall_20201112.DescribeProxyRule"

    __str__ = str.__str__


XAmzTargetDescribeProxyRuleOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeProxyRule | str, open_enum_validator(XAmzTargetDescribeProxyRule)
]

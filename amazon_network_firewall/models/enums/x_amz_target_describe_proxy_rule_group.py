from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeProxyRuleGroup(str, Enum):
    NETWORK_FIREWALL_20201112_DESCRIBE_PROXY_RULE_GROUP = "NetworkFirewall_20201112.DescribeProxyRuleGroup"

    __str__ = str.__str__


XAmzTargetDescribeProxyRuleGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeProxyRuleGroup | str, open_enum_validator(XAmzTargetDescribeProxyRuleGroup)
]

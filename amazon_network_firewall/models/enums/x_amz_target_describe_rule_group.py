from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRuleGroup(str, Enum):
    NETWORK_FIREWALL_20201112_DESCRIBE_RULE_GROUP = "NetworkFirewall_20201112.DescribeRuleGroup"

    __str__ = str.__str__


XAmzTargetDescribeRuleGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRuleGroup | str, open_enum_validator(XAmzTargetDescribeRuleGroup)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRuleGroupSummary(str, Enum):
    NETWORK_FIREWALL_20201112_DESCRIBE_RULE_GROUP_SUMMARY = "NetworkFirewall_20201112.DescribeRuleGroupSummary"

    __str__ = str.__str__


XAmzTargetDescribeRuleGroupSummaryOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRuleGroupSummary | str, open_enum_validator(XAmzTargetDescribeRuleGroupSummary)
]

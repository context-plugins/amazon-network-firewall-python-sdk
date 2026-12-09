from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRuleGroupMetadata(str, Enum):
    NETWORK_FIREWALL_20201112_DESCRIBE_RULE_GROUP_METADATA = "NetworkFirewall_20201112.DescribeRuleGroupMetadata"

    __str__ = str.__str__


XAmzTargetDescribeRuleGroupMetadataOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRuleGroupMetadata | str, open_enum_validator(XAmzTargetDescribeRuleGroupMetadata)
]

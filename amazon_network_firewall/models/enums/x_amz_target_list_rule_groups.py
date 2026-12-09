from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRuleGroups(str, Enum):
    NETWORK_FIREWALL_20201112_LIST_RULE_GROUPS = "NetworkFirewall_20201112.ListRuleGroups"

    __str__ = str.__str__


XAmzTargetListRuleGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetListRuleGroups | str, open_enum_validator(XAmzTargetListRuleGroups)
]

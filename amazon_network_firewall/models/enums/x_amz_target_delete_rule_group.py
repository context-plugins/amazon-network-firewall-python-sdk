from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteRuleGroup(str, Enum):
    NETWORK_FIREWALL_20201112_DELETE_RULE_GROUP = "NetworkFirewall_20201112.DeleteRuleGroup"

    __str__ = str.__str__


XAmzTargetDeleteRuleGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteRuleGroup | str, open_enum_validator(XAmzTargetDeleteRuleGroup)
]

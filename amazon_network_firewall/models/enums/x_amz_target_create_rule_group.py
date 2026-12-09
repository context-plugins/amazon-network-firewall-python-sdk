from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateRuleGroup(str, Enum):
    NETWORK_FIREWALL_20201112_CREATE_RULE_GROUP = "NetworkFirewall_20201112.CreateRuleGroup"

    __str__ = str.__str__


XAmzTargetCreateRuleGroupOrStr: TypeAlias = Annotated[
    XAmzTargetCreateRuleGroup | str, open_enum_validator(XAmzTargetCreateRuleGroup)
]

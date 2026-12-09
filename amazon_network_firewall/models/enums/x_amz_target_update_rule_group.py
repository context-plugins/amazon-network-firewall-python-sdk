from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateRuleGroup(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_RULE_GROUP = "NetworkFirewall_20201112.UpdateRuleGroup"

    __str__ = str.__str__


XAmzTargetUpdateRuleGroupOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateRuleGroup | str, open_enum_validator(XAmzTargetUpdateRuleGroup)
]

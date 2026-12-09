from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListProxyRuleGroups(str, Enum):
    NETWORK_FIREWALL_20201112_LIST_PROXY_RULE_GROUPS = "NetworkFirewall_20201112.ListProxyRuleGroups"

    __str__ = str.__str__


XAmzTargetListProxyRuleGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetListProxyRuleGroups | str, open_enum_validator(XAmzTargetListProxyRuleGroups)
]

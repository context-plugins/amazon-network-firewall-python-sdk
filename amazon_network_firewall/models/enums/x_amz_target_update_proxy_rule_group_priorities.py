from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateProxyRuleGroupPriorities(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_PROXY_RULE_GROUP_PRIORITIES = "NetworkFirewall_20201112.UpdateProxyRuleGroupPriorities"

    __str__ = str.__str__


XAmzTargetUpdateProxyRuleGroupPrioritiesOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateProxyRuleGroupPriorities | str, open_enum_validator(XAmzTargetUpdateProxyRuleGroupPriorities)
]

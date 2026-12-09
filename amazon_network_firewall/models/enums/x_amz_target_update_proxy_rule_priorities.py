from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateProxyRulePriorities(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_PROXY_RULE_PRIORITIES = "NetworkFirewall_20201112.UpdateProxyRulePriorities"

    __str__ = str.__str__


XAmzTargetUpdateProxyRulePrioritiesOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateProxyRulePriorities | str, open_enum_validator(XAmzTargetUpdateProxyRulePriorities)
]

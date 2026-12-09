from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteProxyRuleGroup(str, Enum):
    NETWORK_FIREWALL_20201112_DELETE_PROXY_RULE_GROUP = "NetworkFirewall_20201112.DeleteProxyRuleGroup"

    __str__ = str.__str__


XAmzTargetDeleteProxyRuleGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteProxyRuleGroup | str, open_enum_validator(XAmzTargetDeleteProxyRuleGroup)
]

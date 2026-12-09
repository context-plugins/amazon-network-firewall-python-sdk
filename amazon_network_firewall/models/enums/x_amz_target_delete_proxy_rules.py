from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteProxyRules(str, Enum):
    NETWORK_FIREWALL_20201112_DELETE_PROXY_RULES = "NetworkFirewall_20201112.DeleteProxyRules"

    __str__ = str.__str__


XAmzTargetDeleteProxyRulesOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteProxyRules | str, open_enum_validator(XAmzTargetDeleteProxyRules)
]

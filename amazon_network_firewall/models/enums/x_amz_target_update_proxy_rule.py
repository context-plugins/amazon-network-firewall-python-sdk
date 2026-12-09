from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateProxyRule(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_PROXY_RULE = "NetworkFirewall_20201112.UpdateProxyRule"

    __str__ = str.__str__


XAmzTargetUpdateProxyRuleOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateProxyRule | str, open_enum_validator(XAmzTargetUpdateProxyRule)
]

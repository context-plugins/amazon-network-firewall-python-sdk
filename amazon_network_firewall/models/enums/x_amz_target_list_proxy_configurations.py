from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListProxyConfigurations(str, Enum):
    NETWORK_FIREWALL_20201112_LIST_PROXY_CONFIGURATIONS = "NetworkFirewall_20201112.ListProxyConfigurations"

    __str__ = str.__str__


XAmzTargetListProxyConfigurationsOrStr: TypeAlias = Annotated[
    XAmzTargetListProxyConfigurations | str, open_enum_validator(XAmzTargetListProxyConfigurations)
]

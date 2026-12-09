from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListProxies(str, Enum):
    NETWORK_FIREWALL_20201112_LIST_PROXIES = "NetworkFirewall_20201112.ListProxies"

    __str__ = str.__str__


XAmzTargetListProxiesOrStr: TypeAlias = Annotated[
    XAmzTargetListProxies | str, open_enum_validator(XAmzTargetListProxies)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateProxy(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_PROXY = "NetworkFirewall_20201112.UpdateProxy"

    __str__ = str.__str__


XAmzTargetUpdateProxyOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateProxy | str, open_enum_validator(XAmzTargetUpdateProxy)
]

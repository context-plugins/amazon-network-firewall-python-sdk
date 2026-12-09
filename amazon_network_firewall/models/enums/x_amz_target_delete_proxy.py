from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteProxy(str, Enum):
    NETWORK_FIREWALL_20201112_DELETE_PROXY = "NetworkFirewall_20201112.DeleteProxy"

    __str__ = str.__str__


XAmzTargetDeleteProxyOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteProxy | str, open_enum_validator(XAmzTargetDeleteProxy)
]

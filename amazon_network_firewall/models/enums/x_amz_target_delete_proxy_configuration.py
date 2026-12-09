from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteProxyConfiguration(str, Enum):
    NETWORK_FIREWALL_20201112_DELETE_PROXY_CONFIGURATION = "NetworkFirewall_20201112.DeleteProxyConfiguration"

    __str__ = str.__str__


XAmzTargetDeleteProxyConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteProxyConfiguration | str, open_enum_validator(XAmzTargetDeleteProxyConfiguration)
]

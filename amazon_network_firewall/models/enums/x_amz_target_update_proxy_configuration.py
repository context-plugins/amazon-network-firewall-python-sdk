from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateProxyConfiguration(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_PROXY_CONFIGURATION = "NetworkFirewall_20201112.UpdateProxyConfiguration"

    __str__ = str.__str__


XAmzTargetUpdateProxyConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateProxyConfiguration | str, open_enum_validator(XAmzTargetUpdateProxyConfiguration)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateProxySettings(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_PROXY_SETTINGS = "NetworkFirewall_20201112.UpdateProxySettings"

    __str__ = str.__str__


XAmzTargetUpdateProxySettingsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateProxySettings | str, open_enum_validator(XAmzTargetUpdateProxySettings)
]

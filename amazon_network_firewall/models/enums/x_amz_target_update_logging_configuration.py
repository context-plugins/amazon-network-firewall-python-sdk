from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLoggingConfiguration(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_LOGGING_CONFIGURATION = "NetworkFirewall_20201112.UpdateLoggingConfiguration"

    __str__ = str.__str__


XAmzTargetUpdateLoggingConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLoggingConfiguration | str, open_enum_validator(XAmzTargetUpdateLoggingConfiguration)
]

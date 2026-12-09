from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateTlsInspectionConfiguration(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_TLS_INSPECTION_CONFIGURATION = "NetworkFirewall_20201112.UpdateTLSInspectionConfiguration"

    __str__ = str.__str__


XAmzTargetUpdateTlsInspectionConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateTlsInspectionConfiguration | str, open_enum_validator(XAmzTargetUpdateTlsInspectionConfiguration)
]

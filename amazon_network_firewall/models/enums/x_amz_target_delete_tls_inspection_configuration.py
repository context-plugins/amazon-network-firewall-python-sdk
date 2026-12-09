from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteTlsInspectionConfiguration(str, Enum):
    NETWORK_FIREWALL_20201112_DELETE_TLS_INSPECTION_CONFIGURATION = "NetworkFirewall_20201112.DeleteTLSInspectionConfiguration"

    __str__ = str.__str__


XAmzTargetDeleteTlsInspectionConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteTlsInspectionConfiguration | str, open_enum_validator(XAmzTargetDeleteTlsInspectionConfiguration)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateTlsInspectionConfiguration(str, Enum):
    NETWORK_FIREWALL_20201112_CREATE_TLS_INSPECTION_CONFIGURATION = "NetworkFirewall_20201112.CreateTLSInspectionConfiguration"

    __str__ = str.__str__


XAmzTargetCreateTlsInspectionConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetCreateTlsInspectionConfiguration | str, open_enum_validator(XAmzTargetCreateTlsInspectionConfiguration)
]

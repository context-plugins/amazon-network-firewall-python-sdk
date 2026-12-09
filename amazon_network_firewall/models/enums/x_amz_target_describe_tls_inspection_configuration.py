from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTlsInspectionConfiguration(str, Enum):
    NETWORK_FIREWALL_20201112_DESCRIBE_TLS_INSPECTION_CONFIGURATION = "NetworkFirewall_20201112.DescribeTLSInspectionConfiguration"

    __str__ = str.__str__


XAmzTargetDescribeTlsInspectionConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTlsInspectionConfiguration | str,
    open_enum_validator(XAmzTargetDescribeTlsInspectionConfiguration),
]

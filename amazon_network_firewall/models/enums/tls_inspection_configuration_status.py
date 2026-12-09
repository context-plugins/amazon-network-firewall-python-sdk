from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TlsInspectionConfigurationStatus(str, Enum):
    """Detailed information about the current status of a TLSInspectionConfiguration. You can retrieve this for a TLS
    inspection configuration by calling DescribeTLSInspectionConfiguration and providing the TLS inspection
    configuration name and ARN."""

    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    ERROR = "ERROR"
    UPDATING = "UPDATING"

    __str__ = str.__str__


TlsInspectionConfigurationStatusOrStr: TypeAlias = Annotated[
    TlsInspectionConfigurationStatus | str, open_enum_validator(TlsInspectionConfigurationStatus)
]

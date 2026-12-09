from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTlsInspectionConfigurations(str, Enum):
    NETWORK_FIREWALL_20201112_LIST_TLS_INSPECTION_CONFIGURATIONS = "NetworkFirewall_20201112.ListTLSInspectionConfigurations"

    __str__ = str.__str__


XAmzTargetListTlsInspectionConfigurationsOrStr: TypeAlias = Annotated[
    XAmzTargetListTlsInspectionConfigurations | str, open_enum_validator(XAmzTargetListTlsInspectionConfigurations)
]

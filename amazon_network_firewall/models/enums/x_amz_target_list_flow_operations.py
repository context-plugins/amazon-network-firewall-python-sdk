from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListFlowOperations(str, Enum):
    NETWORK_FIREWALL_20201112_LIST_FLOW_OPERATIONS = "NetworkFirewall_20201112.ListFlowOperations"

    __str__ = str.__str__


XAmzTargetListFlowOperationsOrStr: TypeAlias = Annotated[
    XAmzTargetListFlowOperations | str, open_enum_validator(XAmzTargetListFlowOperations)
]

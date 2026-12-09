from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListFlowOperationResults(str, Enum):
    NETWORK_FIREWALL_20201112_LIST_FLOW_OPERATION_RESULTS = "NetworkFirewall_20201112.ListFlowOperationResults"

    __str__ = str.__str__


XAmzTargetListFlowOperationResultsOrStr: TypeAlias = Annotated[
    XAmzTargetListFlowOperationResults | str, open_enum_validator(XAmzTargetListFlowOperationResults)
]

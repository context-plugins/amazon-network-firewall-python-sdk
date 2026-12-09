from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FlowOperationTypeListFlowOperationsRequest(str, Enum):
    """An optional string that defines whether any or all operation types are returned."""

    FLOW_FLUSH = "FLOW_FLUSH"
    FLOW_CAPTURE = "FLOW_CAPTURE"

    __str__ = str.__str__


FlowOperationTypeListFlowOperationsRequestOrStr: TypeAlias = Annotated[
    FlowOperationTypeListFlowOperationsRequest | str, open_enum_validator(FlowOperationTypeListFlowOperationsRequest)
]

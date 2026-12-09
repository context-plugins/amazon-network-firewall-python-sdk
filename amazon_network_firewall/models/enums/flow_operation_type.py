from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FlowOperationType(str, Enum):
    """Defines the type of FlowOperation."""

    FLOW_FLUSH = "FLOW_FLUSH"
    FLOW_CAPTURE = "FLOW_CAPTURE"

    __str__ = str.__str__


FlowOperationTypeOrStr: TypeAlias = Annotated[FlowOperationType | str, open_enum_validator(FlowOperationType)]

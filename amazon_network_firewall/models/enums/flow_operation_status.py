from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FlowOperationStatus(str, Enum):
    """Returns the status of the flow operation. This string is returned in the responses to start, list, and describe
    commands. If the status is COMPLETED_WITH_ERRORS, results may be returned with any number of Flows missing from the
    response. If the status is FAILED, Flows returned will be empty."""

    COMPLETED = "COMPLETED"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"
    COMPLETED_WITH_ERRORS = "COMPLETED_WITH_ERRORS"

    __str__ = str.__str__


FlowOperationStatusOrStr: TypeAlias = Annotated[FlowOperationStatus | str, open_enum_validator(FlowOperationStatus)]

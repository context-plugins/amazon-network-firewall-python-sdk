from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.flow_operation_status import FlowOperationStatusOrStr
from .enums.flow_operation_type import FlowOperationTypeOrStr


class FlowOperationMetadata(SdkBaseModel):
    flow_operation_id: Optional[str] = Field(default=UNSET, alias="FlowOperationId")
    """A unique identifier for the flow operation. This ID is returned in the responses to start and list commands. You
    provide to describe commands."""

    flow_operation_type: Optional[FlowOperationTypeOrStr] = Field(default=UNSET, alias="FlowOperationType")
    """Defines the type of FlowOperation."""

    flow_request_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="FlowRequestTimestamp")
    """A timestamp indicating when the Suricata engine identified flows impacted by an operation."""

    flow_operation_status: Optional[FlowOperationStatusOrStr] = Field(default=UNSET, alias="FlowOperationStatus")
    """Returns the status of the flow operation. This string is returned in the responses to start, list, and describe
    commands. If the status is COMPLETED_WITH_ERRORS, results may be returned with any number of Flows missing from the
    response. If the status is FAILED, Flows returned will be empty."""


class FlowOperationMetadataDict(TypedDict):
    flow_operation_id: NotRequired[str]
    flow_operation_type: NotRequired[FlowOperationTypeOrStr]
    flow_request_timestamp: NotRequired[RFC3339DateTime]
    flow_operation_status: NotRequired[FlowOperationStatusOrStr]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.flow_operation_status import FlowOperationStatusOrStr


class StartFlowCaptureResponse(SdkBaseModel):
    firewall_arn: Optional[str] = Field(default=UNSET, alias="FirewallArn")
    """The Amazon Resource Name (ARN) of the firewall."""

    flow_operation_id: Optional[str] = Field(default=UNSET, alias="FlowOperationId")
    """A unique identifier for the flow operation. This ID is returned in the responses to start and list commands. You
    provide to describe commands."""

    flow_operation_status: Optional[FlowOperationStatusOrStr] = Field(default=UNSET, alias="FlowOperationStatus")
    """Returns the status of the flow operation. This string is returned in the responses to start, list, and describe
    commands. If the status is COMPLETED_WITH_ERRORS, results may be returned with any number of Flows missing from the
    response. If the status is FAILED, Flows returned will be empty."""


class StartFlowCaptureResponseDict(TypedDict):
    firewall_arn: NotRequired[str]
    flow_operation_id: NotRequired[str]
    flow_operation_status: NotRequired[FlowOperationStatusOrStr]

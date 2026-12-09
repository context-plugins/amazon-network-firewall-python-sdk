from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.flow_operation_status import FlowOperationStatusOrStr
from .flow import Flow, FlowDict


class ListFlowOperationResultsResponse(SdkBaseModel):
    firewall_arn: Optional[str] = Field(default=UNSET, alias="FirewallArn")
    """The Amazon Resource Name (ARN) of the firewall."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The name of the Availability Zone where the firewall is located. For example, us-east-2a. Defines the scope a
    flow operation. You can use up to 20 filters to configure a single flow operation."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone where the firewall is located. For example, use2-az1."""

    vpc_endpoint_association_arn: Optional[str] = Field(default=UNSET, alias="VpcEndpointAssociationArn")
    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    flow_operation_id: Optional[str] = Field(default=UNSET, alias="FlowOperationId")
    """A unique identifier for the flow operation. This ID is returned in the responses to start and list commands. You
    provide to describe commands."""

    flow_operation_status: Optional[FlowOperationStatusOrStr] = Field(default=UNSET, alias="FlowOperationStatus")
    """Returns the status of the flow operation. This string is returned in the responses to start, list, and describe
    commands. If the status is COMPLETED_WITH_ERRORS, results may be returned with any number of Flows missing from the
    response. If the status is FAILED, Flows returned will be empty."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """If the asynchronous operation fails, Network Firewall populates this with the reason for the error or failure.
    Options include Flow operation error and Flow timeout."""

    flow_request_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="FlowRequestTimestamp")
    """A timestamp indicating when the Suricata engine identified flows impacted by an operation."""

    flows: Optional[list[Flow]] = Field(default=UNSET, alias="Flows")
    """Any number of arrays, where each array is a single flow identified in the scope of the operation. If multiple
    flows were in the scope of the operation, multiple Flows arrays are returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""


class ListFlowOperationResultsResponseDict(TypedDict):
    firewall_arn: NotRequired[str]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    vpc_endpoint_association_arn: NotRequired[str]
    vpc_endpoint_id: NotRequired[str]
    flow_operation_id: NotRequired[str]
    flow_operation_status: NotRequired[FlowOperationStatusOrStr]
    status_message: NotRequired[str]
    flow_request_timestamp: NotRequired[RFC3339DateTime]
    flows: NotRequired[list[FlowDict]]
    next_token: NotRequired[str]

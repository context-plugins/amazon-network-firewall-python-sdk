from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.flow_operation_type_list_flow_operations_request import FlowOperationTypeListFlowOperationsRequestOrStr


class ListFlowOperationsRequest(SdkBaseModel):
    firewall_arn: str = Field(alias="FirewallArn")
    """The Amazon Resource Name (ARN) of the firewall."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The name of the Availability Zone where the firewall is located. For example, us-east-2a. Defines the scope a
    flow operation. You can use up to 20 filters to configure a single flow operation."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone where the firewall is located. For example, use2-az1. Availability Zone IDs are
    the same in every Amazon Web Services account, so use this parameter when you coordinate resources across accounts.
    Specify either AvailabilityZone or AvailabilityZoneId, not both. If you specify both, the request fails."""

    vpc_endpoint_association_arn: Optional[str] = Field(default=UNSET, alias="VpcEndpointAssociationArn")
    """The Amazon Resource Name (ARN) of a VPC endpoint association."""

    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    """A unique identifier for the primary endpoint associated with a firewall."""

    flow_operation_type: Optional[FlowOperationTypeListFlowOperationsRequestOrStr] = Field(
        default=UNSET, alias="FlowOperationType"
    )
    """An optional string that defines whether any or all operation types are returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of objects that you want Network Firewall to return for this request. If more objects are
    available, in the response, Network Firewall provides a NextToken value that you can use in a subsequent call to get
    the next batch of objects."""


class ListFlowOperationsRequestDict(TypedDict):
    firewall_arn: str
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    vpc_endpoint_association_arn: NotRequired[str]
    vpc_endpoint_id: NotRequired[str]
    flow_operation_type: NotRequired[FlowOperationTypeListFlowOperationsRequestOrStr]
    next_token: NotRequired[str]
    max_results: NotRequired[int]

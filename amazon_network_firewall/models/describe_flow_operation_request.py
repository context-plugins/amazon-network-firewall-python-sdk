from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeFlowOperationRequest(SdkBaseModel):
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

    flow_operation_id: str = Field(alias="FlowOperationId")
    """A unique identifier for the flow operation. This ID is returned in the responses to start and list commands. You
    provide to describe commands."""


class DescribeFlowOperationRequestDict(TypedDict):
    firewall_arn: str
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    vpc_endpoint_association_arn: NotRequired[str]
    vpc_endpoint_id: NotRequired[str]
    flow_operation_id: str

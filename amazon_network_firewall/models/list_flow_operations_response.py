from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_operation_metadata import FlowOperationMetadata, FlowOperationMetadataDict


class ListFlowOperationsResponse(SdkBaseModel):
    flow_operations: Optional[list[FlowOperationMetadata]] = Field(default=UNSET, alias="FlowOperations")
    """Flow operations let you manage the flows tracked in the flow table, also known as the firewall table. A flow is
    network traffic that is monitored by a firewall, either by stateful or stateless rules. For traffic to be considered
    part of a flow, it must share Destination, DestinationPort, Direction, Protocol, Source, and SourcePort."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""


class ListFlowOperationsResponseDict(TypedDict):
    flow_operations: NotRequired[list[FlowOperationMetadataDict]]
    next_token: NotRequired[str]

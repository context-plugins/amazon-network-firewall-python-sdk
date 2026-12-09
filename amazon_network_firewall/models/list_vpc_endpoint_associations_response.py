from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_endpoint_association_metadata import VpcEndpointAssociationMetadata, VpcEndpointAssociationMetadataDict


class ListVpcEndpointAssociationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""

    vpc_endpoint_associations: Optional[list[VpcEndpointAssociationMetadata]] = Field(
        default=UNSET, alias="VpcEndpointAssociations"
    )
    """The VPC endpoint assocation metadata objects for the firewall that you specified. If you didn't specify a
    firewall, this is all VPC endpoint associations that you have defined. Depending on your setting for max results and
    the number of firewalls you have, a single call might not be the full list."""


class ListVpcEndpointAssociationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    vpc_endpoint_associations: NotRequired[list[VpcEndpointAssociationMetadataDict]]

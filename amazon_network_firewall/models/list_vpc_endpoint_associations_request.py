from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListVpcEndpointAssociationsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of objects that you want Network Firewall to return for this request. If more objects are
    available, in the response, Network Firewall provides a NextToken value that you can use in a subsequent call to get
    the next batch of objects."""

    firewall_arn: Optional[str] = Field(default=UNSET, alias="FirewallArn")
    """The Amazon Resource Name (ARN) of the firewall. If you don't specify this, Network Firewall retrieves all VPC
    endpoint associations that you have defined."""


class ListVpcEndpointAssociationsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    firewall_arn: NotRequired[str]

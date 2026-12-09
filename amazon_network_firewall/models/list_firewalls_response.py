from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .firewall_metadata import FirewallMetadata, FirewallMetadataDict


class ListFirewallsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""

    firewalls: Optional[list[FirewallMetadata]] = Field(default=UNSET, alias="Firewalls")
    """The firewall metadata objects for the VPCs that you specified. Depending on your setting for max results and the
    number of firewalls you have, a single call might not be the full list."""


class ListFirewallsResponseDict(TypedDict):
    next_token: NotRequired[str]
    firewalls: NotRequired[list[FirewallMetadataDict]]

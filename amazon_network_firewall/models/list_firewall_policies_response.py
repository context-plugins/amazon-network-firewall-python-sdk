from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .firewall_policy_metadata import FirewallPolicyMetadata, FirewallPolicyMetadataDict


class ListFirewallPoliciesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""

    firewall_policies: Optional[list[FirewallPolicyMetadata]] = Field(default=UNSET, alias="FirewallPolicies")
    """The metadata for the firewall policies. Depending on your setting for max results and the number of firewall
    policies that you have, this might not be the full list."""


class ListFirewallPoliciesResponseDict(TypedDict):
    next_token: NotRequired[str]
    firewall_policies: NotRequired[list[FirewallPolicyMetadataDict]]

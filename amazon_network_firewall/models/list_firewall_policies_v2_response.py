from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .firewall_policy_v2_metadata import FirewallPolicyV2Metadata, FirewallPolicyV2MetadataDict


class ListFirewallPoliciesV2Response(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""

    firewall_policies_v2: list[FirewallPolicyV2Metadata] = Field(alias="FirewallPoliciesV2")
    """The metadata for the Next Generation policies. Depending on your setting for max results and the number of
    firewall policies that you have, this might not be the full list."""


class ListFirewallPoliciesV2ResponseDict(TypedDict):
    next_token: NotRequired[str]
    firewall_policies_v2: list[FirewallPolicyV2MetadataDict]

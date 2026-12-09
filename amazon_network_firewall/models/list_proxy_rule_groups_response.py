from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .proxy_rule_group_metadata import ProxyRuleGroupMetadata, ProxyRuleGroupMetadataDict


class ListProxyRuleGroupsResponse(SdkBaseModel):
    proxy_rule_groups: Optional[list[ProxyRuleGroupMetadata]] = Field(default=UNSET, alias="ProxyRuleGroups")
    """The metadata for the proxy rule groups. Depending on your setting for max results and the number of proxy rule
    groups that you have, this might not be the full list."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""


class ListProxyRuleGroupsResponseDict(TypedDict):
    proxy_rule_groups: NotRequired[list[ProxyRuleGroupMetadataDict]]
    next_token: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule_group_metadata import RuleGroupMetadata, RuleGroupMetadataDict


class ListRuleGroupsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""

    rule_groups: Optional[list[RuleGroupMetadata]] = Field(default=UNSET, alias="RuleGroups")
    """The rule group metadata objects that you've defined. Depending on your setting for max results and the number of
    rule groups, this might not be the full list."""


class ListRuleGroupsResponseDict(TypedDict):
    next_token: NotRequired[str]
    rule_groups: NotRequired[list[RuleGroupMetadataDict]]

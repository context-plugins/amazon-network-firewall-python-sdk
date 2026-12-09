from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.managed_type import ManagedTypeOrStr
from .enums.scope import ScopeOrStr
from .enums.subscription_status import SubscriptionStatusOrStr
from .enums.type_list_rule_groups_request import TypeListRuleGroupsRequestOrStr


class ListRuleGroupsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of objects that you want Network Firewall to return for this request. If more objects are
    available, in the response, Network Firewall provides a NextToken value that you can use in a subsequent call to get
    the next batch of objects."""

    scope: Optional[ScopeOrStr] = Field(default=UNSET, alias="Scope")
    """The scope of the request. The default setting of ACCOUNT or a setting of NULL returns all of the rule groups in
    your account. A setting of MANAGED returns all available managed rule groups."""

    managed_type: Optional[ManagedTypeOrStr] = Field(default=UNSET, alias="ManagedType")
    """Indicates the general category of the Amazon Web Services managed rule group."""

    subscription_status: Optional[SubscriptionStatusOrStr] = Field(default=UNSET, alias="SubscriptionStatus")
    """Filters the results to show only rule groups with the specified subscription status. Use this to find subscribed
    or unsubscribed rule groups."""

    type_: Optional[TypeListRuleGroupsRequestOrStr] = Field(default=UNSET, alias="Type")
    """Indicates whether the rule group is stateless or stateful. If the rule group is stateless, it contains stateless
    rules. If it is stateful, it contains stateful rules."""


class ListRuleGroupsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    scope: NotRequired[ScopeOrStr]
    managed_type: NotRequired[ManagedTypeOrStr]
    subscription_status: NotRequired[SubscriptionStatusOrStr]
    type_: NotRequired[TypeListRuleGroupsRequestOrStr]

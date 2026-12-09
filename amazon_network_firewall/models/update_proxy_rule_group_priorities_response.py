from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .proxy_rule_group_priority_result import ProxyRuleGroupPriorityResult, ProxyRuleGroupPriorityResultDict


class UpdateProxyRuleGroupPrioritiesResponse(SdkBaseModel):
    proxy_rule_groups: Optional[list[ProxyRuleGroupPriorityResult]] = Field(default=UNSET, alias="ProxyRuleGroups")
    """The updated proxy rule group hierarchy that reflects the updates from the request."""

    update_token: Optional[str] = Field(default=UNSET, alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the proxy
    configuration. The token marks the state of the proxy configuration resource at the time of the request. To make
    changes to the proxy configuration, you provide the token in your request. Network Firewall uses the token to ensure
    that the proxy configuration hasn't changed since you last retrieved it. If it has changed, the operation fails with
    an InvalidTokenException. If this happens, retrieve the proxy configuration again to get a current copy of it with a
    current token. Reapply your"""


class UpdateProxyRuleGroupPrioritiesResponseDict(TypedDict):
    proxy_rule_groups: NotRequired[list[ProxyRuleGroupPriorityResultDict]]
    update_token: NotRequired[str]

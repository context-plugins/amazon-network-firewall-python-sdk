from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .proxy_rule_group import ProxyRuleGroup, ProxyRuleGroupDict


class DescribeProxyRuleGroupResponse(SdkBaseModel):
    proxy_rule_group: Optional[ProxyRuleGroup] = Field(default=UNSET, alias="ProxyRuleGroup")
    update_token: Optional[str] = Field(default=UNSET, alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the proxy rule
    group. The token marks the state of the proxy rule group resource at the time of the request. To make changes to the
    proxy rule group, you provide the token in your request. Network Firewall uses the token to ensure that the proxy
    rule group hasn't changed since you last retrieved it. If it has changed, the operation fails with an
    InvalidTokenException. If this happens, retrieve the proxy rule group again to get a current copy of it with a
    current token. Reapply your changes as nee"""


class DescribeProxyRuleGroupResponseDict(TypedDict):
    proxy_rule_group: NotRequired[ProxyRuleGroupDict]
    update_token: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .proxy_rule import ProxyRule, ProxyRuleDict


class DescribeProxyRuleResponse(SdkBaseModel):
    proxy_rule: Optional[ProxyRule] = Field(default=UNSET, alias="ProxyRule")
    update_token: Optional[str] = Field(default=UNSET, alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the proxy
    rule. The token marks the state of the proxy rule resource at the time of the request. To make changes to the proxy
    rule, you provide the token in your request. Network Firewall uses the token to ensure that the proxy rule hasn't
    changed since you last retrieved it. If it has changed, the operation fails with an InvalidTokenException. If this
    happens, retrieve the proxy rule again to get a current copy of it with a current token. Reapply your changes as
    needed, then try the operation ag"""


class DescribeProxyRuleResponseDict(TypedDict):
    proxy_rule: NotRequired[ProxyRuleDict]
    update_token: NotRequired[str]

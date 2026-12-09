from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .proxy_rule import ProxyRule, ProxyRuleDict
from .proxy_rule_condition import ProxyRuleCondition, ProxyRuleConditionDict


class UpdateProxyRuleResponse(SdkBaseModel):
    proxy_rule: Optional[ProxyRule] = Field(default=UNSET, alias="ProxyRule")
    removed_conditions: Optional[list[ProxyRuleCondition]] = Field(default=UNSET, alias="RemovedConditions")
    """Proxy rule conditions removed from the rule."""

    update_token: Optional[str] = Field(default=UNSET, alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the proxy
    rule. The token marks the state of the proxy rule resource at the time of the request. To make changes to the proxy
    rule, you provide the token in your request. Network Firewall uses the token to ensure that the proxy rule hasn't
    changed since you last retrieved it. If it has changed, the operation fails with an InvalidTokenException. If this
    happens, retrieve the proxy rule again to get a current copy of it with a current token. Reapply your changes as
    needed, then try the operation ag"""


class UpdateProxyRuleResponseDict(TypedDict):
    proxy_rule: NotRequired[ProxyRuleDict]
    removed_conditions: NotRequired[list[ProxyRuleConditionDict]]
    update_token: NotRequired[str]

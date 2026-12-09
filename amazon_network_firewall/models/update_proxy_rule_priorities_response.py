from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_group_request_phase import RuleGroupRequestPhaseOrStr
from .proxy_rule_priority import ProxyRulePriority, ProxyRulePriorityDict


class UpdateProxyRulePrioritiesResponse(SdkBaseModel):
    proxy_rule_group_name: Optional[str] = Field(default=UNSET, alias="ProxyRuleGroupName")
    """The descriptive name of the proxy rule group. You can't change the name of a proxy rule group after you create
    it."""

    proxy_rule_group_arn: Optional[str] = Field(default=UNSET, alias="ProxyRuleGroupArn")
    """The Amazon Resource Name (ARN) of a proxy rule group."""

    rule_group_request_phase: Optional[RuleGroupRequestPhaseOrStr] = Field(default=UNSET, alias="RuleGroupRequestPhase")
    """Evaluation points in the traffic flow where rules are applied. There are three phases in a traffic where the rule
    match is applied."""

    rules: Optional[list[ProxyRulePriority]] = Field(default=UNSET, alias="Rules")
    """The updated proxy rule hierarchy that reflects the updates from the request."""

    update_token: Optional[str] = Field(default=UNSET, alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the proxy rule
    group. The token marks the state of the proxy rule group resource at the time of the request. To make changes to the
    proxy rule group, you provide the token in your request. Network Firewall uses the token to ensure that the proxy
    rule group hasn't changed since you last retrieved it. If it has changed, the operation fails with an
    InvalidTokenException. If this happens, retrieve the proxy rule group again to get a current copy of it with a
    current token. Reapply your changes as nee"""


class UpdateProxyRulePrioritiesResponseDict(TypedDict):
    proxy_rule_group_name: NotRequired[str]
    proxy_rule_group_arn: NotRequired[str]
    rule_group_request_phase: NotRequired[RuleGroupRequestPhaseOrStr]
    rules: NotRequired[list[ProxyRulePriorityDict]]
    update_token: NotRequired[str]

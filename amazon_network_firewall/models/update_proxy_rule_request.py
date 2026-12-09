from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_update_proxy_rule_request import ActionUpdateProxyRuleRequestOrStr
from .proxy_rule_condition import ProxyRuleCondition, ProxyRuleConditionDict


class UpdateProxyRuleRequest(SdkBaseModel):
    proxy_rule_group_name: Optional[str] = Field(default=UNSET, alias="ProxyRuleGroupName")
    """The descriptive name of the proxy rule group. You can't change the name of a proxy rule group after you create
    it. You must specify the ARN or the name, and you can specify both."""

    proxy_rule_group_arn: Optional[str] = Field(default=UNSET, alias="ProxyRuleGroupArn")
    """The Amazon Resource Name (ARN) of a proxy rule group. You must specify the ARN or the name, and you can specify
    both."""

    proxy_rule_name: str = Field(alias="ProxyRuleName")
    """The descriptive name of the proxy rule. You can't change the name of a proxy rule after you create it."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the proxy rule."""

    action: Optional[ActionUpdateProxyRuleRequestOrStr] = Field(default=UNSET, alias="Action")
    """Depending on the match action, the proxy either stops the evaluation (if the action is terminal - allow or deny),
    or continues it (if the action is alert) until it matches a rule with a terminal action."""

    add_conditions: Optional[list[ProxyRuleCondition]] = Field(default=UNSET, alias="AddConditions")
    """Proxy rule conditions to add. Match criteria that specify what traffic attributes to examine. Conditions include
    operators (StringEquals, StringLike) and values to match against."""

    remove_conditions: Optional[list[ProxyRuleCondition]] = Field(default=UNSET, alias="RemoveConditions")
    """Proxy rule conditions to remove. Match criteria that specify what traffic attributes to examine. Conditions
    include operators (StringEquals, StringLike) and values to match against."""

    update_token: str = Field(alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the proxy
    rule. The token marks the state of the proxy rule resource at the time of the request. To make changes to the proxy
    rule, you provide the token in your request. Network Firewall uses the token to ensure that the proxy rule hasn't
    changed since you last retrieved it. If it has changed, the operation fails with an InvalidTokenException. If this
    happens, retrieve the proxy rule again to get a current copy of it with a current token. Reapply your changes as
    needed, then try the operation ag"""


class UpdateProxyRuleRequestDict(TypedDict):
    proxy_rule_group_name: NotRequired[str]
    proxy_rule_group_arn: NotRequired[str]
    proxy_rule_name: str
    description: NotRequired[str]
    action: NotRequired[ActionUpdateProxyRuleRequestOrStr]
    add_conditions: NotRequired[list[ProxyRuleConditionDict]]
    remove_conditions: NotRequired[list[ProxyRuleConditionDict]]
    update_token: str

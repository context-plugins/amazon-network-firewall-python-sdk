from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_aws_network_firewall_proxy_rule_api import ActionAwsNetworkFirewallProxyRuleApiOrStr
from .proxy_rule_condition import ProxyRuleCondition, ProxyRuleConditionDict


class CreateProxyRule(SdkBaseModel):
    proxy_rule_name: Optional[str] = Field(default=UNSET, alias="ProxyRuleName")
    """The descriptive name of the proxy rule. You can't change the name of a proxy rule after you create it."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the proxy rule."""

    action: Optional[ActionAwsNetworkFirewallProxyRuleApiOrStr] = Field(default=UNSET, alias="Action")
    """Action to take."""

    conditions: Optional[list[ProxyRuleCondition]] = Field(default=UNSET, alias="Conditions")
    """Match criteria that specify what traffic attributes to examine. Conditions include operators (StringEquals,
    StringLike) and values to match against."""

    insert_position: Optional[int] = Field(default=UNSET, alias="InsertPosition")
    """Where to insert a proxy rule in a proxy rule group."""


class CreateProxyRuleDict(TypedDict):
    proxy_rule_name: NotRequired[str]
    description: NotRequired[str]
    action: NotRequired[ActionAwsNetworkFirewallProxyRuleApiOrStr]
    conditions: NotRequired[list[ProxyRuleConditionDict]]
    insert_position: NotRequired[int]

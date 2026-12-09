from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProxyConfigRuleGroup(SdkBaseModel):
    proxy_rule_group_name: Optional[str] = Field(default=UNSET, alias="ProxyRuleGroupName")
    """The descriptive name of the proxy rule group. You can't change the name of a proxy rule group after you create
    it."""

    proxy_rule_group_arn: Optional[str] = Field(default=UNSET, alias="ProxyRuleGroupArn")
    """The Amazon Resource Name (ARN) of a proxy rule group."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """Proxy rule group type."""

    priority: Optional[int] = Field(default=UNSET, alias="Priority")
    """Priority of the proxy rule group in the proxy configuration."""


class ProxyConfigRuleGroupDict(TypedDict):
    proxy_rule_group_name: NotRequired[str]
    proxy_rule_group_arn: NotRequired[str]
    type_: NotRequired[str]
    priority: NotRequired[int]

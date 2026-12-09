from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteProxyRulesRequest(SdkBaseModel):
    proxy_rule_group_arn: Optional[str] = Field(default=UNSET, alias="ProxyRuleGroupArn")
    """The Amazon Resource Name (ARN) of a proxy rule group. You must specify the ARN or the name, and you can specify
    both."""

    proxy_rule_group_name: Optional[str] = Field(default=UNSET, alias="ProxyRuleGroupName")
    """The descriptive name of the proxy rule group. You can't change the name of a proxy rule group after you create
    it. You must specify the ARN or the name, and you can specify both."""

    rules: list[str] = Field(alias="Rules")
    """The proxy rule(s) to remove from the existing proxy rule group."""


class DeleteProxyRulesRequestDict(TypedDict):
    proxy_rule_group_arn: NotRequired[str]
    proxy_rule_group_name: NotRequired[str]
    rules: list[str]

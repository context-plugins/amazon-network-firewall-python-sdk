from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_proxy_rules_by_request_phase import CreateProxyRulesByRequestPhase, CreateProxyRulesByRequestPhaseDict


class CreateProxyRulesRequest(SdkBaseModel):
    proxy_rule_group_arn: Optional[str] = Field(default=UNSET, alias="ProxyRuleGroupArn")
    """The Amazon Resource Name (ARN) of a proxy rule group. You must specify the ARN or the name, and you can specify
    both."""

    proxy_rule_group_name: Optional[str] = Field(default=UNSET, alias="ProxyRuleGroupName")
    """The descriptive name of the proxy rule group. You can't change the name of a proxy rule group after you create
    it. You must specify the ARN or the name, and you can specify both."""

    rules: CreateProxyRulesByRequestPhase = Field(alias="Rules")


class CreateProxyRulesRequestDict(TypedDict):
    proxy_rule_group_arn: NotRequired[str]
    proxy_rule_group_name: NotRequired[str]
    rules: CreateProxyRulesByRequestPhaseDict

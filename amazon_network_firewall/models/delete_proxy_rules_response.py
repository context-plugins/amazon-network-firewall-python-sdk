from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .proxy_rule_group import ProxyRuleGroup, ProxyRuleGroupDict


class DeleteProxyRulesResponse(SdkBaseModel):
    proxy_rule_group: Optional[ProxyRuleGroup] = Field(default=UNSET, alias="ProxyRuleGroup")


class DeleteProxyRulesResponseDict(TypedDict):
    proxy_rule_group: NotRequired[ProxyRuleGroupDict]

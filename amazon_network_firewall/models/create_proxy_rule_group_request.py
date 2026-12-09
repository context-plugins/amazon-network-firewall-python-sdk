from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .proxy_rules_by_request_phase import ProxyRulesByRequestPhase, ProxyRulesByRequestPhaseDict
from .tag_model import TagModel, TagModelDict


class CreateProxyRuleGroupRequest(SdkBaseModel):
    proxy_rule_group_name: str = Field(alias="ProxyRuleGroupName")
    """The descriptive name of the proxy rule group. You can't change the name of a proxy rule group after you create
    it."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the proxy rule group."""

    rules: Optional[ProxyRulesByRequestPhase] = Field(default=UNSET, alias="Rules")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key:value pairs to associate with the resource."""


class CreateProxyRuleGroupRequestDict(TypedDict):
    proxy_rule_group_name: str
    description: NotRequired[str]
    rules: NotRequired[ProxyRulesByRequestPhaseDict]
    tags: NotRequired[list[TagModelDict]]

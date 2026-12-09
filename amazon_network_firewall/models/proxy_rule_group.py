from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .proxy_rules_by_request_phase import ProxyRulesByRequestPhase, ProxyRulesByRequestPhaseDict
from .tag_model import TagModel, TagModelDict


class ProxyRuleGroup(SdkBaseModel):
    proxy_rule_group_name: Optional[str] = Field(default=UNSET, alias="ProxyRuleGroupName")
    """The descriptive name of the proxy rule group. You can't change the name of a proxy rule group after you create
    it."""

    proxy_rule_group_arn: Optional[str] = Field(default=UNSET, alias="ProxyRuleGroupArn")
    """The Amazon Resource Name (ARN) of a proxy rule group."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """Time the Proxy Rule Group was created."""

    delete_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeleteTime")
    """Time the Proxy Rule Group was deleted."""

    rules: Optional[ProxyRulesByRequestPhase] = Field(default=UNSET, alias="Rules")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the proxy rule group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key:value pairs to associate with the resource."""


class ProxyRuleGroupDict(TypedDict):
    proxy_rule_group_name: NotRequired[str]
    proxy_rule_group_arn: NotRequired[str]
    create_time: NotRequired[RFC3339DateTime]
    delete_time: NotRequired[RFC3339DateTime]
    rules: NotRequired[ProxyRulesByRequestPhaseDict]
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]

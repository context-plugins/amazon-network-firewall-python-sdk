from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .proxy_config_default_rule_phase_actions_request import (
    ProxyConfigDefaultRulePhaseActionsRequest,
    ProxyConfigDefaultRulePhaseActionsRequestDict,
)
from .tag_model import TagModel, TagModelDict


class CreateProxyConfigurationRequest(SdkBaseModel):
    proxy_configuration_name: str = Field(alias="ProxyConfigurationName")
    """The descriptive name of the proxy configuration. You can't change the name of a proxy configuration after you
    create it."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the proxy configuration."""

    rule_group_names: Optional[list[str]] = Field(default=UNSET, alias="RuleGroupNames")
    """The proxy rule group name(s) to attach to the proxy configuration. You must specify the ARNs or the names, and
    you can specify both."""

    rule_group_arns: Optional[list[str]] = Field(default=UNSET, alias="RuleGroupArns")
    """The proxy rule group arn(s) to attach to the proxy configuration. You must specify the ARNs or the names, and you
    can specify both."""

    default_rule_phase_actions: ProxyConfigDefaultRulePhaseActionsRequest = Field(alias="DefaultRulePhaseActions")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key:value pairs to associate with the resource."""


class CreateProxyConfigurationRequestDict(TypedDict):
    proxy_configuration_name: str
    description: NotRequired[str]
    rule_group_names: NotRequired[list[str]]
    rule_group_arns: NotRequired[list[str]]
    default_rule_phase_actions: ProxyConfigDefaultRulePhaseActionsRequestDict
    tags: NotRequired[list[TagModelDict]]

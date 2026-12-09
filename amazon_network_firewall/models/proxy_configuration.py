from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .proxy_config_default_rule_phase_actions_request import (
    ProxyConfigDefaultRulePhaseActionsRequest,
    ProxyConfigDefaultRulePhaseActionsRequestDict,
)
from .proxy_config_rule_group import ProxyConfigRuleGroup, ProxyConfigRuleGroupDict
from .tag_model import TagModel, TagModelDict


class ProxyConfiguration(SdkBaseModel):
    proxy_configuration_name: Optional[str] = Field(default=UNSET, alias="ProxyConfigurationName")
    """The descriptive name of the proxy configuration. You can't change the name of a proxy configuration after you
    create it."""

    proxy_configuration_arn: Optional[str] = Field(default=UNSET, alias="ProxyConfigurationArn")
    """The Amazon Resource Name (ARN) of a proxy configuration."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the proxy configuration."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """Time the Proxy Configuration was created."""

    delete_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeleteTime")
    """Time the Proxy Configuration was deleted."""

    rule_groups: Optional[list[ProxyConfigRuleGroup]] = Field(default=UNSET, alias="RuleGroups")
    """Proxy rule groups within the proxy configuration."""

    default_rule_phase_actions: Optional[ProxyConfigDefaultRulePhaseActionsRequest] = Field(
        default=UNSET, alias="DefaultRulePhaseActions"
    )
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key:value pairs to associate with the resource."""


class ProxyConfigurationDict(TypedDict):
    proxy_configuration_name: NotRequired[str]
    proxy_configuration_arn: NotRequired[str]
    description: NotRequired[str]
    create_time: NotRequired[RFC3339DateTime]
    delete_time: NotRequired[RFC3339DateTime]
    rule_groups: NotRequired[list[ProxyConfigRuleGroupDict]]
    default_rule_phase_actions: NotRequired[ProxyConfigDefaultRulePhaseActionsRequestDict]
    tags: NotRequired[list[TagModelDict]]

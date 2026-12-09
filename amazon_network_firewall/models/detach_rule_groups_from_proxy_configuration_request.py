from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetachRuleGroupsFromProxyConfigurationRequest(SdkBaseModel):
    proxy_configuration_name: Optional[str] = Field(default=UNSET, alias="ProxyConfigurationName")
    """The descriptive name of the proxy configuration. You can't change the name of a proxy configuration after you
    create it. You must specify the ARN or the name, and you can specify both."""

    proxy_configuration_arn: Optional[str] = Field(default=UNSET, alias="ProxyConfigurationArn")
    """The Amazon Resource Name (ARN) of a proxy configuration. You must specify the ARN or the name, and you can
    specify both."""

    rule_group_names: Optional[list[str]] = Field(default=UNSET, alias="RuleGroupNames")
    """The proxy rule group names to detach from the proxy configuration"""

    rule_group_arns: Optional[list[str]] = Field(default=UNSET, alias="RuleGroupArns")
    """The proxy rule group arns to detach from the proxy configuration"""

    update_token: str = Field(alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the proxy
    configuration. The token marks the state of the proxy configuration resource at the time of the request. To make
    changes to the proxy configuration, you provide the token in your request. Network Firewall uses the token to ensure
    that the proxy configuration hasn't changed since you last retrieved it. If it has changed, the operation fails with
    an InvalidTokenException. If this happens, retrieve the proxy configuration again to get a current copy of it with a
    current token. Reapply your"""


class DetachRuleGroupsFromProxyConfigurationRequestDict(TypedDict):
    proxy_configuration_name: NotRequired[str]
    proxy_configuration_arn: NotRequired[str]
    rule_group_names: NotRequired[list[str]]
    rule_group_arns: NotRequired[list[str]]
    update_token: str

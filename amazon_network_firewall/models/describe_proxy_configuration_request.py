from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeProxyConfigurationRequest(SdkBaseModel):
    proxy_configuration_name: Optional[str] = Field(default=UNSET, alias="ProxyConfigurationName")
    """The descriptive name of the proxy configuration. You can't change the name of a proxy configuration after you
    create it. You must specify the ARN or the name, and you can specify both."""

    proxy_configuration_arn: Optional[str] = Field(default=UNSET, alias="ProxyConfigurationArn")
    """The Amazon Resource Name (ARN) of a proxy configuration. You must specify the ARN or the name, and you can
    specify both."""


class DescribeProxyConfigurationRequestDict(TypedDict):
    proxy_configuration_name: NotRequired[str]
    proxy_configuration_arn: NotRequired[str]

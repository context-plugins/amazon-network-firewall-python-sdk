from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .listener_property_request import ListenerPropertyRequest, ListenerPropertyRequestDict
from .tag_model import TagModel, TagModelDict
from .tls_intercept_properties_request import TlsInterceptPropertiesRequest, TlsInterceptPropertiesRequestDict


class CreateProxyRequest(SdkBaseModel):
    proxy_name: str = Field(alias="ProxyName")
    """The descriptive name of the proxy. You can't change the name of a proxy after you create it."""

    nat_gateway_id: str = Field(alias="NatGatewayId")
    """A unique identifier for the NAT gateway to use with proxy resources."""

    proxy_configuration_name: Optional[str] = Field(default=UNSET, alias="ProxyConfigurationName")
    """The descriptive name of the proxy configuration. You can't change the name of a proxy configuration after you
    create it. You must specify the ARN or the name, and you can specify both."""

    proxy_configuration_arn: Optional[str] = Field(default=UNSET, alias="ProxyConfigurationArn")
    """The Amazon Resource Name (ARN) of a proxy configuration. You must specify the ARN or the name, and you can
    specify both."""

    listener_properties: Optional[list[ListenerPropertyRequest]] = Field(default=UNSET, alias="ListenerProperties")
    """Listener properties for HTTP and HTTPS traffic."""

    tls_intercept_properties: TlsInterceptPropertiesRequest = Field(alias="TlsInterceptProperties")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key:value pairs to associate with the resource."""


class CreateProxyRequestDict(TypedDict):
    proxy_name: str
    nat_gateway_id: str
    proxy_configuration_name: NotRequired[str]
    proxy_configuration_arn: NotRequired[str]
    listener_properties: NotRequired[list[ListenerPropertyRequestDict]]
    tls_intercept_properties: TlsInterceptPropertiesRequestDict
    tags: NotRequired[list[TagModelDict]]

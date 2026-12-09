from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.proxy_modify_state import ProxyModifyStateOrStr
from .enums.proxy_state import ProxyStateOrStr
from .listener_property import ListenerProperty, ListenerPropertyDict
from .tag_model import TagModel, TagModelDict
from .tls_intercept_properties import TlsInterceptProperties, TlsInterceptPropertiesDict


class Proxy(SdkBaseModel):
    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """Time the Proxy was created."""

    delete_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeleteTime")
    """Time the Proxy was deleted."""

    update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdateTime")
    """Time the Proxy was updated."""

    failure_code: Optional[str] = Field(default=UNSET, alias="FailureCode")
    """Failure code for cases when the Proxy fails to attach or update."""

    failure_message: Optional[str] = Field(default=UNSET, alias="FailureMessage")
    """Failure message for cases when the Proxy fails to attach or update."""

    proxy_state: Optional[ProxyStateOrStr] = Field(default=UNSET, alias="ProxyState")
    """Current attachment/detachment status of the Proxy."""

    proxy_modify_state: Optional[ProxyModifyStateOrStr] = Field(default=UNSET, alias="ProxyModifyState")
    """Current modification status of the Proxy."""

    nat_gateway_id: Optional[str] = Field(default=UNSET, alias="NatGatewayId")
    """The NAT Gateway for the proxy."""

    proxy_configuration_name: Optional[str] = Field(default=UNSET, alias="ProxyConfigurationName")
    """The descriptive name of the proxy configuration. You can't change the name of a proxy configuration after you
    create it."""

    proxy_configuration_arn: Optional[str] = Field(default=UNSET, alias="ProxyConfigurationArn")
    """The Amazon Resource Name (ARN) of a proxy configuration."""

    proxy_name: Optional[str] = Field(default=UNSET, alias="ProxyName")
    """The descriptive name of the proxy. You can't change the name of a proxy after you create it."""

    proxy_arn: Optional[str] = Field(default=UNSET, alias="ProxyArn")
    """The Amazon Resource Name (ARN) of a proxy."""

    listener_properties: Optional[list[ListenerProperty]] = Field(default=UNSET, alias="ListenerProperties")
    """Listener properties for HTTP and HTTPS traffic."""

    tls_intercept_properties: Optional[TlsInterceptProperties] = Field(default=UNSET, alias="TlsInterceptProperties")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key:value pairs to associate with the resource."""


class ProxyDict(TypedDict):
    create_time: NotRequired[RFC3339DateTime]
    delete_time: NotRequired[RFC3339DateTime]
    update_time: NotRequired[RFC3339DateTime]
    failure_code: NotRequired[str]
    failure_message: NotRequired[str]
    proxy_state: NotRequired[ProxyStateOrStr]
    proxy_modify_state: NotRequired[ProxyModifyStateOrStr]
    nat_gateway_id: NotRequired[str]
    proxy_configuration_name: NotRequired[str]
    proxy_configuration_arn: NotRequired[str]
    proxy_name: NotRequired[str]
    proxy_arn: NotRequired[str]
    listener_properties: NotRequired[list[ListenerPropertyDict]]
    tls_intercept_properties: NotRequired[TlsInterceptPropertiesDict]
    tags: NotRequired[list[TagModelDict]]

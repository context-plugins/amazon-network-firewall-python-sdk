from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .listener_property_request import ListenerPropertyRequest, ListenerPropertyRequestDict
from .tls_intercept_properties_request import TlsInterceptPropertiesRequest, TlsInterceptPropertiesRequestDict


class UpdateProxyRequest(SdkBaseModel):
    nat_gateway_id: str = Field(alias="NatGatewayId")
    """The NAT Gateway the proxy is attached to."""

    proxy_name: Optional[str] = Field(default=UNSET, alias="ProxyName")
    """The descriptive name of the proxy. You can't change the name of a proxy after you create it. You must specify the
    ARN or the name, and you can specify both."""

    proxy_arn: Optional[str] = Field(default=UNSET, alias="ProxyArn")
    """The Amazon Resource Name (ARN) of a proxy. You must specify the ARN or the name, and you can specify both."""

    listener_properties_to_add: Optional[list[ListenerPropertyRequest]] = Field(
        default=UNSET, alias="ListenerPropertiesToAdd"
    )
    """Listener properties for HTTP and HTTPS traffic to add."""

    listener_properties_to_remove: Optional[list[ListenerPropertyRequest]] = Field(
        default=UNSET, alias="ListenerPropertiesToRemove"
    )
    """Listener properties for HTTP and HTTPS traffic to remove."""

    tls_intercept_properties: Optional[TlsInterceptPropertiesRequest] = Field(
        default=UNSET, alias="TlsInterceptProperties"
    )
    update_token: str = Field(alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the proxy. The
    token marks the state of the proxy resource at the time of the request. To make changes to the proxy, you provide
    the token in your request. Network Firewall uses the token to ensure that the proxy hasn't changed since you last
    retrieved it. If it has changed, the operation fails with an InvalidTokenException. If this happens, retrieve the
    proxy again to get a current copy of it with a current token. Reapply your changes as needed, then try the operation
    again using the new token."""


class UpdateProxyRequestDict(TypedDict):
    nat_gateway_id: str
    proxy_name: NotRequired[str]
    proxy_arn: NotRequired[str]
    listener_properties_to_add: NotRequired[list[ListenerPropertyRequestDict]]
    listener_properties_to_remove: NotRequired[list[ListenerPropertyRequestDict]]
    tls_intercept_properties: NotRequired[TlsInterceptPropertiesRequestDict]
    update_token: str

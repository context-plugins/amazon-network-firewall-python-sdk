from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteProxyRequest(SdkBaseModel):
    nat_gateway_id: str = Field(alias="NatGatewayId")
    """The NAT Gateway the proxy is attached to."""

    proxy_name: Optional[str] = Field(default=UNSET, alias="ProxyName")
    """The descriptive name of the proxy. You can't change the name of a proxy after you create it. You must specify the
    ARN or the name, and you can specify both."""

    proxy_arn: Optional[str] = Field(default=UNSET, alias="ProxyArn")
    """The Amazon Resource Name (ARN) of a proxy. You must specify the ARN or the name, and you can specify both."""


class DeleteProxyRequestDict(TypedDict):
    nat_gateway_id: str
    proxy_name: NotRequired[str]
    proxy_arn: NotRequired[str]

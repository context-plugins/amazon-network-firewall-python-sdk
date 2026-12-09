from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteProxyResponse(SdkBaseModel):
    nat_gateway_id: Optional[str] = Field(default=UNSET, alias="NatGatewayId")
    """The NAT Gateway the Proxy was attached to."""

    proxy_name: Optional[str] = Field(default=UNSET, alias="ProxyName")
    """The descriptive name of the proxy. You can't change the name of a proxy after you create it."""

    proxy_arn: Optional[str] = Field(default=UNSET, alias="ProxyArn")
    """The Amazon Resource Name (ARN) of a proxy."""


class DeleteProxyResponseDict(TypedDict):
    nat_gateway_id: NotRequired[str]
    proxy_name: NotRequired[str]
    proxy_arn: NotRequired[str]

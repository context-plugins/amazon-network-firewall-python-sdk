from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .describe_proxy_resource import DescribeProxyResource, DescribeProxyResourceDict


class DescribeProxyResponse(SdkBaseModel):
    proxy: Optional[DescribeProxyResource] = Field(default=UNSET, alias="Proxy")
    update_token: Optional[str] = Field(default=UNSET, alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the proxy. The
    token marks the state of the proxy resource at the time of the request. To make changes to the proxy, you provide
    the token in your request. Network Firewall uses the token to ensure that the proxy hasn't changed since you last
    retrieved it. If it has changed, the operation fails with an InvalidTokenException. If this happens, retrieve the
    proxy again to get a current copy of it with a current token. Reapply your changes as needed, then try the operation
    again using the new token."""


class DescribeProxyResponseDict(TypedDict):
    proxy: NotRequired[DescribeProxyResourceDict]
    update_token: NotRequired[str]

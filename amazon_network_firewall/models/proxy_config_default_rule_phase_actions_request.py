from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.post_response import PostResponseOrStr
from .enums.pre_dns import PreDnsOrStr
from .enums.pre_request import PreRequestOrStr


class ProxyConfigDefaultRulePhaseActionsRequest(SdkBaseModel):
    pre_dns: Optional[PreDnsOrStr] = Field(default=UNSET, alias="PreDNS")
    """Before domain resolution."""

    pre_request: Optional[PreRequestOrStr] = Field(default=UNSET, alias="PreREQUEST")
    """After DNS, before request."""

    post_response: Optional[PostResponseOrStr] = Field(default=UNSET, alias="PostRESPONSE")
    """After receiving response."""


class ProxyConfigDefaultRulePhaseActionsRequestDict(TypedDict):
    pre_dns: NotRequired[PreDnsOrStr]
    pre_request: NotRequired[PreRequestOrStr]
    post_response: NotRequired[PostResponseOrStr]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .proxy_rule import ProxyRule, ProxyRuleDict


class ProxyRulesByRequestPhase(SdkBaseModel):
    pre_dns: Optional[list[ProxyRule]] = Field(default=UNSET, alias="PreDNS")
    """Before domain resolution."""

    pre_request: Optional[list[ProxyRule]] = Field(default=UNSET, alias="PreREQUEST")
    """After DNS, before request."""

    post_response: Optional[list[ProxyRule]] = Field(default=UNSET, alias="PostRESPONSE")
    """After receiving response."""


class ProxyRulesByRequestPhaseDict(TypedDict):
    pre_dns: NotRequired[list[ProxyRuleDict]]
    pre_request: NotRequired[list[ProxyRuleDict]]
    post_response: NotRequired[list[ProxyRuleDict]]

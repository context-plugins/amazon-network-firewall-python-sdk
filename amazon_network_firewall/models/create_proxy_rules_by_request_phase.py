from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_proxy_rule import CreateProxyRule, CreateProxyRuleDict


class CreateProxyRulesByRequestPhase(SdkBaseModel):
    pre_dns: Optional[list[CreateProxyRule]] = Field(default=UNSET, alias="PreDNS")
    """Before domain resolution."""

    pre_request: Optional[list[CreateProxyRule]] = Field(default=UNSET, alias="PreREQUEST")
    """After DNS, before request."""

    post_response: Optional[list[CreateProxyRule]] = Field(default=UNSET, alias="PostRESPONSE")
    """After receiving response."""


class CreateProxyRulesByRequestPhaseDict(TypedDict):
    pre_dns: NotRequired[list[CreateProxyRuleDict]]
    pre_request: NotRequired[list[CreateProxyRuleDict]]
    post_response: NotRequired[list[CreateProxyRuleDict]]

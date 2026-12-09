from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .firewall_policy_v2_response import FirewallPolicyV2Response, FirewallPolicyV2ResponseDict


class DeleteFirewallPolicyV2Response(SdkBaseModel):
    firewall_policy_v2_response: FirewallPolicyV2Response = Field(alias="FirewallPolicyV2Response")


class DeleteFirewallPolicyV2ResponseDict(TypedDict):
    firewall_policy_v2_response: FirewallPolicyV2ResponseDict

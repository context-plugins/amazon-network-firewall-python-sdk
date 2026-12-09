from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .firewall_policy_response import FirewallPolicyResponse, FirewallPolicyResponseDict


class DeleteFirewallPolicyResponse(SdkBaseModel):
    firewall_policy_response: FirewallPolicyResponse = Field(alias="FirewallPolicyResponse")


class DeleteFirewallPolicyResponseDict(TypedDict):
    firewall_policy_response: FirewallPolicyResponseDict

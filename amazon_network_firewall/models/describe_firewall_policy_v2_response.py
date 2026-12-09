from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .firewall_policy_v2 import FirewallPolicyV2, FirewallPolicyV2Dict
from .firewall_policy_v2_response import FirewallPolicyV2Response, FirewallPolicyV2ResponseDict


class DescribeFirewallPolicyV2Response(SdkBaseModel):
    update_token: str = Field(alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the firewall
    policy. The token marks the state of the policy resource at the time of the request. To make changes to the policy,
    you provide the token in your request. Network Firewall uses the token to ensure that the policy hasn't changed
    since you last retrieved it. If it has changed, the operation fails with an InvalidTokenException. If this happens,
    retrieve the firewall policy again to get a current copy of it with current token. Reapply your changes as needed,
    then try the operation again"""

    firewall_policy_v2_response: FirewallPolicyV2Response = Field(alias="FirewallPolicyV2Response")
    firewall_policy_v2: Optional[FirewallPolicyV2] = Field(default=UNSET, alias="FirewallPolicyV2")


class DescribeFirewallPolicyV2ResponseDict(TypedDict):
    update_token: str
    firewall_policy_v2_response: FirewallPolicyV2ResponseDict
    firewall_policy_v2: NotRequired[FirewallPolicyV2Dict]

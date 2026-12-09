from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutResourcePolicyRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the account that you want to share your Network Firewall resources with."""

    policy: str = Field(alias="Policy")
    """The IAM policy statement that lists the accounts that you want to share your Network Firewall resources with and
    the operations that you want the accounts to be able to perform. For a rule group resource, you can specify the
    following operations in the Actions section of the statement: network-firewall:CreateFirewallPolicy
    network-firewall:UpdateFirewallPolicy network-firewall:ListRuleGroups For a firewall policy resource, you can
    specify the following operations in the Actions section of the statement: network-firewall:AssociateFirewallPolicy
    network-firewall:ListFirewallPolicies For a firewa"""


class PutResourcePolicyRequestDict(TypedDict):
    resource_arn: str
    policy: str

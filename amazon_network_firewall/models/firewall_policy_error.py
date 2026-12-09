from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code import CodeOrStr


class FirewallPolicyError(SdkBaseModel):
    code: CodeOrStr = Field(alias="Code")
    """The error code identifies the type of error. Valid values are the following: DNS_FIREWALL_RULE_GROUP_UNAVAILABLE
    – The Amazon Route 53 Resolver DNS Firewall rule group that resolved IP validation references is unavailable, for
    example, because it was deleted or is no longer accessible from your account. Update the rule group ID or remove the
    resolved IP validation configuration. ROUTE53_RESOLVED_IP_VALIDATION_MISSING – An associated stateful rule group
    uses the aws_route_53_resolved_domain keyword, but the policy doesn't have resolved IP validation configured. The
    affected rules are inactive u"""

    message: str = Field(alias="Message")
    """A description of the error and how to resolve it."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource that the error relates to, when applicable. For example, for
    DNS_FIREWALL_RULE_GROUP_UNAVAILABLE this is the Amazon Route 53 Resolver DNS Firewall rule group ID."""


class FirewallPolicyErrorDict(TypedDict):
    code: CodeOrStr
    message: str
    resource_id: NotRequired[str]

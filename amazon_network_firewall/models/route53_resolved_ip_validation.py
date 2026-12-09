from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address import Address, AddressDict
from .enums.action_route53_resolved_ip_validation import ActionRoute53ResolvedIpValidationOrStr
from .enums.dns_expiry_exception_policy import DnsExpiryExceptionPolicyOrStr


class Route53ResolvedIpValidation(SdkBaseModel):
    action: ActionRoute53ResolvedIpValidationOrStr = Field(alias="Action")
    """The action that Network Firewall takes for a connection whose destination IP address fails resolved IP
    validation. A destination IP address fails validation when the Route 53 Resolver didn't return it in a DNS response
    in an associated VPC. Valid values are the following: ALERT – Tags the matching connection in the firewall's flow
    logs without blocking it, when you enable logging. Use this to observe the effect of resolved IP validation before
    you enforce it. DROP – Silently blocks the connection without sending any response to the client. REJECT – Blocks
    the connection and sends a TCP reset ("""

    dns_firewall_rule_group_id: str = Field(alias="DNSFirewallRuleGroupId")
    """The ID of the Route 53 Resolver DNS Firewall rule group that determines which VPCs' DNS resolutions count for
    resolved IP validation. A destination IP address counts as resolved for a domain only when the Route 53 Resolver
    returned it in a DNS response within a VPC that's associated with this rule group. Associate the rule group with the
    VPCs that send traffic to the firewall. The ID must match the pattern ^rslvr-frg-[0-9a-f]+$. It must also exist and
    be accessible from your account. Network Firewall validates this when you create or update the policy. Changing this
    value swaps the managed rul"""

    dns_expiry_exception_policy: DnsExpiryExceptionPolicyOrStr = Field(alias="DNSExpiryExceptionPolicy")
    """The action that Network Firewall takes when the DNS resolution recorded for a destination IP address has expired
    from the resolved IP cache. This applies when Network Firewall still sees traffic to that IP address after the
    expiry. Network Firewall keeps a resolution for longer than the DNS record's time to live (TTL). Valid values are
    the following: CONTINUE – Treats the expired resolution as still valid and doesn't block the connection because of
    expiry. DROP – Silently blocks traffic to the IP address after its resolution has expired, without sending any
    response to the client. REJECT – Blo"""

    bypass_destination_validation_ip_ranges: Optional[list[Address]] = Field(
        default=UNSET, alias="BypassDestinationValidationIPRanges"
    )
    """The destination IP address ranges that are exempt from the policy-level resolved IP check. Network Firewall
    doesn't apply the Action in this configuration to a connection whose destination falls in these ranges, even if the
    Route 53 Resolver didn't return that IP address in an associated VPC. Specify each entry as an IPv4 or IPv6 address
    or CIDR range, up to 100 entries. This exemption applies only to the policy-level check. Stateful rules that use the
    AWS_ROUTE_53_RESOLVED_DOMAIN target type or the aws_route_53_resolved_domain keyword still evaluate connections to
    these destinations and match"""

    source_ip_ranges: Optional[list[Address]] = Field(default=UNSET, alias="SourceIPRanges")
    """The client source IP address ranges whose connections are subject to resolved IP validation. Specify each entry
    as an IPv4 or IPv6 address or CIDR range, up to 100 entries. If you omit this field, resolved IP validation applies
    to the CIDR ranges of the firewall's VPC and of any additional VPCs attached to the firewall. Specifying an empty
    list is not the same as omitting the field: an empty list means that Network Firewall doesn't validate any source
    addresses. This scope applies to the policy-level check only. Stateful rules that use the
    AWS_ROUTE_53_RESOLVED_DOMAIN target type or the aws_ro"""


class Route53ResolvedIpValidationDict(TypedDict):
    action: ActionRoute53ResolvedIpValidationOrStr
    dns_firewall_rule_group_id: str
    dns_expiry_exception_policy: DnsExpiryExceptionPolicyOrStr
    bypass_destination_validation_ip_ranges: NotRequired[list[AddressDict]]
    source_ip_ranges: NotRequired[list[AddressDict]]

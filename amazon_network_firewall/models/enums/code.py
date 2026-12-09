from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Code(str, Enum):
    """The error code identifies the type of error. Valid values are the following: DNS_FIREWALL_RULE_GROUP_UNAVAILABLE
    – The Amazon Route 53 Resolver DNS Firewall rule group that resolved IP validation references is unavailable, for
    example, because it was deleted or is no longer accessible from your account. Update the rule group ID or remove the
    resolved IP validation configuration. ROUTE53_RESOLVED_IP_VALIDATION_MISSING – An associated stateful rule group
    uses the aws_route_53_resolved_domain keyword, but the policy doesn't have resolved IP validation configured. The
    affected rules are inactive u"""

    DNS_FIREWALL_RULE_GROUP_UNAVAILABLE = "DNS_FIREWALL_RULE_GROUP_UNAVAILABLE"
    ROUTE53_RESOLVED_IP_VALIDATION_MISSING = "ROUTE53_RESOLVED_IP_VALIDATION_MISSING"

    __str__ = str.__str__


CodeOrStr: TypeAlias = Annotated[Code | str, open_enum_validator(Code)]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListFirewallPolicies(str, Enum):
    NETWORK_FIREWALL_20201112_LIST_FIREWALL_POLICIES = "NetworkFirewall_20201112.ListFirewallPolicies"

    __str__ = str.__str__


XAmzTargetListFirewallPoliciesOrStr: TypeAlias = Annotated[
    XAmzTargetListFirewallPolicies | str, open_enum_validator(XAmzTargetListFirewallPolicies)
]

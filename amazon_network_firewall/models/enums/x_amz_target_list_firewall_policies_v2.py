from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListFirewallPoliciesV2(str, Enum):
    NETWORK_FIREWALL_20201112_LIST_FIREWALL_POLICIES_V2 = "NetworkFirewall_20201112.ListFirewallPoliciesV2"

    __str__ = str.__str__


XAmzTargetListFirewallPoliciesV2OrStr: TypeAlias = Annotated[
    XAmzTargetListFirewallPoliciesV2 | str, open_enum_validator(XAmzTargetListFirewallPoliciesV2)
]

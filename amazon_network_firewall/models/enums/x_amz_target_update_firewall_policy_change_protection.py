from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateFirewallPolicyChangeProtection(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_POLICY_CHANGE_PROTECTION = "NetworkFirewall_20201112.UpdateFirewallPolicyChangeProtection"

    __str__ = str.__str__


XAmzTargetUpdateFirewallPolicyChangeProtectionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateFirewallPolicyChangeProtection | str,
    open_enum_validator(XAmzTargetUpdateFirewallPolicyChangeProtection),
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateFirewallPolicyV2(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_POLICY_V2 = "NetworkFirewall_20201112.UpdateFirewallPolicyV2"

    __str__ = str.__str__


XAmzTargetUpdateFirewallPolicyV2OrStr: TypeAlias = Annotated[
    XAmzTargetUpdateFirewallPolicyV2 | str, open_enum_validator(XAmzTargetUpdateFirewallPolicyV2)
]

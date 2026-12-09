from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateFirewallPolicy(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_POLICY = "NetworkFirewall_20201112.UpdateFirewallPolicy"

    __str__ = str.__str__


XAmzTargetUpdateFirewallPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateFirewallPolicy | str, open_enum_validator(XAmzTargetUpdateFirewallPolicy)
]

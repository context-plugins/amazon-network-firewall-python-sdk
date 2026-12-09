from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateFirewallDeleteProtection(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_DELETE_PROTECTION = "NetworkFirewall_20201112.UpdateFirewallDeleteProtection"

    __str__ = str.__str__


XAmzTargetUpdateFirewallDeleteProtectionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateFirewallDeleteProtection | str, open_enum_validator(XAmzTargetUpdateFirewallDeleteProtection)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateFirewallDescription(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_DESCRIPTION = "NetworkFirewall_20201112.UpdateFirewallDescription"

    __str__ = str.__str__


XAmzTargetUpdateFirewallDescriptionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateFirewallDescription | str, open_enum_validator(XAmzTargetUpdateFirewallDescription)
]

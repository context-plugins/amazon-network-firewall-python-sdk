from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListFirewalls(str, Enum):
    NETWORK_FIREWALL_20201112_LIST_FIREWALLS = "NetworkFirewall_20201112.ListFirewalls"

    __str__ = str.__str__


XAmzTargetListFirewallsOrStr: TypeAlias = Annotated[
    XAmzTargetListFirewalls | str, open_enum_validator(XAmzTargetListFirewalls)
]

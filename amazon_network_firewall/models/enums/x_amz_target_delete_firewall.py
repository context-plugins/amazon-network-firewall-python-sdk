from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteFirewall(str, Enum):
    NETWORK_FIREWALL_20201112_DELETE_FIREWALL = "NetworkFirewall_20201112.DeleteFirewall"

    __str__ = str.__str__


XAmzTargetDeleteFirewallOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteFirewall | str, open_enum_validator(XAmzTargetDeleteFirewall)
]

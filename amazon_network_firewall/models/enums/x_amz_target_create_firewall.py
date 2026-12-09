from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateFirewall(str, Enum):
    NETWORK_FIREWALL_20201112_CREATE_FIREWALL = "NetworkFirewall_20201112.CreateFirewall"

    __str__ = str.__str__


XAmzTargetCreateFirewallOrStr: TypeAlias = Annotated[
    XAmzTargetCreateFirewall | str, open_enum_validator(XAmzTargetCreateFirewall)
]

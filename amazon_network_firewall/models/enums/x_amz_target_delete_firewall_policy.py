from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteFirewallPolicy(str, Enum):
    NETWORK_FIREWALL_20201112_DELETE_FIREWALL_POLICY = "NetworkFirewall_20201112.DeleteFirewallPolicy"

    __str__ = str.__str__


XAmzTargetDeleteFirewallPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteFirewallPolicy | str, open_enum_validator(XAmzTargetDeleteFirewallPolicy)
]

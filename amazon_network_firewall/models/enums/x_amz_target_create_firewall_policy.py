from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateFirewallPolicy(str, Enum):
    NETWORK_FIREWALL_20201112_CREATE_FIREWALL_POLICY = "NetworkFirewall_20201112.CreateFirewallPolicy"

    __str__ = str.__str__


XAmzTargetCreateFirewallPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetCreateFirewallPolicy | str, open_enum_validator(XAmzTargetCreateFirewallPolicy)
]

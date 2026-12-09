from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteFirewallPolicyV2(str, Enum):
    NETWORK_FIREWALL_20201112_DELETE_FIREWALL_POLICY_V2 = "NetworkFirewall_20201112.DeleteFirewallPolicyV2"

    __str__ = str.__str__


XAmzTargetDeleteFirewallPolicyV2OrStr: TypeAlias = Annotated[
    XAmzTargetDeleteFirewallPolicyV2 | str, open_enum_validator(XAmzTargetDeleteFirewallPolicyV2)
]

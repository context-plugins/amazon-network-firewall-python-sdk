from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateSubnetChangeProtection(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_SUBNET_CHANGE_PROTECTION = "NetworkFirewall_20201112.UpdateSubnetChangeProtection"

    __str__ = str.__str__


XAmzTargetUpdateSubnetChangeProtectionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateSubnetChangeProtection | str, open_enum_validator(XAmzTargetUpdateSubnetChangeProtection)
]

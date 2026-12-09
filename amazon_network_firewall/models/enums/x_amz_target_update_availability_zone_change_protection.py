from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateAvailabilityZoneChangeProtection(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_AVAILABILITY_ZONE_CHANGE_PROTECTION = "NetworkFirewall_20201112.UpdateAvailabilityZoneChangeProtection"

    __str__ = str.__str__


XAmzTargetUpdateAvailabilityZoneChangeProtectionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateAvailabilityZoneChangeProtection | str,
    open_enum_validator(XAmzTargetUpdateAvailabilityZoneChangeProtection),
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateAvailabilityZones(str, Enum):
    NETWORK_FIREWALL_20201112_DISASSOCIATE_AVAILABILITY_ZONES = "NetworkFirewall_20201112.DisassociateAvailabilityZones"

    __str__ = str.__str__


XAmzTargetDisassociateAvailabilityZonesOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateAvailabilityZones | str, open_enum_validator(XAmzTargetDisassociateAvailabilityZones)
]

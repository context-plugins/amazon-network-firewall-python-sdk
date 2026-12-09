from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateSubnets(str, Enum):
    NETWORK_FIREWALL_20201112_DISASSOCIATE_SUBNETS = "NetworkFirewall_20201112.DisassociateSubnets"

    __str__ = str.__str__


XAmzTargetDisassociateSubnetsOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateSubnets | str, open_enum_validator(XAmzTargetDisassociateSubnets)
]

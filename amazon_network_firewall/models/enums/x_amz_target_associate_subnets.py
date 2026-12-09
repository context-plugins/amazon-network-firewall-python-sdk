from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAssociateSubnets(str, Enum):
    NETWORK_FIREWALL_20201112_ASSOCIATE_SUBNETS = "NetworkFirewall_20201112.AssociateSubnets"

    __str__ = str.__str__


XAmzTargetAssociateSubnetsOrStr: TypeAlias = Annotated[
    XAmzTargetAssociateSubnets | str, open_enum_validator(XAmzTargetAssociateSubnets)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateContainerAssociation(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_CONTAINER_ASSOCIATION = "NetworkFirewall_20201112.UpdateContainerAssociation"

    __str__ = str.__str__


XAmzTargetUpdateContainerAssociationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateContainerAssociation | str, open_enum_validator(XAmzTargetUpdateContainerAssociation)
]

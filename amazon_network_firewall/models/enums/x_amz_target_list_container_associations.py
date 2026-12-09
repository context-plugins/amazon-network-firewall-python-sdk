from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListContainerAssociations(str, Enum):
    NETWORK_FIREWALL_20201112_LIST_CONTAINER_ASSOCIATIONS = "NetworkFirewall_20201112.ListContainerAssociations"

    __str__ = str.__str__


XAmzTargetListContainerAssociationsOrStr: TypeAlias = Annotated[
    XAmzTargetListContainerAssociations | str, open_enum_validator(XAmzTargetListContainerAssociations)
]

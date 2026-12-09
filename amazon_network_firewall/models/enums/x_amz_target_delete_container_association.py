from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteContainerAssociation(str, Enum):
    NETWORK_FIREWALL_20201112_DELETE_CONTAINER_ASSOCIATION = "NetworkFirewall_20201112.DeleteContainerAssociation"

    __str__ = str.__str__


XAmzTargetDeleteContainerAssociationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteContainerAssociation | str, open_enum_validator(XAmzTargetDeleteContainerAssociation)
]

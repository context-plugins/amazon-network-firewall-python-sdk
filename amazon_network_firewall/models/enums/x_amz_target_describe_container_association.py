from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeContainerAssociation(str, Enum):
    NETWORK_FIREWALL_20201112_DESCRIBE_CONTAINER_ASSOCIATION = "NetworkFirewall_20201112.DescribeContainerAssociation"

    __str__ = str.__str__


XAmzTargetDescribeContainerAssociationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeContainerAssociation | str, open_enum_validator(XAmzTargetDescribeContainerAssociation)
]

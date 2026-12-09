from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteVpcEndpointAssociation(str, Enum):
    NETWORK_FIREWALL_20201112_DELETE_VPC_ENDPOINT_ASSOCIATION = "NetworkFirewall_20201112.DeleteVpcEndpointAssociation"

    __str__ = str.__str__


XAmzTargetDeleteVpcEndpointAssociationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteVpcEndpointAssociation | str, open_enum_validator(XAmzTargetDeleteVpcEndpointAssociation)
]

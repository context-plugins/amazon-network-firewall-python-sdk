from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListVpcEndpointAssociations(str, Enum):
    NETWORK_FIREWALL_20201112_LIST_VPC_ENDPOINT_ASSOCIATIONS = "NetworkFirewall_20201112.ListVpcEndpointAssociations"

    __str__ = str.__str__


XAmzTargetListVpcEndpointAssociationsOrStr: TypeAlias = Annotated[
    XAmzTargetListVpcEndpointAssociations | str, open_enum_validator(XAmzTargetListVpcEndpointAssociations)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeVpcEndpointAssociation(str, Enum):
    NETWORK_FIREWALL_20201112_DESCRIBE_VPC_ENDPOINT_ASSOCIATION = "NetworkFirewall_20201112.DescribeVpcEndpointAssociation"

    __str__ = str.__str__


XAmzTargetDescribeVpcEndpointAssociationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeVpcEndpointAssociation | str, open_enum_validator(XAmzTargetDescribeVpcEndpointAssociation)
]

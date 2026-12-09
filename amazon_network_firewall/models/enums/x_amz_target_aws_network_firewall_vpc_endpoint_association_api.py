from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApi(str, Enum):
    NETWORK_FIREWALL_20201112_CREATE_VPC_ENDPOINT_ASSOCIATION = "NetworkFirewall_20201112.CreateVpcEndpointAssociation"

    __str__ = str.__str__


XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApi | str,
    open_enum_validator(XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApi),
]

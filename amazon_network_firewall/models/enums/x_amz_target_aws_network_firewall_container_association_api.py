from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsNetworkFirewallContainerAssociationApi(str, Enum):
    NETWORK_FIREWALL_20201112_CREATE_CONTAINER_ASSOCIATION = "NetworkFirewall_20201112.CreateContainerAssociation"

    __str__ = str.__str__


XAmzTargetAwsNetworkFirewallContainerAssociationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsNetworkFirewallContainerAssociationApi | str,
    open_enum_validator(XAmzTargetAwsNetworkFirewallContainerAssociationApi),
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsNetworkFirewallContainerAssociationApi(str, Enum):
    """The type of containers to monitor. You can't change the container type after creation. Valid values: ECS - Amazon
    Elastic Container Service EKS - Amazon Elastic Kubernetes Service"""

    ECS = "ECS"
    EKS = "EKS"

    __str__ = str.__str__


TypeAwsNetworkFirewallContainerAssociationApiOrStr: TypeAlias = Annotated[
    TypeAwsNetworkFirewallContainerAssociationApi | str,
    open_enum_validator(TypeAwsNetworkFirewallContainerAssociationApi),
]

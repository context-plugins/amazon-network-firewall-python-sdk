from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeUpdateContainerAssociationRequest(str, Enum):
    """The container type. This value must match the existing type and can't be changed. Valid values: ECS - Amazon
    Elastic Container Service EKS - Amazon Elastic Kubernetes Service"""

    ECS = "ECS"
    EKS = "EKS"

    __str__ = str.__str__


TypeUpdateContainerAssociationRequestOrStr: TypeAlias = Annotated[
    TypeUpdateContainerAssociationRequest | str, open_enum_validator(TypeUpdateContainerAssociationRequest)
]

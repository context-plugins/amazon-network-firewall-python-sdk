from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVariantHehysz(str, Enum):
    """The container type. Valid values: ECS - Amazon Elastic Container Service EKS - Amazon Elastic Kubernetes
    Service"""

    ECS = "ECS"
    EKS = "EKS"

    __str__ = str.__str__


TypeVariantHehyszOrStr: TypeAlias = Annotated[TypeVariantHehysz | str, open_enum_validator(TypeVariantHehysz)]

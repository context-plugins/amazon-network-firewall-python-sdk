from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteResourcePolicy(str, Enum):
    NETWORK_FIREWALL_20201112_DELETE_RESOURCE_POLICY = "NetworkFirewall_20201112.DeleteResourcePolicy"

    __str__ = str.__str__


XAmzTargetDeleteResourcePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteResourcePolicy | str, open_enum_validator(XAmzTargetDeleteResourcePolicy)
]

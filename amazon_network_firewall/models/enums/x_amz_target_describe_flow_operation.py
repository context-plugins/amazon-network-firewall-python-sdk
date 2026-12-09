from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFlowOperation(str, Enum):
    NETWORK_FIREWALL_20201112_DESCRIBE_FLOW_OPERATION = "NetworkFirewall_20201112.DescribeFlowOperation"

    __str__ = str.__str__


XAmzTargetDescribeFlowOperationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFlowOperation | str, open_enum_validator(XAmzTargetDescribeFlowOperation)
]

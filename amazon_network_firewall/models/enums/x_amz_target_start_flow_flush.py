from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartFlowFlush(str, Enum):
    NETWORK_FIREWALL_20201112_START_FLOW_FLUSH = "NetworkFirewall_20201112.StartFlowFlush"

    __str__ = str.__str__


XAmzTargetStartFlowFlushOrStr: TypeAlias = Annotated[
    XAmzTargetStartFlowFlush | str, open_enum_validator(XAmzTargetStartFlowFlush)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartFlowCapture(str, Enum):
    NETWORK_FIREWALL_20201112_START_FLOW_CAPTURE = "NetworkFirewall_20201112.StartFlowCapture"

    __str__ = str.__str__


XAmzTargetStartFlowCaptureOrStr: TypeAlias = Annotated[
    XAmzTargetStartFlowCapture | str, open_enum_validator(XAmzTargetStartFlowCapture)
]

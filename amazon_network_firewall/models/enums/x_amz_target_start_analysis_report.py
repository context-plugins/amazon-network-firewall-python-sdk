from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartAnalysisReport(str, Enum):
    NETWORK_FIREWALL_20201112_START_ANALYSIS_REPORT = "NetworkFirewall_20201112.StartAnalysisReport"

    __str__ = str.__str__


XAmzTargetStartAnalysisReportOrStr: TypeAlias = Annotated[
    XAmzTargetStartAnalysisReport | str, open_enum_validator(XAmzTargetStartAnalysisReport)
]

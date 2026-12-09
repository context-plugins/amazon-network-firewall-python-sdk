from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAnalysisReportResults(str, Enum):
    NETWORK_FIREWALL_20201112_GET_ANALYSIS_REPORT_RESULTS = "NetworkFirewall_20201112.GetAnalysisReportResults"

    __str__ = str.__str__


XAmzTargetGetAnalysisReportResultsOrStr: TypeAlias = Annotated[
    XAmzTargetGetAnalysisReportResults | str, open_enum_validator(XAmzTargetGetAnalysisReportResults)
]

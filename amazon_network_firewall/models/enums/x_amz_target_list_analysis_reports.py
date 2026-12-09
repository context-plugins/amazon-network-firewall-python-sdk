from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAnalysisReports(str, Enum):
    NETWORK_FIREWALL_20201112_LIST_ANALYSIS_REPORTS = "NetworkFirewall_20201112.ListAnalysisReports"

    __str__ = str.__str__


XAmzTargetListAnalysisReportsOrStr: TypeAlias = Annotated[
    XAmzTargetListAnalysisReports | str, open_enum_validator(XAmzTargetListAnalysisReports)
]

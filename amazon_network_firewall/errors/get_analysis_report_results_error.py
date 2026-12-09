from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAnalysisReportResultsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAnalysisReportResultsError:
    def map(self, status_code: int, content: bytes) -> GetAnalysisReportResultsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_analysis_report_results_error_mapper: Final[
    ErrorMapper[GetAnalysisReportResultsErrorBody]
] = _GetAnalysisReportResultsError()

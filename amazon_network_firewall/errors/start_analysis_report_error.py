from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartAnalysisReportErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartAnalysisReportError:
    def map(self, status_code: int, content: bytes) -> StartAnalysisReportErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_analysis_report_error_mapper: Final[ErrorMapper[StartAnalysisReportErrorBody]] = _StartAnalysisReportError()

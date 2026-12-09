from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.analysis_type import AnalysisTypeOrStr


class AnalysisReport(SdkBaseModel):
    analysis_report_id: Optional[str] = Field(default=UNSET, alias="AnalysisReportId")
    """The unique ID of the query that ran when you requested an analysis report."""

    analysis_type: Optional[AnalysisTypeOrStr] = Field(default=UNSET, alias="AnalysisType")
    """The type of traffic that will be used to generate a report."""

    report_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReportTime")
    """The date and time the analysis report was ran."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the analysis report you specify. Statuses include RUNNING, COMPLETED, or FAILED."""


class AnalysisReportDict(TypedDict):
    analysis_report_id: NotRequired[str]
    analysis_type: NotRequired[AnalysisTypeOrStr]
    report_time: NotRequired[RFC3339DateTime]
    status: NotRequired[str]

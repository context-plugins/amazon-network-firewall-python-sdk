from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartAnalysisReportResponse(SdkBaseModel):
    analysis_report_id: str = Field(alias="AnalysisReportId")
    """The unique ID of the query that ran when you requested an analysis report."""


class StartAnalysisReportResponseDict(TypedDict):
    analysis_report_id: str

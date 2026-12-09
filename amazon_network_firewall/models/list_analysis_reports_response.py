from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_report import AnalysisReport, AnalysisReportDict


class ListAnalysisReportsResponse(SdkBaseModel):
    analysis_reports: Optional[list[AnalysisReport]] = Field(default=UNSET, alias="AnalysisReports")
    """The id and ReportTime associated with a requested analysis report. Does not provide the status of the analysis
    report."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""


class ListAnalysisReportsResponseDict(TypedDict):
    analysis_reports: NotRequired[list[AnalysisReportDict]]
    next_token: NotRequired[str]

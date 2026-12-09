from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .analysis_type_report_result import AnalysisTypeReportResult, AnalysisTypeReportResultDict
from .enums.analysis_type import AnalysisTypeOrStr


class GetAnalysisReportResultsResponse(SdkBaseModel):
    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the analysis report you specify. Statuses include RUNNING, COMPLETED, or FAILED."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The date and time within the last 30 days from which to start retrieving analysis data, in UTC format (for
    example, YYYY-MM-DDTHH:MM:SSZ."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The date and time, up to the current date, from which to stop retrieving analysis data, in UTC format (for
    example, YYYY-MM-DDTHH:MM:SSZ)."""

    report_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReportTime")
    """The date and time the analysis report was ran."""

    analysis_type: Optional[AnalysisTypeOrStr] = Field(default=UNSET, alias="AnalysisType")
    """The type of traffic that will be used to generate a report."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""

    analysis_report_results: Optional[list[AnalysisTypeReportResult]] = Field(
        default=UNSET, alias="AnalysisReportResults"
    )
    """Retrieves the results of a traffic analysis report."""


class GetAnalysisReportResultsResponseDict(TypedDict):
    status: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    report_time: NotRequired[RFC3339DateTime]
    analysis_type: NotRequired[AnalysisTypeOrStr]
    next_token: NotRequired[str]
    analysis_report_results: NotRequired[list[AnalysisTypeReportResultDict]]

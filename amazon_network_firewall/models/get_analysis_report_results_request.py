from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAnalysisReportResultsRequest(SdkBaseModel):
    firewall_name: Optional[str] = Field(default=UNSET, alias="FirewallName")
    """The descriptive name of the firewall. You can't change the name of a firewall after you create it. You must
    specify the ARN or the name, and you can specify both."""

    analysis_report_id: str = Field(alias="AnalysisReportId")
    """The unique ID of the query that ran when you requested an analysis report."""

    firewall_arn: Optional[str] = Field(default=UNSET, alias="FirewallArn")
    """The Amazon Resource Name (ARN) of the firewall. You must specify the ARN or the name, and you can specify
    both."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of objects that you want Network Firewall to return for this request. If more objects are
    available, in the response, Network Firewall provides a NextToken value that you can use in a subsequent call to get
    the next batch of objects."""


class GetAnalysisReportResultsRequestDict(TypedDict):
    firewall_name: NotRequired[str]
    analysis_report_id: str
    firewall_arn: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]

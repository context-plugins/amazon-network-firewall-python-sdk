from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .hits import Hits, HitsDict
from .unique_sources import UniqueSources, UniqueSourcesDict


class AnalysisTypeReportResult(SdkBaseModel):
    protocol: Optional[str] = Field(default=UNSET, alias="Protocol")
    """The type of traffic captured by the analysis report."""

    first_accessed: Optional[RFC3339DateTime] = Field(default=UNSET, alias="FirstAccessed")
    """The date and time any domain was first accessed (within the last 30 day period)."""

    last_accessed: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastAccessed")
    """The date and time any domain was last accessed (within the last 30 day period)."""

    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The most frequently accessed domains."""

    hits: Optional[Hits] = Field(default=UNSET, alias="Hits")
    unique_sources: Optional[UniqueSources] = Field(default=UNSET, alias="UniqueSources")


class AnalysisTypeReportResultDict(TypedDict):
    protocol: NotRequired[str]
    first_accessed: NotRequired[RFC3339DateTime]
    last_accessed: NotRequired[RFC3339DateTime]
    domain: NotRequired[str]
    hits: NotRequired[HitsDict]
    unique_sources: NotRequired[UniqueSourcesDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cidr_summary import CidrSummary, CidrSummaryDict


class CapacityUsageSummary(SdkBaseModel):
    cidrs: Optional[CidrSummary] = Field(default=UNSET, alias="CIDRs")


class CapacityUsageSummaryDict(TypedDict):
    cidrs: NotRequired[CidrSummaryDict]

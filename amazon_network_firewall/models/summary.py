from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule_summary import RuleSummary, RuleSummaryDict


class Summary(SdkBaseModel):
    rule_summaries: Optional[list[RuleSummary]] = Field(default=UNSET, alias="RuleSummaries")
    """An array of RuleSummary objects containing individual rule details that had been configured by the rulegroup's
    SummaryConfiguration."""


class SummaryDict(TypedDict):
    rule_summaries: NotRequired[list[RuleSummaryDict]]

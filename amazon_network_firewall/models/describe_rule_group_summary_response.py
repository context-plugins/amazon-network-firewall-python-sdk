from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .summary import Summary, SummaryDict


class DescribeRuleGroupSummaryResponse(SdkBaseModel):
    rule_group_name: str = Field(alias="RuleGroupName")
    """The descriptive name of the rule group. You can't change the name of a rule group after you create it."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the rule group."""

    summary: Optional[Summary] = Field(default=UNSET, alias="Summary")


class DescribeRuleGroupSummaryResponseDict(TypedDict):
    rule_group_name: str
    description: NotRequired[str]
    summary: NotRequired[SummaryDict]

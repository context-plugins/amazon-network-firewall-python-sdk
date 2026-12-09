from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_option_summary_configuration import RuleOptionSummaryConfigurationOrStr


class SummaryConfiguration(SdkBaseModel):
    rule_options: Optional[list[RuleOptionSummaryConfigurationOrStr]] = Field(default=UNSET, alias="RuleOptions")
    """Specifies the selected rule options returned by DescribeRuleGroupSummary."""


class SummaryConfigurationDict(TypedDict):
    rule_options: NotRequired[list[RuleOptionSummaryConfigurationOrStr]]

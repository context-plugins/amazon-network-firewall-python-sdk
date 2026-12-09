from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ips_rules_source import IpsRulesSource, IpsRulesSourceDict
from .reference_sets import ReferenceSets, ReferenceSetsDict
from .rule_variables import RuleVariables, RuleVariablesDict


class IpsRuleGroup(SdkBaseModel):
    rules_source: IpsRulesSource = Field(alias="RulesSource")
    rule_variables: Optional[RuleVariables] = Field(default=UNSET, alias="RuleVariables")
    reference_sets: Optional[ReferenceSets] = Field(default=UNSET, alias="ReferenceSets")


class IpsRuleGroupDict(TypedDict):
    rules_source: IpsRulesSourceDict
    rule_variables: NotRequired[RuleVariablesDict]
    reference_sets: NotRequired[ReferenceSetsDict]

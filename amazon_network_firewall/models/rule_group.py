from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reference_sets import ReferenceSets, ReferenceSetsDict
from .rule_variables import RuleVariables, RuleVariablesDict
from .rules_source import RulesSource, RulesSourceDict
from .stateful_rule_options import StatefulRuleOptions, StatefulRuleOptionsDict


class RuleGroup(SdkBaseModel):
    rule_variables: Optional[RuleVariables] = Field(default=UNSET, alias="RuleVariables")
    reference_sets: Optional[ReferenceSets] = Field(default=UNSET, alias="ReferenceSets")
    rules_source: RulesSource = Field(alias="RulesSource")
    stateful_rule_options: Optional[StatefulRuleOptions] = Field(default=UNSET, alias="StatefulRuleOptions")


class RuleGroupDict(TypedDict):
    rule_variables: NotRequired[RuleVariablesDict]
    reference_sets: NotRequired[ReferenceSetsDict]
    rules_source: RulesSourceDict
    stateful_rule_options: NotRequired[StatefulRuleOptionsDict]

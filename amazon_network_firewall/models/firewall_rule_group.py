from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .firewall_rules_source import FirewallRulesSource, FirewallRulesSourceDict
from .reference_sets import ReferenceSets, ReferenceSetsDict
from .rule_variables import RuleVariables, RuleVariablesDict


class FirewallRuleGroup(SdkBaseModel):
    rules_source: FirewallRulesSource = Field(alias="RulesSource")
    rule_variables: Optional[RuleVariables] = Field(default=UNSET, alias="RuleVariables")
    reference_sets: Optional[ReferenceSets] = Field(default=UNSET, alias="ReferenceSets")


class FirewallRuleGroupDict(TypedDict):
    rules_source: FirewallRulesSourceDict
    rule_variables: NotRequired[RuleVariablesDict]
    reference_sets: NotRequired[ReferenceSetsDict]

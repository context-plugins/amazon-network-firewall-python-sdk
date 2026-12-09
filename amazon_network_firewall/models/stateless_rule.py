from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rule_definition import RuleDefinition, RuleDefinitionDict


class StatelessRule(SdkBaseModel):
    rule_definition: RuleDefinition = Field(alias="RuleDefinition")
    priority: int = Field(alias="Priority")
    """Indicates the order in which to run this rule relative to all of the rules that are defined for a stateless rule
    group. Network Firewall evaluates the rules in a rule group starting with the lowest priority setting. You must
    ensure that the priority settings are unique for the rule group. Each stateless rule group uses exactly one
    StatelessRulesAndCustomActions object, and each StatelessRulesAndCustomActions contains exactly one StatelessRules
    object. To ensure unique priority settings for your rule groups, set unique priorities for the stateless rules that
    you define inside any single Statele"""


class StatelessRuleDict(TypedDict):
    rule_definition: RuleDefinitionDict
    priority: int

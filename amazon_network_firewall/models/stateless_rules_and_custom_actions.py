from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_action import CustomAction, CustomActionDict
from .stateless_rule import StatelessRule, StatelessRuleDict


class StatelessRulesAndCustomActions(SdkBaseModel):
    stateless_rules: list[StatelessRule] = Field(alias="StatelessRules")
    """Defines the set of stateless rules for use in a stateless rule group."""

    custom_actions: Optional[list[CustomAction]] = Field(default=UNSET, alias="CustomActions")
    """Defines an array of individual custom action definitions that are available for use by the stateless rules in
    this StatelessRulesAndCustomActions specification. You name each custom action that you define, and then you can use
    it by name in your StatelessRule RuleDefinition Actions specification."""


class StatelessRulesAndCustomActionsDict(TypedDict):
    stateless_rules: list[StatelessRuleDict]
    custom_actions: NotRequired[list[CustomActionDict]]

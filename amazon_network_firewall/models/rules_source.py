from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rules_source_list import RulesSourceList, RulesSourceListDict
from .stateful_rule import StatefulRule, StatefulRuleDict
from .stateless_rules_and_custom_actions import StatelessRulesAndCustomActions, StatelessRulesAndCustomActionsDict


class RulesSource(SdkBaseModel):
    rules_string: Optional[str] = Field(default=UNSET, alias="RulesString")
    """Stateful inspection criteria, provided in Suricata compatible rules. Suricata is an open-source threat detection
    framework that includes a standard rule-based language for network traffic inspection. These rules contain the
    inspection criteria and the action to take for traffic that matches the criteria, so this type of rule group doesn't
    have a separate action setting. You can't use the priority keyword if the RuleOrder option in StatefulRuleOptions is
    set to STRICT_ORDER."""

    rules_source_list: Optional[RulesSourceList] = Field(default=UNSET, alias="RulesSourceList")
    stateful_rules: Optional[list[StatefulRule]] = Field(default=UNSET, alias="StatefulRules")
    """An array of individual stateful rules inspection criteria to be used together in a stateful rule group. Use this
    option to specify simple Suricata rules with protocol, source and destination, ports, direction, and rule options.
    For information about the Suricata Rules format, see Rules Format on the Suricata website."""

    stateless_rules_and_custom_actions: Optional[StatelessRulesAndCustomActions] = Field(
        default=UNSET, alias="StatelessRulesAndCustomActions"
    )


class RulesSourceDict(TypedDict):
    rules_string: NotRequired[str]
    rules_source_list: NotRequired[RulesSourceListDict]
    stateful_rules: NotRequired[list[StatefulRuleDict]]
    stateless_rules_and_custom_actions: NotRequired[StatelessRulesAndCustomActionsDict]

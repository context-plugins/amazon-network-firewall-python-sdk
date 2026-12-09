from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_order_stateful_rule_options import RuleOrderStatefulRuleOptionsOrStr


class StatefulRuleOptions(SdkBaseModel):
    rule_order: Optional[RuleOrderStatefulRuleOptionsOrStr] = Field(default=UNSET, alias="RuleOrder")
    """Indicates how to manage the order of the rule evaluation for the rule group. DEFAULT_ACTION_ORDER is the default
    behavior. Stateful rules are provided to the rule engine as Suricata compatible strings, and Suricata evaluates them
    based on certain settings. For more information, see Evaluation order for stateful rules in the Network Firewall
    Developer Guide."""


class StatefulRuleOptionsDict(TypedDict):
    rule_order: NotRequired[RuleOrderStatefulRuleOptionsOrStr]

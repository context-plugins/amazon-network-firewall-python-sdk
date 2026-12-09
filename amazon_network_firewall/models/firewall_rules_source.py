from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .firewall_rule import FirewallRule, FirewallRuleDict
from .rules_source_list import RulesSourceList, RulesSourceListDict


class FirewallRulesSource(SdkBaseModel):
    rules_string: Optional[str] = Field(default=UNSET, alias="RulesString")
    """Firewall engine rules, provided as a single Suricata-compatible rule string in firewall mode. Use this to provide
    rules that you've already written in the Suricata firewall-mode format. For the rule format, see Rule groups for a
    firewall using a Next Generation policy in the Network Firewall Developer Guide."""

    firewall_rules: Optional[list[FirewallRule]] = Field(default=UNSET, alias="FirewallRules")
    """An array of individual firewall engine rules, provided as structured rules rather than as a rule string."""

    rules_source_list: Optional[RulesSourceList] = Field(default=UNSET, alias="RulesSourceList")


class FirewallRulesSourceDict(TypedDict):
    rules_string: NotRequired[str]
    firewall_rules: NotRequired[list[FirewallRuleDict]]
    rules_source_list: NotRequired[RulesSourceListDict]

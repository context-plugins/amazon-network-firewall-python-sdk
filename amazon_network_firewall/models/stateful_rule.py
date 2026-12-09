from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.action_stateful_rule import ActionStatefulRuleOrStr
from .header import Header, HeaderDict
from .rule_option import RuleOption, RuleOptionDict


class StatefulRule(SdkBaseModel):
    action: ActionStatefulRuleOrStr = Field(alias="Action")
    """Defines what Network Firewall should do with the packets in a traffic flow when the flow matches the stateful
    rule criteria. For all actions, Network Firewall performs the specified action and discontinues stateful inspection
    of the traffic flow. The actions for a stateful rule are defined as follows: PASS - Permits the packets to go to the
    intended destination. DROP - Blocks the packets from going to the intended destination and sends an alert log
    message, if alert logging is configured in the Firewall LoggingConfiguration. ALERT - Sends an alert log message, if
    alert logging is configured in"""

    header: Header = Field(alias="Header")
    rule_options: list[RuleOption] = Field(alias="RuleOptions")
    """Additional options for the rule. These are the Suricata RuleOptions settings."""


class StatefulRuleDict(TypedDict):
    action: ActionStatefulRuleOrStr
    header: HeaderDict
    rule_options: list[RuleOptionDict]

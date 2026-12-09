from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_order import RuleOrderOrStr
from .enums.stream_exception_policy import StreamExceptionPolicyOrStr
from .flow_timeouts import FlowTimeouts, FlowTimeoutsDict


class StatefulEngineOptions(SdkBaseModel):
    rule_order: Optional[RuleOrderOrStr] = Field(default=UNSET, alias="RuleOrder")
    """Indicates how to manage the order of stateful rule evaluation for the policy. STRICT_ORDER is the recommended
    option, but DEFAULT_ACTION_ORDER is the default option. With STRICT_ORDER, provide your rules in the order that you
    want them to be evaluated. You can then choose one or more default actions for packets that don't match any rules.
    Choose STRICT_ORDER to have the stateful rules engine determine the evaluation order of your rules. The default
    action for this rule order is PASS, followed by DROP, REJECT, and ALERT actions. Stateful rules are provided to the
    rule engine as Suricata compati"""

    stream_exception_policy: Optional[StreamExceptionPolicyOrStr] = Field(default=UNSET, alias="StreamExceptionPolicy")
    """Configures how Network Firewall processes traffic when a network connection breaks midstream. Network connections
    can break due to disruptions in external networks or within the firewall itself. DROP - Network Firewall fails
    closed and drops all subsequent traffic going to the firewall. This is the default behavior. CONTINUE - Network
    Firewall continues to apply rules to the subsequent traffic without context from traffic before the break. This
    impacts the behavior of rules that depend on this context. For example, if you have a stateful rule to drop http
    traffic, Network Firewall won't match"""

    flow_timeouts: Optional[FlowTimeouts] = Field(default=UNSET, alias="FlowTimeouts")


class StatefulEngineOptionsDict(TypedDict):
    rule_order: NotRequired[RuleOrderOrStr]
    stream_exception_policy: NotRequired[StreamExceptionPolicyOrStr]
    flow_timeouts: NotRequired[FlowTimeoutsDict]

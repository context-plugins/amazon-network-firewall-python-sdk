from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleOrderStatefulRuleOptions(str, Enum):
    """Indicates how to manage the order of the rule evaluation for the rule group. DEFAULT_ACTION_ORDER is the default
    behavior. Stateful rules are provided to the rule engine as Suricata compatible strings, and Suricata evaluates them
    based on certain settings. For more information, see Evaluation order for stateful rules in the Network Firewall
    Developer Guide."""

    DEFAULT_ACTION_ORDER = "DEFAULT_ACTION_ORDER"
    STRICT_ORDER = "STRICT_ORDER"

    __str__ = str.__str__


RuleOrderStatefulRuleOptionsOrStr: TypeAlias = Annotated[
    RuleOrderStatefulRuleOptions | str, open_enum_validator(RuleOrderStatefulRuleOptions)
]

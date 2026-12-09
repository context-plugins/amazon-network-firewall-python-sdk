from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionStatefulRule(str, Enum):
    """Defines what Network Firewall should do with the packets in a traffic flow when the flow matches the stateful
    rule criteria. For all actions, Network Firewall performs the specified action and discontinues stateful inspection
    of the traffic flow. The actions for a stateful rule are defined as follows: PASS - Permits the packets to go to the
    intended destination. DROP - Blocks the packets from going to the intended destination and sends an alert log
    message, if alert logging is configured in the Firewall LoggingConfiguration. ALERT - Sends an alert log message, if
    alert logging is configured in"""

    PASS = "PASS"
    DROP = "DROP"
    ALERT = "ALERT"
    REJECT = "REJECT"

    __str__ = str.__str__


ActionStatefulRuleOrStr: TypeAlias = Annotated[ActionStatefulRule | str, open_enum_validator(ActionStatefulRule)]

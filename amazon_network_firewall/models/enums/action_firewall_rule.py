from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionFirewallRule(str, Enum):
    """The action that the firewall engine takes on traffic that matches the rule. The firewall engine supports the
    following actions: ACCEPT - Allow the traffic. DROP - Block the traffic and discontinue inspection. REJECT - Block
    the traffic and send a TCP reset packet back to the client. REJECT_DST - Block the traffic and send a TCP reset
    packet to the destination. REJECT_BOTH - Block the traffic and send a TCP reset packet to both the client and the
    destination. You combine the action with an action scope, for example accept:flow. To send accepted traffic straight
    to its destination and skip the I"""

    ACCEPT = "ACCEPT"
    DROP = "DROP"
    REJECT = "REJECT"
    REJECT_DST = "REJECT_DST"
    REJECT_BOTH = "REJECT_BOTH"

    __str__ = str.__str__


ActionFirewallRuleOrStr: TypeAlias = Annotated[ActionFirewallRule | str, open_enum_validator(ActionFirewallRule)]

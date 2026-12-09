from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FirewallDefaultAction(str, Enum):
    """The action that the firewall engine takes on traffic that doesn't match any firewall engine rule at a hook. The
    firewall engine is drop by default. You can set the default action to one of the following: DROP - Block the
    traffic. ACCEPT - Allow the traffic. REJECT - Block the traffic and send a TCP reset packet back to the client.
    ALERT - Allow the traffic and generate an alert log for the traffic that reaches the default action at every hook.
    This is distinct from setting the policy mode to MONITOR. For more information, see Next Generation policies in the
    Network Firewall Developer Guide."""

    DROP = "DROP"
    ACCEPT = "ACCEPT"
    REJECT = "REJECT"
    ALERT = "ALERT"

    __str__ = str.__str__


FirewallDefaultActionOrStr: TypeAlias = Annotated[
    FirewallDefaultAction | str, open_enum_validator(FirewallDefaultAction)
]

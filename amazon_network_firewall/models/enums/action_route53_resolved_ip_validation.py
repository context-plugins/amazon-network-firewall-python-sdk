from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionRoute53ResolvedIpValidation(str, Enum):
    """The action that Network Firewall takes for a connection whose destination IP address fails resolved IP
    validation. A destination IP address fails validation when the Route 53 Resolver didn't return it in a DNS response
    in an associated VPC. Valid values are the following: ALERT – Tags the matching connection in the firewall's flow
    logs without blocking it, when you enable logging. Use this to observe the effect of resolved IP validation before
    you enforce it. DROP – Silently blocks the connection without sending any response to the client. REJECT – Blocks
    the connection and sends a TCP reset ("""

    REJECT = "REJECT"
    DROP = "DROP"
    ALERT = "ALERT"

    __str__ = str.__str__


ActionRoute53ResolvedIpValidationOrStr: TypeAlias = Annotated[
    ActionRoute53ResolvedIpValidation | str, open_enum_validator(ActionRoute53ResolvedIpValidation)
]

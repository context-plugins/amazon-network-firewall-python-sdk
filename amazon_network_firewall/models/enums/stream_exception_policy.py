from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StreamExceptionPolicy(str, Enum):
    """Configures how Network Firewall processes traffic when a network connection breaks midstream. Network connections
    can break due to disruptions in external networks or within the firewall itself. DROP - Network Firewall fails
    closed and drops all subsequent traffic going to the firewall. This is the default behavior. CONTINUE - Network
    Firewall continues to apply rules to the subsequent traffic without context from traffic before the break. This
    impacts the behavior of rules that depend on this context. For example, if you have a stateful rule to drop http
    traffic, Network Firewall won't match"""

    DROP = "DROP"
    CONTINUE = "CONTINUE"
    REJECT = "REJECT"

    __str__ = str.__str__


StreamExceptionPolicyOrStr: TypeAlias = Annotated[
    StreamExceptionPolicy | str, open_enum_validator(StreamExceptionPolicy)
]

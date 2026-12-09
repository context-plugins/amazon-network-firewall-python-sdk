from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DnsExpiryExceptionPolicy(str, Enum):
    """The action that Network Firewall takes when the DNS resolution recorded for a destination IP address has expired
    from the resolved IP cache. This applies when Network Firewall still sees traffic to that IP address after the
    expiry. Network Firewall keeps a resolution for longer than the DNS record's time to live (TTL). Valid values are
    the following: CONTINUE – Treats the expired resolution as still valid and doesn't block the connection because of
    expiry. DROP – Silently blocks traffic to the IP address after its resolution has expired, without sending any
    response to the client. REJECT – Blo"""

    REJECT = "REJECT"
    DROP = "DROP"
    CONTINUE = "CONTINUE"

    __str__ = str.__str__


DnsExpiryExceptionPolicyOrStr: TypeAlias = Annotated[
    DnsExpiryExceptionPolicy | str, open_enum_validator(DnsExpiryExceptionPolicy)
]

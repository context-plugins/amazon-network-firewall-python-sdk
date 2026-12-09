from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RevokedStatusAction(str, Enum):
    """Configures how Network Firewall processes traffic when it determines that the certificate presented by the server
    in the SSL/TLS connection has a revoked status. PASS - Allow the connection to continue, and pass subsequent packets
    to the stateful engine for inspection. DROP - Network Firewall closes the connection and drops subsequent packets
    for that connection. REJECT - Network Firewall sends a TCP reject packet back to your client. The service closes the
    connection and drops subsequent packets for that connection. REJECT is available only for TCP traffic."""

    PASS = "PASS"
    DROP = "DROP"
    REJECT = "REJECT"

    __str__ = str.__str__


RevokedStatusActionOrStr: TypeAlias = Annotated[RevokedStatusAction | str, open_enum_validator(RevokedStatusAction)]

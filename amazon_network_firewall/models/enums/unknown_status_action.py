from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnknownStatusAction(str, Enum):
    """Configures how Network Firewall processes traffic when it determines that the certificate presented by the server
    in the SSL/TLS connection has an unknown status, or a status that cannot be determined for any other reason,
    including when the service is unable to connect to the OCSP and CRL endpoints for the certificate. PASS - Allow the
    connection to continue, and pass subsequent packets to the stateful engine for inspection. DROP - Network Firewall
    closes the connection and drops subsequent packets for that connection. REJECT - Network Firewall sends a TCP reject
    packet back to your client. T"""

    PASS = "PASS"
    DROP = "DROP"
    REJECT = "REJECT"

    __str__ = str.__str__


UnknownStatusActionOrStr: TypeAlias = Annotated[UnknownStatusAction | str, open_enum_validator(UnknownStatusAction)]

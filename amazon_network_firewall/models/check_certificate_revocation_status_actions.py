from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.revoked_status_action import RevokedStatusActionOrStr
from .enums.unknown_status_action import UnknownStatusActionOrStr


class CheckCertificateRevocationStatusActions(SdkBaseModel):
    revoked_status_action: Optional[RevokedStatusActionOrStr] = Field(default=UNSET, alias="RevokedStatusAction")
    """Configures how Network Firewall processes traffic when it determines that the certificate presented by the server
    in the SSL/TLS connection has a revoked status. PASS - Allow the connection to continue, and pass subsequent packets
    to the stateful engine for inspection. DROP - Network Firewall closes the connection and drops subsequent packets
    for that connection. REJECT - Network Firewall sends a TCP reject packet back to your client. The service closes the
    connection and drops subsequent packets for that connection. REJECT is available only for TCP traffic."""

    unknown_status_action: Optional[UnknownStatusActionOrStr] = Field(default=UNSET, alias="UnknownStatusAction")
    """Configures how Network Firewall processes traffic when it determines that the certificate presented by the server
    in the SSL/TLS connection has an unknown status, or a status that cannot be determined for any other reason,
    including when the service is unable to connect to the OCSP and CRL endpoints for the certificate. PASS - Allow the
    connection to continue, and pass subsequent packets to the stateful engine for inspection. DROP - Network Firewall
    closes the connection and drops subsequent packets for that connection. REJECT - Network Firewall sends a TCP reject
    packet back to your client. T"""


class CheckCertificateRevocationStatusActionsDict(TypedDict):
    revoked_status_action: NotRequired[RevokedStatusActionOrStr]
    unknown_status_action: NotRequired[UnknownStatusActionOrStr]

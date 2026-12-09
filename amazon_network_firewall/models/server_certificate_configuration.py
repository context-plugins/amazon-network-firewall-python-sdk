from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .check_certificate_revocation_status_actions import (
    CheckCertificateRevocationStatusActions,
    CheckCertificateRevocationStatusActionsDict,
)
from .server_certificate import ServerCertificate, ServerCertificateDict
from .server_certificate_scope import ServerCertificateScope, ServerCertificateScopeDict


class ServerCertificateConfiguration(SdkBaseModel):
    server_certificates: Optional[list[ServerCertificate]] = Field(default=UNSET, alias="ServerCertificates")
    """The list of server certificates to use for inbound SSL/TLS inspection."""

    scopes: Optional[list[ServerCertificateScope]] = Field(default=UNSET, alias="Scopes")
    """A list of scopes."""

    certificate_authority_arn: Optional[str] = Field(default=UNSET, alias="CertificateAuthorityArn")
    """The Amazon Resource Name (ARN) of the imported certificate authority (CA) certificate within Certificate Manager
    (ACM) to use for outbound SSL/TLS inspection. The following limitations apply: You can use CA certificates that you
    imported into ACM, but you can't generate CA certificates with ACM. You can't use certificates issued by Private
    Certificate Authority. For more information about configuring certificates for outbound inspection, see Using
    SSL/TLS certificates with TLS inspection configurations in the Network Firewall Developer Guide. For information
    about working with certificates in"""

    check_certificate_revocation_status: Optional[CheckCertificateRevocationStatusActions] = Field(
        default=UNSET, alias="CheckCertificateRevocationStatus"
    )


class ServerCertificateConfigurationDict(TypedDict):
    server_certificates: NotRequired[list[ServerCertificateDict]]
    scopes: NotRequired[list[ServerCertificateScopeDict]]
    certificate_authority_arn: NotRequired[str]
    check_certificate_revocation_status: NotRequired[CheckCertificateRevocationStatusActionsDict]

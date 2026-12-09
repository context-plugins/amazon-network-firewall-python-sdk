from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .server_certificate_configuration import ServerCertificateConfiguration, ServerCertificateConfigurationDict


class TlsInspectionConfiguration(SdkBaseModel):
    server_certificate_configurations: Optional[list[ServerCertificateConfiguration]] = Field(
        default=UNSET, alias="ServerCertificateConfigurations"
    )
    """Lists the server certificate configurations that are associated with the TLS configuration."""


class TlsInspectionConfigurationDict(TypedDict):
    server_certificate_configurations: NotRequired[list[ServerCertificateConfigurationDict]]

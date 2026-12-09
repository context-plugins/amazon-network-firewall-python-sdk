from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .enums.tls_inspection_configuration_status import TlsInspectionConfigurationStatusOrStr
from .tag_model import TagModel, TagModelDict
from .tls_certificate_data import TlsCertificateData, TlsCertificateDataDict


class TlsInspectionConfigurationResponse(SdkBaseModel):
    tls_inspection_configuration_arn: str = Field(alias="TLSInspectionConfigurationArn")
    """The Amazon Resource Name (ARN) of the TLS inspection configuration."""

    tls_inspection_configuration_name: str = Field(alias="TLSInspectionConfigurationName")
    """The descriptive name of the TLS inspection configuration. You can't change the name of a TLS inspection
    configuration after you create it."""

    tls_inspection_configuration_id: str = Field(alias="TLSInspectionConfigurationId")
    """A unique identifier for the TLS inspection configuration. This ID is returned in the responses to create and list
    commands. You provide it to operations such as update and delete."""

    tls_inspection_configuration_status: Optional[TlsInspectionConfigurationStatusOrStr] = Field(
        default=UNSET, alias="TLSInspectionConfigurationStatus"
    )
    """Detailed information about the current status of a TLSInspectionConfiguration. You can retrieve this for a TLS
    inspection configuration by calling DescribeTLSInspectionConfiguration and providing the TLS inspection
    configuration name and ARN."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the TLS inspection configuration."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key:value pairs to associate with the resource."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The last time that the TLS inspection configuration was changed."""

    number_of_associations: Optional[int] = Field(default=UNSET, alias="NumberOfAssociations")
    """The number of firewall policies that use this TLS inspection configuration."""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="EncryptionConfiguration")
    certificates: Optional[list[TlsCertificateData]] = Field(default=UNSET, alias="Certificates")
    """A list of the certificates associated with the TLS inspection configuration."""

    certificate_authority: Optional[TlsCertificateData] = Field(default=UNSET, alias="CertificateAuthority")


class TlsInspectionConfigurationResponseDict(TypedDict):
    tls_inspection_configuration_arn: str
    tls_inspection_configuration_name: str
    tls_inspection_configuration_id: str
    tls_inspection_configuration_status: NotRequired[TlsInspectionConfigurationStatusOrStr]
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    last_modified_time: NotRequired[RFC3339DateTime]
    number_of_associations: NotRequired[int]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    certificates: NotRequired[list[TlsCertificateDataDict]]
    certificate_authority: NotRequired[TlsCertificateDataDict]

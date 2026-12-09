from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .tag_model import TagModel, TagModelDict
from .tls_inspection_configuration import TlsInspectionConfiguration, TlsInspectionConfigurationDict


class CreateTlsInspectionConfigurationRequest(SdkBaseModel):
    tls_inspection_configuration_name: str = Field(alias="TLSInspectionConfigurationName")
    """The descriptive name of the TLS inspection configuration. You can't change the name of a TLS inspection
    configuration after you create it."""

    tls_inspection_configuration: TlsInspectionConfiguration = Field(alias="TLSInspectionConfiguration")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the TLS inspection configuration."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key:value pairs to associate with the resource."""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="EncryptionConfiguration")


class CreateTlsInspectionConfigurationRequestDict(TypedDict):
    tls_inspection_configuration_name: str
    tls_inspection_configuration: TlsInspectionConfigurationDict
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]

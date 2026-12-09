from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .tls_inspection_configuration import TlsInspectionConfiguration, TlsInspectionConfigurationDict


class UpdateTlsInspectionConfigurationRequest(SdkBaseModel):
    tls_inspection_configuration_arn: Optional[str] = Field(default=UNSET, alias="TLSInspectionConfigurationArn")
    """The Amazon Resource Name (ARN) of the TLS inspection configuration."""

    tls_inspection_configuration_name: Optional[str] = Field(default=UNSET, alias="TLSInspectionConfigurationName")
    """The descriptive name of the TLS inspection configuration. You can't change the name of a TLS inspection
    configuration after you create it."""

    tls_inspection_configuration: TlsInspectionConfiguration = Field(alias="TLSInspectionConfiguration")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the TLS inspection configuration."""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="EncryptionConfiguration")
    update_token: str = Field(alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the TLS
    inspection configuration. The token marks the state of the TLS inspection configuration resource at the time of the
    request. To make changes to the TLS inspection configuration, you provide the token in your request. Network
    Firewall uses the token to ensure that the TLS inspection configuration hasn't changed since you last retrieved it.
    If it has changed, the operation fails with an InvalidTokenException. If this happens, retrieve the TLS inspection
    configuration again to get a current"""


class UpdateTlsInspectionConfigurationRequestDict(TypedDict):
    tls_inspection_configuration_arn: NotRequired[str]
    tls_inspection_configuration_name: NotRequired[str]
    tls_inspection_configuration: TlsInspectionConfigurationDict
    description: NotRequired[str]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    update_token: str

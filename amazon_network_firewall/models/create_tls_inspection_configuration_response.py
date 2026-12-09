from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tls_inspection_configuration_response import (
    TlsInspectionConfigurationResponse,
    TlsInspectionConfigurationResponseDict,
)


class CreateTlsInspectionConfigurationResponse(SdkBaseModel):
    update_token: str = Field(alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the TLS
    inspection configuration. The token marks the state of the TLS inspection configuration resource at the time of the
    request. To make changes to the TLS inspection configuration, you provide the token in your request. Network
    Firewall uses the token to ensure that the TLS inspection configuration hasn't changed since you last retrieved it.
    If it has changed, the operation fails with an InvalidTokenException. If this happens, retrieve the TLS inspection
    configuration again to get a current"""

    tls_inspection_configuration_response: TlsInspectionConfigurationResponse = Field(
        alias="TLSInspectionConfigurationResponse"
    )


class CreateTlsInspectionConfigurationResponseDict(TypedDict):
    update_token: str
    tls_inspection_configuration_response: TlsInspectionConfigurationResponseDict

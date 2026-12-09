from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tls_inspection_configuration_response import (
    TlsInspectionConfigurationResponse,
    TlsInspectionConfigurationResponseDict,
)


class DeleteTlsInspectionConfigurationResponse(SdkBaseModel):
    tls_inspection_configuration_response: TlsInspectionConfigurationResponse = Field(
        alias="TLSInspectionConfigurationResponse"
    )


class DeleteTlsInspectionConfigurationResponseDict(TypedDict):
    tls_inspection_configuration_response: TlsInspectionConfigurationResponseDict

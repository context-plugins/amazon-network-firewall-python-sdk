from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeTlsInspectionConfigurationRequest(SdkBaseModel):
    tls_inspection_configuration_arn: Optional[str] = Field(default=UNSET, alias="TLSInspectionConfigurationArn")
    """The Amazon Resource Name (ARN) of the TLS inspection configuration. You must specify the ARN or the name, and you
    can specify both."""

    tls_inspection_configuration_name: Optional[str] = Field(default=UNSET, alias="TLSInspectionConfigurationName")
    """The descriptive name of the TLS inspection configuration. You can't change the name of a TLS inspection
    configuration after you create it. You must specify the ARN or the name, and you can specify both."""


class DescribeTlsInspectionConfigurationRequestDict(TypedDict):
    tls_inspection_configuration_arn: NotRequired[str]
    tls_inspection_configuration_name: NotRequired[str]

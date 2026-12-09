from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TlsCertificateData(SdkBaseModel):
    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The Amazon Resource Name (ARN) of the certificate."""

    certificate_serial: Optional[str] = Field(default=UNSET, alias="CertificateSerial")
    """The serial number of the certificate."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the certificate."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """Contains details about the certificate status, including information about certificate errors."""


class TlsCertificateDataDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_serial: NotRequired[str]
    status: NotRequired[str]
    status_message: NotRequired[str]

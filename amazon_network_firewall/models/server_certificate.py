from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServerCertificate(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the Certificate Manager SSL/TLS server certificate that's used for inbound
    SSL/TLS inspection."""


class ServerCertificateDict(TypedDict):
    resource_arn: NotRequired[str]

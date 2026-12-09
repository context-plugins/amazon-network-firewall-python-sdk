from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TlsInspectionConfigurationMetadata(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The descriptive name of the TLS inspection configuration. You can't change the name of a TLS inspection
    configuration after you create it."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the TLS inspection configuration."""


class TlsInspectionConfigurationMetadataDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]

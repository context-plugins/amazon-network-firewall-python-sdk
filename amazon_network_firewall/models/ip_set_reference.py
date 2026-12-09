from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpSetReference(SdkBaseModel):
    reference_arn: Optional[str] = Field(default=UNSET, alias="ReferenceArn")
    """The Amazon Resource Name (ARN) of the resource that you are referencing in your rule group."""


class IpSetReferenceDict(TypedDict):
    reference_arn: NotRequired[str]

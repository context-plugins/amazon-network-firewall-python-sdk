from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContainerAssociationSummary(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the container association."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The descriptive name of the container association."""


class ContainerAssociationSummaryDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]

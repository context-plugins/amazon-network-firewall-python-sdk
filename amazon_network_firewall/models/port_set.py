from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PortSet(SdkBaseModel):
    definition: Optional[list[str]] = Field(default=UNSET, alias="Definition")
    """The set of port ranges."""


class PortSetDict(TypedDict):
    definition: NotRequired[list[str]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Hits(SdkBaseModel):
    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of attempts made to access a domain."""


class HitsDict(TypedDict):
    count: NotRequired[int]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UniqueSources(SdkBaseModel):
    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of unique source IP addresses that connected to a domain."""


class UniqueSourcesDict(TypedDict):
    count: NotRequired[int]

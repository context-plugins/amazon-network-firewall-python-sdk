from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Dimension(SdkBaseModel):
    value: str = Field(alias="Value")
    """The value to use in the custom metric dimension."""


class DimensionDict(TypedDict):
    value: str

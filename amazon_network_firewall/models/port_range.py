from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PortRange(SdkBaseModel):
    from_port: int = Field(alias="FromPort")
    """The lower limit of the port range. This must be less than or equal to the ToPort specification."""

    to_port: int = Field(alias="ToPort")
    """The upper limit of the port range. This must be greater than or equal to the FromPort specification."""


class PortRangeDict(TypedDict):
    from_port: int
    to_port: int

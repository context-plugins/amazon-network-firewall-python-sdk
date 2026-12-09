from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .dimension import Dimension, DimensionDict


class PublishMetricAction(SdkBaseModel):
    dimensions: list[Dimension] = Field(alias="Dimensions")


class PublishMetricActionDict(TypedDict):
    dimensions: list[DimensionDict]

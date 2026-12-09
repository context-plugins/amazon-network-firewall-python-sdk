from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the resource."""

    tags: list[TagModel] = Field(alias="Tags")


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    """The part of the key:value pair that defines a tag. You can use a tag key to describe a category of information,
    such as "customer." Tag keys are case-sensitive."""

    value: str = Field(alias="Value")
    """The part of the key:value pair that defines a tag. You can use a tag value to describe a specific value within a
    category, such as "companyA" or "companyB." Tag values are case-sensitive."""


class TagModelDict(TypedDict):
    key: str
    value: str

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProxyRuleGroupMetadata(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The descriptive name of the proxy rule group. You can't change the name of a proxy rule group after you create
    it."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of a proxy rule group."""


class ProxyRuleGroupMetadataDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]

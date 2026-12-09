from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RuleGroupMetadata(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The descriptive name of the rule group. You can't change the name of a rule group after you create it."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the rule group."""

    vendor_name: Optional[str] = Field(default=UNSET, alias="VendorName")
    """The name of the Amazon Web Services Marketplace seller that provides this rule group."""


class RuleGroupMetadataDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    vendor_name: NotRequired[str]

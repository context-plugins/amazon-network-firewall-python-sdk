from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SourceMetadata(SdkBaseModel):
    source_arn: Optional[str] = Field(default=UNSET, alias="SourceArn")
    """The Amazon Resource Name (ARN) of the rule group that your own rule group is copied from."""

    source_update_token: Optional[str] = Field(default=UNSET, alias="SourceUpdateToken")
    """The update token of the Amazon Web Services managed rule group that your own rule group is copied from. To
    determine the update token for the managed rule group, call DescribeRuleGroup."""


class SourceMetadataDict(TypedDict):
    source_arn: NotRequired[str]
    source_update_token: NotRequired[str]

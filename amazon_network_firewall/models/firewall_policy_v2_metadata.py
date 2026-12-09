from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FirewallPolicyV2Metadata(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The descriptive name of the Next Generation policy. You can't change the name of a firewall policy after you
    create it."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the Next Generation policy."""


class FirewallPolicyV2MetadataDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]

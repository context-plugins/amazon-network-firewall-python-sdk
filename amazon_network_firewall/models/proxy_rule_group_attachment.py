from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProxyRuleGroupAttachment(SdkBaseModel):
    proxy_rule_group_name: Optional[str] = Field(default=UNSET, alias="ProxyRuleGroupName")
    """The descriptive name of the proxy rule group. You can't change the name of a proxy rule group after you create
    it."""

    insert_position: Optional[int] = Field(default=UNSET, alias="InsertPosition")
    """Where to insert a proxy rule group in a proxy configuration."""


class ProxyRuleGroupAttachmentDict(TypedDict):
    proxy_rule_group_name: NotRequired[str]
    insert_position: NotRequired[int]

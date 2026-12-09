from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProxyRuleGroupPriorityResult(SdkBaseModel):
    proxy_rule_group_name: Optional[str] = Field(default=UNSET, alias="ProxyRuleGroupName")
    """The descriptive name of the proxy rule group. You can't change the name of a proxy rule group after you create
    it."""

    priority: Optional[int] = Field(default=UNSET, alias="Priority")
    """Priority of the proxy rule group in the proxy configuration."""


class ProxyRuleGroupPriorityResultDict(TypedDict):
    proxy_rule_group_name: NotRequired[str]
    priority: NotRequired[int]

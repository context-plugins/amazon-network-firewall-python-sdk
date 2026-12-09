from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProxyRulePriority(SdkBaseModel):
    proxy_rule_name: Optional[str] = Field(default=UNSET, alias="ProxyRuleName")
    """The descriptive name of the proxy rule. You can't change the name of a proxy rule after you create it."""

    new_position: Optional[int] = Field(default=UNSET, alias="NewPosition")
    """Where to move a proxy rule in a proxy rule group."""


class ProxyRulePriorityDict(TypedDict):
    proxy_rule_name: NotRequired[str]
    new_position: NotRequired[int]

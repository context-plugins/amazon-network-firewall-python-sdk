from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RuleMetadata(SdkBaseModel):
    rule_enabled: Optional[bool] = Field(default=UNSET, alias="RuleEnabled")
    """Specifies whether the rule is active. The default is TRUE. When you set this to FALSE, Network Firewall keeps the
    rule in the rule group but doesn't evaluate it against traffic and doesn't count it toward the rule group's consumed
    capacity."""

    rule_description: Optional[str] = Field(default=UNSET, alias="RuleDescription")
    """A description of the rule, up to 512 characters. The description can span multiple lines. A description line
    can't itself look like a firewall rule; to disable a rule, set RuleEnabled to FALSE instead."""


class RuleMetadataDict(TypedDict):
    rule_enabled: NotRequired[bool]
    rule_description: NotRequired[str]

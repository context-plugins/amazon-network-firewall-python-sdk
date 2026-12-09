from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpsRulesSource(SdkBaseModel):
    rules_string: Optional[str] = Field(default=UNSET, alias="RulesString")
    """IPS engine rules, provided as a single Suricata-compatible rule string. For the rule format, see Rules Format on
    the Suricata website."""


class IpsRulesSourceDict(TypedDict):
    rules_string: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RuleOption(SdkBaseModel):
    keyword: str = Field(alias="Keyword")
    """The keyword for the Suricata compatible rule option. You must include a sid (signature ID), and can optionally
    include other keywords. For information about Suricata compatible keywords, see Rule options in the Suricata
    documentation."""

    settings: Optional[list[str]] = Field(default=UNSET, alias="Settings")
    """The settings of the Suricata compatible rule option. Rule options have zero or more setting values, and the
    number of possible and required settings depends on the Keyword. For more information about the settings for
    specific options, see Rule options."""


class RuleOptionDict(TypedDict):
    keyword: str
    settings: NotRequired[list[str]]

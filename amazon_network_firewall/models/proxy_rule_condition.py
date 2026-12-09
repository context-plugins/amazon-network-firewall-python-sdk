from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProxyRuleCondition(SdkBaseModel):
    condition_operator: Optional[str] = Field(default=UNSET, alias="ConditionOperator")
    """Defines how to perform a match."""

    condition_key: Optional[str] = Field(default=UNSET, alias="ConditionKey")
    """Defines what is to be matched."""

    condition_values: Optional[list[str]] = Field(default=UNSET, alias="ConditionValues")
    """Specifes the exact value that needs to be matched against."""


class ProxyRuleConditionDict(TypedDict):
    condition_operator: NotRequired[str]
    condition_key: NotRequired[str]
    condition_values: NotRequired[list[str]]

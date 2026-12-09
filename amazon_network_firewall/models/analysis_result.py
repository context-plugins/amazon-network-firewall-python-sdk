from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.identified_type import IdentifiedTypeOrStr


class AnalysisResult(SdkBaseModel):
    identified_rule_ids: Optional[list[str]] = Field(default=UNSET, alias="IdentifiedRuleIds")
    """The priority number of the stateless rules identified in the analysis."""

    identified_type: Optional[IdentifiedTypeOrStr] = Field(default=UNSET, alias="IdentifiedType")
    """The types of rule configurations that Network Firewall analyzes your rule groups for. Network Firewall analyzes
    stateless rule groups for the following types of rule configurations: STATELESS_RULE_FORWARDING_ASYMMETRICALLY
    Cause: One or more stateless rules with the action pass or forward are forwarding traffic asymmetrically.
    Specifically, the rule's set of source IP addresses or their associated port numbers, don't match the set of
    destination IP addresses or their associated port numbers. To mitigate: Make sure that there's an existing return
    path. For example, if the rule allows traffic fr"""

    analysis_detail: Optional[str] = Field(default=UNSET, alias="AnalysisDetail")
    """Provides analysis details for the identified rule."""


class AnalysisResultDict(TypedDict):
    identified_rule_ids: NotRequired[list[str]]
    identified_type: NotRequired[IdentifiedTypeOrStr]
    analysis_detail: NotRequired[str]

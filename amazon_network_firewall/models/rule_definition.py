from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .match_attributes import MatchAttributes, MatchAttributesDict


class RuleDefinition(SdkBaseModel):
    match_attributes: MatchAttributes = Field(alias="MatchAttributes")
    actions: list[str] = Field(alias="Actions")
    """The actions to take on a packet that matches one of the stateless rule definition's match attributes. You must
    specify a standard action and you can add custom actions. Network Firewall only forwards a packet for stateful rule
    inspection if you specify aws:forward_to_sfe for a rule that the packet matches, or if the packet doesn't match any
    stateless rule and you specify aws:forward_to_sfe for the StatelessDefaultActions setting for the FirewallPolicy.
    For every rule, you must specify exactly one of the following standard actions. aws:pass - Discontinues all
    inspection of the packet and permit"""


class RuleDefinitionDict(TypedDict):
    match_attributes: MatchAttributesDict
    actions: list[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rule_group_response import RuleGroupResponse, RuleGroupResponseDict


class DeleteRuleGroupResponse(SdkBaseModel):
    rule_group_response: RuleGroupResponse = Field(alias="RuleGroupResponse")


class DeleteRuleGroupResponseDict(TypedDict):
    rule_group_response: RuleGroupResponseDict

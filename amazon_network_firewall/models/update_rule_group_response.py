from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rule_group_response import RuleGroupResponse, RuleGroupResponseDict


class UpdateRuleGroupResponse(SdkBaseModel):
    update_token: str = Field(alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the rule
    group. The token marks the state of the rule group resource at the time of the request. To make changes to the rule
    group, you provide the token in your request. Network Firewall uses the token to ensure that the rule group hasn't
    changed since you last retrieved it. If it has changed, the operation fails with an InvalidTokenException. If this
    happens, retrieve the rule group again to get a current copy of it with a current token. Reapply your changes as
    needed, then try the operation ag"""

    rule_group_response: RuleGroupResponse = Field(alias="RuleGroupResponse")


class UpdateRuleGroupResponseDict(TypedDict):
    update_token: str
    rule_group_response: RuleGroupResponseDict

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteResourcePolicyRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the rule group or firewall policy whose resource policy you want to delete."""


class DeleteResourcePolicyRequestDict(TypedDict):
    resource_arn: str

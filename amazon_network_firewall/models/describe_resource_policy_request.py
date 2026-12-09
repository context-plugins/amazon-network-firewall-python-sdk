from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeResourcePolicyRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the rule group or firewall policy whose resource policy you want to
    retrieve."""


class DescribeResourcePolicyRequestDict(TypedDict):
    resource_arn: str

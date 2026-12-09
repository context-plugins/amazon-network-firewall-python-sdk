from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeResourcePolicyResponse(SdkBaseModel):
    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """The IAM policy for the resource."""


class DescribeResourcePolicyResponseDict(TypedDict):
    policy: NotRequired[str]

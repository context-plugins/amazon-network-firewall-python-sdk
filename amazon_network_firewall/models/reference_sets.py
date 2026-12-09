from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_set_reference import IpSetReference, IpSetReferenceDict


class ReferenceSets(SdkBaseModel):
    ip_set_references: Optional[dict[str, IpSetReference]] = Field(default=UNSET, alias="IPSetReferences")
    """The list of IP set references."""


class ReferenceSetsDict(TypedDict):
    ip_set_references: NotRequired[dict[str, IpSetReferenceDict]]

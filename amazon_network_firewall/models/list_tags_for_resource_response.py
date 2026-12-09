from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ListTagsForResourceResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags that are associated with the resource."""


class ListTagsForResourceResponseDict(TypedDict):
    next_token: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]

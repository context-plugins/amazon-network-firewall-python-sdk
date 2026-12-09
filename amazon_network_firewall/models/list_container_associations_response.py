from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_association_summary import ContainerAssociationSummary, ContainerAssociationSummaryDict


class ListContainerAssociationsResponse(SdkBaseModel):
    container_associations: Optional[list[ContainerAssociationSummary]] = Field(
        default=UNSET, alias="ContainerAssociations"
    )
    """The container association metadata objects for the account and Region."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""


class ListContainerAssociationsResponseDict(TypedDict):
    container_associations: NotRequired[list[ContainerAssociationSummaryDict]]
    next_token: NotRequired[str]

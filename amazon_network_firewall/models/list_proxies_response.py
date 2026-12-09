from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .proxy_metadata import ProxyMetadata, ProxyMetadataDict


class ListProxiesResponse(SdkBaseModel):
    proxies: Optional[list[ProxyMetadata]] = Field(default=UNSET, alias="Proxies")
    """The metadata for the proxies. Depending on your setting for max results and the number of proxies that you have,
    this might not be the full list."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""


class ListProxiesResponseDict(TypedDict):
    proxies: NotRequired[list[ProxyMetadataDict]]
    next_token: NotRequired[str]

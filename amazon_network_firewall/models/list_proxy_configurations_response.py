from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .proxy_configuration_metadata import ProxyConfigurationMetadata, ProxyConfigurationMetadataDict


class ListProxyConfigurationsResponse(SdkBaseModel):
    proxy_configurations: Optional[list[ProxyConfigurationMetadata]] = Field(default=UNSET, alias="ProxyConfigurations")
    """The metadata for the proxy configurations. Depending on your setting for max results and the number of proxy
    configurations that you have, this might not be the full list."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""


class ListProxyConfigurationsResponseDict(TypedDict):
    proxy_configurations: NotRequired[list[ProxyConfigurationMetadataDict]]
    next_token: NotRequired[str]

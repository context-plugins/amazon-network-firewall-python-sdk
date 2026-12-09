from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tls_inspection_configuration_metadata import (
    TlsInspectionConfigurationMetadata,
    TlsInspectionConfigurationMetadataDict,
)


class ListTlsInspectionConfigurationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Network Firewall returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""

    tls_inspection_configurations: Optional[list[TlsInspectionConfigurationMetadata]] = Field(
        default=UNSET, alias="TLSInspectionConfigurations"
    )
    """The TLS inspection configuration metadata objects that you've defined. Depending on your setting for max results
    and the number of TLS inspection configurations, this might not be the full list."""


class ListTlsInspectionConfigurationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    tls_inspection_configurations: NotRequired[list[TlsInspectionConfigurationMetadataDict]]

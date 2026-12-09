from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address import Address, AddressDict


class FlowFilter(SdkBaseModel):
    source_address: Optional[Address] = Field(default=UNSET, alias="SourceAddress")
    destination_address: Optional[Address] = Field(default=UNSET, alias="DestinationAddress")
    source_port: Optional[str] = Field(default=UNSET, alias="SourcePort")
    """The source port to inspect for. You can specify an individual port, for example 1994 and you can specify a port
    range, for example 1990:1994. To match with any port, specify ANY."""

    destination_port: Optional[str] = Field(default=UNSET, alias="DestinationPort")
    """The destination port to inspect for. You can specify an individual port, for example 1994 and you can specify a
    port range, for example 1990:1994. To match with any port, specify ANY."""

    protocols: Optional[list[str]] = Field(default=UNSET, alias="Protocols")
    """The protocols to inspect for, specified using the assigned internet protocol number (IANA) for each protocol. If
    not specified, this matches with any protocol."""


class FlowFilterDict(TypedDict):
    source_address: NotRequired[AddressDict]
    destination_address: NotRequired[AddressDict]
    source_port: NotRequired[str]
    destination_port: NotRequired[str]
    protocols: NotRequired[list[str]]

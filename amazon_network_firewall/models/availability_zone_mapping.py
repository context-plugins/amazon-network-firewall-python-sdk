from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AvailabilityZoneMapping(SdkBaseModel):
    availability_zone: str = Field(alias="AvailabilityZone")
    """The ID of the Availability Zone where the firewall endpoint is located. For example, us-east-2a. The Availability
    Zone must be in the same Region as the transit gateway."""


class AvailabilityZoneMappingDict(TypedDict):
    availability_zone: str

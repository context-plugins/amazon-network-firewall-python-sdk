from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_filter import FlowFilter, FlowFilterDict


class FlowOperation(SdkBaseModel):
    minimum_flow_age_in_seconds: Optional[int] = Field(default=UNSET, alias="MinimumFlowAgeInSeconds")
    """The reqested FlowOperation ignores flows with an age (in seconds) lower than MinimumFlowAgeInSeconds. You provide
    this for start commands."""

    flow_filters: Optional[list[FlowFilter]] = Field(default=UNSET, alias="FlowFilters")
    """Defines the scope a flow operation. You can use up to 20 filters to configure a single flow operation."""


class FlowOperationDict(TypedDict):
    minimum_flow_age_in_seconds: NotRequired[int]
    flow_filters: NotRequired[list[FlowFilterDict]]

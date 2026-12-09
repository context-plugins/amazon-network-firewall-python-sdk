from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .publish_metric_action import PublishMetricAction, PublishMetricActionDict


class ActionDefinition(SdkBaseModel):
    publish_metric_action: Optional[PublishMetricAction] = Field(default=UNSET, alias="PublishMetricAction")


class ActionDefinitionDict(TypedDict):
    publish_metric_action: NotRequired[PublishMetricActionDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .log_destination_config import LogDestinationConfig, LogDestinationConfigDict


class LoggingConfiguration(SdkBaseModel):
    log_destination_configs: list[LogDestinationConfig] = Field(alias="LogDestinationConfigs")
    """Defines the logging destinations for the logs for a firewall. Network Firewall generates logs for stateful rule
    groups."""


class LoggingConfigurationDict(TypedDict):
    log_destination_configs: list[LogDestinationConfigDict]

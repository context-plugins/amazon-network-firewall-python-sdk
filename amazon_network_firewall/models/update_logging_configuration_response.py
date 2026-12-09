from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .logging_configuration import LoggingConfiguration, LoggingConfigurationDict


class UpdateLoggingConfigurationResponse(SdkBaseModel):
    firewall_arn: Optional[str] = Field(default=UNSET, alias="FirewallArn")
    """The Amazon Resource Name (ARN) of the firewall."""

    firewall_name: Optional[str] = Field(default=UNSET, alias="FirewallName")
    """The descriptive name of the firewall. You can't change the name of a firewall after you create it."""

    logging_configuration: Optional[LoggingConfiguration] = Field(default=UNSET, alias="LoggingConfiguration")
    enable_monitoring_dashboard: Optional[bool] = Field(default=UNSET, alias="EnableMonitoringDashboard")
    """A boolean that reflects whether or not the firewall monitoring dashboard is enabled on a firewall. Returns TRUE
    when the firewall monitoring dashboard is enabled on the firewall. Returns FALSE when the firewall monitoring
    dashboard is not enabled on the firewall."""


class UpdateLoggingConfigurationResponseDict(TypedDict):
    firewall_arn: NotRequired[str]
    firewall_name: NotRequired[str]
    logging_configuration: NotRequired[LoggingConfigurationDict]
    enable_monitoring_dashboard: NotRequired[bool]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .logging_configuration import LoggingConfiguration, LoggingConfigurationDict


class UpdateLoggingConfigurationRequest(SdkBaseModel):
    firewall_arn: Optional[str] = Field(default=UNSET, alias="FirewallArn")
    """The Amazon Resource Name (ARN) of the firewall. You must specify the ARN or the name, and you can specify
    both."""

    firewall_name: Optional[str] = Field(default=UNSET, alias="FirewallName")
    """The descriptive name of the firewall. You can't change the name of a firewall after you create it. You must
    specify the ARN or the name, and you can specify both."""

    logging_configuration: Optional[LoggingConfiguration] = Field(default=UNSET, alias="LoggingConfiguration")
    enable_monitoring_dashboard: Optional[bool] = Field(default=UNSET, alias="EnableMonitoringDashboard")
    """A boolean that lets you enable or disable the detailed firewall monitoring dashboard on the firewall. The
    monitoring dashboard provides comprehensive visibility into your firewall's flow logs and alert logs. After you
    enable detailed monitoring, you can access these dashboards directly from the Monitoring page of the Network
    Firewall console. Specify TRUE to enable the the detailed monitoring dashboard on the firewall. Specify FALSE to
    disable the the detailed monitoring dashboard on the firewall."""


class UpdateLoggingConfigurationRequestDict(TypedDict):
    firewall_arn: NotRequired[str]
    firewall_name: NotRequired[str]
    logging_configuration: NotRequired[LoggingConfigurationDict]
    enable_monitoring_dashboard: NotRequired[bool]

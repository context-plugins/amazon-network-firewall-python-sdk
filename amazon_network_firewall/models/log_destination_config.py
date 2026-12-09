from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.log_destination_type import LogDestinationTypeOrStr
from .enums.log_type import LogTypeOrStr


class LogDestinationConfig(SdkBaseModel):
    log_type: LogTypeOrStr = Field(alias="LogType")
    """The type of log to record. You can record the following types of logs from your Network Firewall stateful engine.
    ALERT - Logs for traffic that matches your stateful rules and that have an action that sends an alert. A stateful
    rule sends alerts for the rule actions DROP, ALERT, and REJECT. For more information, see StatefulRule. FLOW -
    Standard network traffic flow logs. The stateful rules engine records flow logs for all network traffic that it
    receives. Each flow log record captures the network flow for a specific standard stateless rule group. TLS - Logs
    for events that are related to TLS"""

    log_destination_type: LogDestinationTypeOrStr = Field(alias="LogDestinationType")
    """The type of storage destination to send these logs to. You can send logs to an Amazon S3 bucket, a CloudWatch log
    group, or a Firehose delivery stream."""

    log_destination: dict[str, str] = Field(alias="LogDestination")
    """The named location for the logs, provided in a key:value mapping that is specific to the chosen destination type.
    For an Amazon S3 bucket, provide the name of the bucket, with key bucketName, and optionally provide a prefix, with
    key prefix. The following example specifies an Amazon S3 bucket named DOC-EXAMPLE-BUCKET and the prefix alerts:
    "LogDestination": { "bucketName": "DOC-EXAMPLE-BUCKET", "prefix": "alerts" } For a CloudWatch log group, provide the
    name of the CloudWatch log group, with key logGroup. The following example specifies a log group named
    alert-log-group: "LogDestination": { "
    """


class LogDestinationConfigDict(TypedDict):
    log_type: LogTypeOrStr
    log_destination_type: LogDestinationTypeOrStr
    log_destination: dict[str, str]

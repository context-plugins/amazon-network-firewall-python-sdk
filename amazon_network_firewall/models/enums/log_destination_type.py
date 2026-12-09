from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogDestinationType(str, Enum):
    """The type of storage destination to send these logs to. You can send logs to an Amazon S3 bucket, a CloudWatch log
    group, or a Firehose delivery stream."""

    S3 = "S3"
    CLOUD_WATCH_LOGS = "CloudWatchLogs"
    KINESIS_DATA_FIREHOSE = "KinesisDataFirehose"

    __str__ = str.__str__


LogDestinationTypeOrStr: TypeAlias = Annotated[LogDestinationType | str, open_enum_validator(LogDestinationType)]

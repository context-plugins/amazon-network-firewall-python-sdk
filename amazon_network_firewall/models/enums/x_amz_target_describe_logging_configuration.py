from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLoggingConfiguration(str, Enum):
    NETWORK_FIREWALL_20201112_DESCRIBE_LOGGING_CONFIGURATION = "NetworkFirewall_20201112.DescribeLoggingConfiguration"

    __str__ = str.__str__


XAmzTargetDescribeLoggingConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLoggingConfiguration | str, open_enum_validator(XAmzTargetDescribeLoggingConfiguration)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleOptionSummaryConfiguration(str, Enum):
    SID = "SID"
    MSG = "MSG"
    METADATA = "METADATA"

    __str__ = str.__str__


RuleOptionSummaryConfigurationOrStr: TypeAlias = Annotated[
    RuleOptionSummaryConfiguration | str, open_enum_validator(RuleOptionSummaryConfiguration)
]

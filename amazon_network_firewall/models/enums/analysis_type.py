from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalysisType(str, Enum):
    """The type of traffic that will be used to generate a report."""

    TLS_SNI = "TLS_SNI"
    HTTP_HOST = "HTTP_HOST"

    __str__ = str.__str__


AnalysisTypeOrStr: TypeAlias = Annotated[AnalysisType | str, open_enum_validator(AnalysisType)]

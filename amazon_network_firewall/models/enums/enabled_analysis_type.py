from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnabledAnalysisType(str, Enum):
    TLS_SNI = "TLS_SNI"
    HTTP_HOST = "HTTP_HOST"

    __str__ = str.__str__


EnabledAnalysisTypeOrStr: TypeAlias = Annotated[EnabledAnalysisType | str, open_enum_validator(EnabledAnalysisType)]

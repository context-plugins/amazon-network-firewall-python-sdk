from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TlsInterceptMode(str, Enum):
    """Specifies whether to enable or disable TLS Intercept Mode."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


TlsInterceptModeOrStr: TypeAlias = Annotated[TlsInterceptMode | str, open_enum_validator(TlsInterceptMode)]

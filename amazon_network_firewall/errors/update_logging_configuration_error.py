from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateLoggingConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateLoggingConfigurationError:
    def map(self, status_code: int, content: bytes) -> UpdateLoggingConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_logging_configuration_error_mapper: Final[
    ErrorMapper[UpdateLoggingConfigurationErrorBody]
] = _UpdateLoggingConfigurationError()

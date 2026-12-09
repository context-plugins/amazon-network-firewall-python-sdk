from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateTlsInspectionConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateTlsInspectionConfigurationError:
    def map(self, status_code: int, content: bytes) -> CreateTlsInspectionConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_tls_inspection_configuration_error_mapper: Final[
    ErrorMapper[CreateTlsInspectionConfigurationErrorBody]
] = _CreateTlsInspectionConfigurationError()

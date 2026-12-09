from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteTlsInspectionConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteTlsInspectionConfigurationError:
    def map(self, status_code: int, content: bytes) -> DeleteTlsInspectionConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_tls_inspection_configuration_error_mapper: Final[
    ErrorMapper[DeleteTlsInspectionConfigurationErrorBody]
] = _DeleteTlsInspectionConfigurationError()

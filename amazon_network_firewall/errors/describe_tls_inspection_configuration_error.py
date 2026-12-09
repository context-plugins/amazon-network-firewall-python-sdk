from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTlsInspectionConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTlsInspectionConfigurationError:
    def map(self, status_code: int, content: bytes) -> DescribeTlsInspectionConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_tls_inspection_configuration_error_mapper: Final[
    ErrorMapper[DescribeTlsInspectionConfigurationErrorBody]
] = _DescribeTlsInspectionConfigurationError()

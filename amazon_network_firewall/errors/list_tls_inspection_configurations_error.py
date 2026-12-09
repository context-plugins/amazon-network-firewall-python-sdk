from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTlsInspectionConfigurationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTlsInspectionConfigurationsError:
    def map(self, status_code: int, content: bytes) -> ListTlsInspectionConfigurationsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_tls_inspection_configurations_error_mapper: Final[
    ErrorMapper[ListTlsInspectionConfigurationsErrorBody]
] = _ListTlsInspectionConfigurationsError()

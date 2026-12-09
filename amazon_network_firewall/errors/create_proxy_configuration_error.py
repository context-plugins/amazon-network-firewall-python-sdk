from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateProxyConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateProxyConfigurationError:
    def map(self, status_code: int, content: bytes) -> CreateProxyConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_proxy_configuration_error_mapper: Final[
    ErrorMapper[CreateProxyConfigurationErrorBody]
] = _CreateProxyConfigurationError()

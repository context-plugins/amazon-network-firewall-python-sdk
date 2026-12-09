from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListProxyConfigurationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListProxyConfigurationsError:
    def map(self, status_code: int, content: bytes) -> ListProxyConfigurationsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_proxy_configurations_error_mapper: Final[
    ErrorMapper[ListProxyConfigurationsErrorBody]
] = _ListProxyConfigurationsError()

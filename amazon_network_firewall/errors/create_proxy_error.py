from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateProxyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateProxyError:
    def map(self, status_code: int, content: bytes) -> CreateProxyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_proxy_error_mapper: Final[ErrorMapper[CreateProxyErrorBody]] = _CreateProxyError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteProxyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteProxyError:
    def map(self, status_code: int, content: bytes) -> DeleteProxyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_proxy_error_mapper: Final[ErrorMapper[DeleteProxyErrorBody]] = _DeleteProxyError()

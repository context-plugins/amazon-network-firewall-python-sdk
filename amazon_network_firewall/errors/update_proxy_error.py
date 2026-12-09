from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateProxyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateProxyError:
    def map(self, status_code: int, content: bytes) -> UpdateProxyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_proxy_error_mapper: Final[ErrorMapper[UpdateProxyErrorBody]] = _UpdateProxyError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartFlowFlushErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartFlowFlushError:
    def map(self, status_code: int, content: bytes) -> StartFlowFlushErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_flow_flush_error_mapper: Final[ErrorMapper[StartFlowFlushErrorBody]] = _StartFlowFlushError()

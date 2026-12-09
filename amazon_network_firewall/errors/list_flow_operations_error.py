from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListFlowOperationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListFlowOperationsError:
    def map(self, status_code: int, content: bytes) -> ListFlowOperationsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_flow_operations_error_mapper: Final[ErrorMapper[ListFlowOperationsErrorBody]] = _ListFlowOperationsError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFlowOperationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFlowOperationError:
    def map(self, status_code: int, content: bytes) -> DescribeFlowOperationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_flow_operation_error_mapper: Final[ErrorMapper[DescribeFlowOperationErrorBody]] = _DescribeFlowOperationError()

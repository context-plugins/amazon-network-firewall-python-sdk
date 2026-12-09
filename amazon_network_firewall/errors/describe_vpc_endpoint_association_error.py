from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeVpcEndpointAssociationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeVpcEndpointAssociationError:
    def map(self, status_code: int, content: bytes) -> DescribeVpcEndpointAssociationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_vpc_endpoint_association_error_mapper: Final[
    ErrorMapper[DescribeVpcEndpointAssociationErrorBody]
] = _DescribeVpcEndpointAssociationError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateProxyRulesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateProxyRulesError:
    def map(self, status_code: int, content: bytes) -> CreateProxyRulesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_proxy_rules_error_mapper: Final[ErrorMapper[CreateProxyRulesErrorBody]] = _CreateProxyRulesError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RollbackStackErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RollbackStackError:
    def map(self, status_code: int, content: bytes) -> RollbackStackErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


rollback_stack_error_mapper: Final[ErrorMapper[RollbackStackErrorBody]] = _RollbackStackError()

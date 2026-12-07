from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CancelUpdateStackErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CancelUpdateStackError:
    def map(self, status_code: int, content: bytes) -> CancelUpdateStackErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cancel_update_stack_error_mapper: Final[ErrorMapper[CancelUpdateStackErrorBody]] = _CancelUpdateStackError()

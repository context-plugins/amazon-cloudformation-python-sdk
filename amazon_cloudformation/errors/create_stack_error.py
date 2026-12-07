from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateStackErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateStackError:
    def map(self, status_code: int, content: bytes) -> CreateStackErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_stack_error_mapper: Final[ErrorMapper[CreateStackErrorBody]] = _CreateStackError()

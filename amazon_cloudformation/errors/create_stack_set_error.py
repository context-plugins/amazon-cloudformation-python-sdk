from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateStackSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateStackSetError:
    def map(self, status_code: int, content: bytes) -> CreateStackSetErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_stack_set_error_mapper: Final[ErrorMapper[CreateStackSetErrorBody]] = _CreateStackSetError()
